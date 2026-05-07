"""Generate Route 4 Markdown wiki from Route 2 ``part25_sections.jsonl``.

Creates ``data/wiki/sections``, ``subparts``, ``concepts`` with deterministic CFR text
and optional Llama 3.2 1B Instruct summaries via Unsloth Studio (same API as Route 2).

Environment: ``UNSLOTH_STUDIO_*`` (see ``studio_route2_eval.py``); optionally load
``route-02-section-aware-ui-rag/data/unsloth-studio-import/.env``.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import ssl
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any


def repo_root_from_script() -> Path:
    return Path(__file__).resolve().parents[5]


def route02_data_dir() -> Path:
    return Path(__file__).resolve().parents[2] / "route-02-section-aware-ui-rag" / "data"


def route04_data_dir() -> Path:
    return Path(__file__).resolve().parents[1] / "data"


def load_env_file(path: Path) -> None:
    if not path.is_file():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, val = line.partition("=")
        key, val = key.strip(), val.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = val


def load_route02_dotenv() -> None:
    load_env_file(route02_data_dir() / "unsloth-studio-import" / ".env")


def http_json(
    url: str,
    method: str,
    payload: dict[str, Any] | None,
    token: str | None,
    *,
    timeout: float = 600.0,
) -> Any:
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    ctx = ssl.create_default_context()
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            body = resp.read().decode("utf-8")
            return json.loads(body) if body else None
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code} {exc.reason}: {detail[:800]}") from exc


def studio_login(base: str, password: str) -> str:
    out = http_json(
        f"{base.rstrip('/')}/api/auth/login",
        "POST",
        {"username": "unsloth", "password": password},
        None,
        timeout=60.0,
    )
    token = (out or {}).get("access_token")
    if not token:
        raise RuntimeError("Login failed: no access_token")
    return str(token)


def resolve_studio_bearer_token(studio_url: str) -> str:
    token = (os.environ.get("UNSLOTH_STUDIO_TOKEN") or "").strip()
    if not token:
        token = (os.environ.get("UNSLOTH_STUDIO_API_KEY") or "").strip()
    if token.startswith("sk-unsloth-"):
        return token
    if token:
        return token
    password = (os.environ.get("UNSLOTH_STUDIO_PASSWORD") or "").strip()
    if password:
        return studio_login(studio_url, password)
    raise SystemExit(
        "Set UNSLOTH_STUDIO_PASSWORD, UNSLOTH_STUDIO_TOKEN, or UNSLOTH_STUDIO_API_KEY "
        "(or route-02 data/unsloth-studio-import/.env)."
    )


def studio_chat(
    base: str,
    token: str,
    messages: list[dict[str, str]],
    *,
    temperature: float = 0.2,
    top_p: float = 0.9,
) -> str:
    out = http_json(
        f"{base.rstrip('/')}/api/inference/chat/completions",
        "POST",
        {
            "model": "default",
            "messages": messages,
            "stream": False,
            "temperature": temperature,
            "top_p": top_p,
        },
        token,
        timeout=600.0,
    )
    try:
        return str(out["choices"][0]["message"]["content"])
    except (KeyError, TypeError, IndexError) as exc:
        raise RuntimeError(f"Unexpected chat response: {json.dumps(out)[:500]}") from exc


def load_sections(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def section_filename(section_id: str) -> str:
    safe = section_id.replace("/", "_").replace("\\", "_")
    return f"{safe}.md"


def slug_concept(section_id: str) -> str:
    return "sec_" + section_id.replace(".", "_")


def llm_summary(studio_url: str, token: str, section_id: str, title: str, excerpt: str) -> str:
    excerpt = excerpt[:8000]
    messages = [
        {
            "role": "system",
            "content": (
                "You compress FAA 14 CFR regulatory text. Output 2--4 English sentences. "
                "Stay faithful to the excerpt; if unclear, say what is stated without inventing rules."
            ),
        },
        {
            "role": "user",
            "content": f"Section §{section_id} — {title}\n\nExcerpt:\n{excerpt}\n\nShort summary:",
        },
    ]
    return studio_chat(studio_url, token, messages, temperature=0.2, top_p=0.9).strip()


def llm_compliance_questions(studio_url: str, token: str, section_id: str, title: str, excerpt: str) -> str:
    excerpt = excerpt[:6000]
    messages = [
        {
            "role": "system",
            "content": (
                "Write exactly 3 audit-style compliance questions in English for engineers "
                "checking designs against this CFR section. Number them 1. 2. 3. Do not answer them."
            ),
        },
        {
            "role": "user",
            "content": f"§{section_id} — {title}\n\nExcerpt:\n{excerpt}",
        },
    ]
    return studio_chat(studio_url, token, messages, temperature=0.3, top_p=0.9).strip()


def render_section_page(
    rec: dict[str, Any],
    by_id: dict[str, dict[str, Any]],
    *,
    summary: str,
    compliance: str,
) -> str:
    sid = str(rec["section_id"])
    title = str(rec.get("title", ""))
    sub = str(rec.get("subpart", ""))
    sp = rec.get("start_page", "")
    ep = rec.get("end_page", "")
    text = str(rec.get("text", ""))
    xrefs = rec.get("cross_references") or []
    modals = rec.get("modal_keywords") or []

    out_lines = [
        f"# § {sid} — {title}",
        f"**Subpart:** {sub}  |  **Pages:** {sp}-{ep}",
        "",
        "## Source text (verbatim — authoritative)",
        "",
        text,
        "",
        "## Summary (LLM-generated, secondary)",
        "",
        "_Non-authoritative helper text; always verify against **Source text** above._",
        "",
        summary,
        "",
        "## Outgoing cross-references",
    ]
    if xrefs:
        for xr in xrefs:
            fn = section_filename(str(xr))
            if str(xr) in by_id:
                out_lines.append(f"- [§{xr}](../sections/{fn})")
            else:
                out_lines.append(f"- §{xr} (target section not in extracted set)")
    else:
        out_lines.append("- _(none in extraction)_")
    out_lines.extend(
        [
            "",
            "## Modal language",
            ", ".join(modals) if modals else "_(none detected in extraction)_",
            "",
            "## Compliance questions (LLM-generated)",
            "",
            compliance,
            "",
            "## Related concepts (linked stubs)",
        ]
    )
    for xr in xrefs:
        out_lines.append(f"- [§{xr} hub](../concepts/{slug_concept(str(xr))}.md)")
    if not xrefs:
        out_lines.append("- _(none)_")
    out_lines.append("")
    return "\n".join(out_lines)


def render_subpart_page(
    sub: str,
    sections: list[dict[str, Any]],
) -> str:
    lines = [
        f"# Subpart {sub} — index",
        "",
        "Sections in this subpart (link to wiki pages):",
        "",
    ]
    for rec in sorted(sections, key=lambda r: str(r.get("section_id", ""))):
        sid = str(rec["section_id"])
        title = str(rec.get("title", ""))
        fn = section_filename(sid)
        lines.append(f"- [§{sid} — {title}](../sections/{fn})")
    lines.append("")
    return "\n".join(lines)


def render_concept_page(
    target_id: str,
    rec: dict[str, Any] | None,
    incoming: list[str],
    by_id: dict[str, dict[str, Any]],
    *,
    studio_url: str | None,
    token: str | None,
    skip_llm: bool,
) -> str:
    title = rec["title"] if rec else f"Section {target_id}"
    lines = [
        f"# Concept hub: §{target_id}",
        "",
        f"**Title (from extraction):** {title}",
        "",
        "## Referenced by (incoming links)",
        "",
    ]
    for src in sorted(incoming):
        if src in by_id:
            fn = section_filename(src)
            st = str(by_id[src].get("title", ""))
            lines.append(f"- [§{src} — {st}](../sections/{fn})")
        else:
            lines.append(f"- §{src}")
    lines.extend(["", "## Notes", ""])
    if skip_llm or not studio_url or not token:
        lines.append(
            "_Deterministic stub: expand with engineering interpretation against the authoritative section page._"
        )
    else:
        excerpt = str(rec.get("text", ""))[:4000] if rec else ""
        messages = [
            {
                "role": "system",
                "content": "One short paragraph on why this Part 25 section matters for certification audits. English. No new legal claims.",
            },
            {
                "role": "user",
                "content": f"§{target_id} {title}\n\nExcerpt:\n{excerpt}",
            },
        ]
        try:
            para = studio_chat(studio_url, token, messages, temperature=0.25, top_p=0.9).strip()
        except Exception as exc:
            para = f"(LLM generation failed: {exc})"
        lines.append(para)
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    root = repo_root_from_script()
    default_jsonl = (
        route02_data_dir() / "sections" / "part25_sections.jsonl"
    )
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sections-jsonl", type=Path, default=default_jsonl)
    parser.add_argument("--wiki-root", type=Path, default=route04_data_dir() / "wiki")
    parser.add_argument("--studio-url", default=os.environ.get("UNSLOTH_STUDIO_URL", "http://127.0.0.1:8888"))
    parser.add_argument("--limit", type=int, default=0, help="Max section pages (0=all). For pilot use 5.")
    parser.add_argument("--resume", action="store_true", help="Skip section files that already exist.")
    parser.add_argument("--skip-llm", action="store_true", help="Placeholder text instead of Studio calls.")
    parser.add_argument("--skip-concept-llm", action="store_true", help="Deterministic concept stubs only.")
    args = parser.parse_args()

    load_route02_dotenv()

    sections = load_sections(args.sections_jsonl)
    by_id = {str(s["section_id"]): s for s in sections}

    wiki = args.wiki_root
    (wiki / "sections").mkdir(parents=True, exist_ok=True)
    (wiki / "subparts").mkdir(parents=True, exist_ok=True)
    (wiki / "concepts").mkdir(parents=True, exist_ok=True)

    token: str | None = None
    if not args.skip_llm:
        token = resolve_studio_bearer_token(args.studio_url)

    subpart_groups: dict[str, list[dict[str, Any]]] = {}
    for s in sections:
        sub = str(s.get("subpart", "Z"))
        subpart_groups.setdefault(sub, []).append(s)

    incoming: dict[str, list[str]] = {}
    for s in sections:
        sid = str(s["section_id"])
        for xr in s.get("cross_references") or []:
            xr = str(xr)
            incoming.setdefault(xr, []).append(sid)

    to_write = sections
    if args.limit > 0:
        to_write = sections[: args.limit]

    print(f"Writing {len(to_write)} section page(s) under {wiki / 'sections'}", flush=True)

    for i, rec in enumerate(to_write):
        sid = str(rec["section_id"])
        path = wiki / "sections" / section_filename(sid)
        if args.resume and path.is_file():
            continue
        title = str(rec.get("title", ""))
        text = str(rec.get("text", ""))
        if args.skip_llm:
            summary = "(LLM skipped; run without --skip-llm for Llama summary.)"
            compliance = "1. _(pending generation)_\n2. _(pending generation)_\n3. _(pending generation)_"
        else:
            assert token
            print(f"  [{i+1}/{len(to_write)}] LLM §{sid}", flush=True)
            summary = llm_summary(args.studio_url, token, sid, title, text)
            compliance = llm_compliance_questions(args.studio_url, token, sid, title, text)
        body = render_section_page(rec, by_id, summary=summary, compliance=compliance)
        path.write_text(body, encoding="utf-8")
        time.sleep(0.05)

    # Subpart index pages (deterministic)
    for sub, secs in sorted(subpart_groups.items()):
        (wiki / "subparts" / f"subpart_{sub}.md").write_text(
            render_subpart_page(sub, secs),
            encoding="utf-8",
        )

    # Concept hubs for every section id that appears as a cross-reference target
    concept_ids = sorted(set(incoming.keys()) | {str(s["section_id"]) for s in sections})
    skip_c = args.skip_llm or args.skip_concept_llm
    cu = args.studio_url if not skip_c else None
    ctok = token if not skip_c else None
    print(f"Writing {len(concept_ids)} concept hub page(s)", flush=True)
    for cid in concept_ids:
        cpath = wiki / "concepts" / f"{slug_concept(cid)}.md"
        if args.resume and cpath.is_file():
            continue
        rec = by_id.get(cid)
        inc = incoming.get(cid, [])
        body = render_concept_page(
            cid,
            rec,
            inc,
            by_id,
            studio_url=cu,
            token=ctok,
            skip_llm=skip_c,
        )
        cpath.write_text(body, encoding="utf-8")

    print("Done.", flush=True)


if __name__ == "__main__":
    main()
