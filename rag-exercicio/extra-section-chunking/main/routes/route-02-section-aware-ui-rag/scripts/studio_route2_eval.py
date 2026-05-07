"""Run Benchmark B-style questions through Unsloth Studio Chat (section-aware context).

Prerequisites
-------------
1. Unsloth Studio running with a **model already loaded** (same GGUF/checkpoint family as Route 1
   when possible). This script calls ``GET /api/inference/status`` and aborts if no active model.
2. Auth (one of): ``UNSLOTH_STUDIO_PASSWORD`` (login as ``unsloth``), a JWT in
   ``UNSLOTH_STUDIO_TOKEN``, or a Studio API key ``sk-unsloth-...`` in
   ``UNSLOTH_STUDIO_API_KEY`` / ``UNSLOTH_STUDIO_TOKEN`` (Bearer, no login). Optional:
   ``HF_TOKEN`` / ``HUGGINGFACE_HUB_TOKEN`` in the same ``.env`` for this process (e.g. future
   load calls); the Studio **server** still needs Hub token in its own environment if downloads hit rate limits.

Benchmark B **questions and rubrics** in ``benchmark_b_results.json`` are maintained in **English**
(as of the 2026-05 migration); the Studio system prompt and user context wrapper are English as well.

Route 2 does not use Open WebUI vector RAG. Context is built by **lexical retrieval** over
``part25_sections.jsonl`` (top-K sections), then injected into the user message. KPI proxies
documented in ``main/harness/metrics.md`` (Neural Computer-inspired) are computed from text.

**Fair comparison with Route 1:** repeat this script once per **same three models** as Benchmark B
(``gemma3:1b``, ``qwen2.5:0.5b``, ``llama3.2:1b``) — load the matching Studio GGUF each time and use a
**separate** ``--output-dir`` subdirectory per model so merges do not overwrite (see R2-DD-010, runbook).
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import re
import ssl
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

TOKEN_RE = re.compile(r"[\w][\w.-]*", re.UNICODE)
STOPWORDS = frozenset(
    """
    de da do das dos a o os as e em para por um uma uns umas no na nos nas ao aos à às
    que se com sem como mais menos the a an of is are was were be been being to and or
    for on in at by from with into about over after before between under again further then once
    """.split()
)


def repo_root_from_script() -> Path:
    # .../route-02-section-aware-ui-rag/scripts/thisfile.py -> rag-exercicio/
    return Path(__file__).resolve().parents[5]


def route02_data_dir() -> Path:
    return Path(__file__).resolve().parents[1] / "data"


def load_env_file(path: Path) -> None:
    """Set os.environ from KEY=value lines; never overwrites existing variables."""
    if not path.is_file():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, val = line.partition("=")
        key = key.strip()
        val = val.strip().strip("'").strip('"')
        if key and key not in os.environ:
            os.environ[key] = val


def load_route02_dotenv() -> None:
    """Default secret location for Studio automation (see runbook)."""
    for candidate in (
        route02_data_dir() / "unsloth-studio-import" / ".env",
        repo_root_from_script() / ".env",
    ):
        load_env_file(candidate)


def tokenize(text: str) -> set[str]:
    return {t.lower() for t in TOKEN_RE.findall(text) if len(t) > 1 and t.lower() not in STOPWORDS}


def lexical_score(query: str, section: dict[str, Any]) -> float:
    q = tokenize(query)
    if not q:
        return 0.0
    hay = " ".join(
        [
            str(section.get("title", "")),
            str(section.get("text", "")),
            str(section.get("retrieval_label", "")),
            " ".join(section.get("cross_references", []) or ()),
            " ".join(section.get("modal_keywords", []) or ()),
        ]
    )
    d = tokenize(hay)
    inter = len(q & d)
    return inter / math.sqrt(len(q) * max(1, len(d)))


def pick_top_sections(
    sections: list[dict[str, Any]],
    question: str,
    rubric: str,
    k: int,
) -> list[tuple[dict[str, Any], float]]:
    query = f"{question}\n{rubric}"
    scored: list[tuple[dict[str, Any], float]] = []
    for sec in sections:
        scored.append((sec, lexical_score(query, sec)))
    scored.sort(key=lambda x: x[1], reverse=True)
    return scored[:k]


def kpi_context_isolation(response: str, context: str) -> float:
    """Jaccard on content-word sets: higher => answer sticks closer to provided context."""
    r, c = tokenize(response), tokenize(context)
    if not r or not c:
        return 0.0
    return len(r & c) / len(r | c)


def kpi_citation_adherence(response: str, context: str) -> float:
    """Share of §25.x style citations in the answer that appear in the context blob."""
    cites = set(re.findall(r"§\s*25\.[\d.]+", response, flags=re.IGNORECASE))
    if not cites:
        return 0.0
    ok = sum(1 for x in cites if x.replace(" ", "").lower() in context.replace(" ", "").lower())
    return ok / len(cites)


def kpi_memory_efficiency_proxy(top_scores: list[float]) -> float:
    """Mean normalized top lexical scores (rough proxy for retrieval usefulness)."""
    if not top_scores:
        return 0.0
    return sum(top_scores) / len(top_scores)


def load_sections(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def load_unique_benchmark_prompts(path: Path) -> list[dict[str, str]]:
    """First occurrence per prompt_id from benchmark_b_results.json."""
    with path.open(encoding="utf-8") as handle:
        data: list[dict[str, Any]] = json.load(handle)
    seen: set[str] = set()
    out: list[dict[str, str]] = []
    for row in data:
        pid = str(row.get("prompt_id", "")).strip()
        if not pid or pid in seen:
            continue
        seen.add(pid)
        out.append(
            {
                "prompt_id": pid,
                "question": str(row.get("question", "")),
                "rubric": str(row.get("rubric", "")),
            }
        )
    out.sort(key=lambda r: r["prompt_id"])
    return out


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


def resolve_studio_bearer_token(studio_url: str) -> str:
    """Return ``Authorization: Bearer …`` value: API key, JWT, or login with password."""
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
    env_path = route02_data_dir() / "unsloth-studio-import" / ".env"
    hint = ""
    if env_path.is_file() and env_path.stat().st_size == 0:
        hint = f" ({env_path} is empty — add credentials)"
    elif env_path.is_file():
        hint = f" (see {env_path}: UNSLOTH_STUDIO_PASSWORD, UNSLOTH_STUDIO_TOKEN, or UNSLOTH_STUDIO_API_KEY)"
    raise SystemExit(
        "Set UNSLOTH_STUDIO_PASSWORD, UNSLOTH_STUDIO_TOKEN (JWT), or UNSLOTH_STUDIO_API_KEY (sk-unsloth-…), "
        "or place them in data/unsloth-studio-import/.env" + hint
    )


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


def studio_status(base: str, token: str) -> dict[str, Any]:
    return http_json(f"{base.rstrip('/')}/api/inference/status", "GET", None, token, timeout=30.0) or {}


def studio_inference_load(
    base: str,
    token: str,
    model_path: str,
    *,
    hf_token: str | None,
    max_seq_length: int = 4096,
    load_in_4bit: bool = True,
    is_lora: bool = False,
    gguf_variant: str | None = None,
    timeout_s: float = 900.0,
) -> dict[str, Any]:
    """POST ``/api/inference/load`` (HF identifier or local path)."""
    payload: dict[str, Any] = {
        "model_path": model_path,
        "hf_token": hf_token,
        "max_seq_length": max_seq_length,
        "load_in_4bit": load_in_4bit,
        "is_lora": is_lora,
        "gguf_variant": gguf_variant,
    }
    return (
        http_json(
            f"{base.rstrip('/')}/api/inference/load",
            "POST",
            payload,
            token,
            timeout=timeout_s,
        )
        or {}
    )


def studio_inference_unload(base: str, token: str, model_path: str, *, timeout_s: float = 180.0) -> Any:
    """POST ``/api/inference/unload`` (best-effort; ignore failures for wrong state)."""
    try:
        return http_json(
            f"{base.rstrip('/')}/api/inference/unload",
            "POST",
            {"model_path": model_path},
            token,
            timeout=timeout_s,
        )
    except RuntimeError:
        return None


def wait_until_model_active(
    base: str,
    token: str,
    *,
    timeout_s: float = 600.0,
    poll_s: float = 2.0,
) -> str:
    """Poll status until ``active_model`` is set and ``loading`` is empty."""
    deadline = time.perf_counter() + timeout_s
    last: dict[str, Any] = {}
    while time.perf_counter() < deadline:
        last = studio_status(base, token)
        active = last.get("active_model")
        loading = list(last.get("loading") or [])
        if active and not loading:
            return str(active)
        time.sleep(poll_s)
    raise TimeoutError(
        f"No active model after {timeout_s}s (last status keys: {list(last.keys())}, "
        f"active_model={last.get('active_model')!r}, loading={last.get('loading')!r})"
    )


def studio_chat(
    base: str,
    token: str,
    messages: list[dict[str, str]],
    *,
    temperature: float,
    top_p: float,
) -> tuple[str, float]:
    t0 = time.perf_counter()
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
    elapsed = time.perf_counter() - t0
    try:
        content = out["choices"][0]["message"]["content"]
    except (KeyError, TypeError, IndexError) as exc:
        raise RuntimeError(f"Unexpected chat response: {json.dumps(out)[:500]}") from exc
    return str(content), elapsed


SYSTEM_PROMPT_EN = (
    "Answer concisely, technically, and faithfully to the provided context. "
    "Base your answer only on the excerpts below (external memory by section). "
    "If the evidence is insufficient, say that explicitly. "
    "When you rely on a passage, cite Part 25 section numbers (e.g., §25.x) when they appear in the excerpts."
)


def build_user_message(question: str, picked: list[tuple[dict[str, Any], float]]) -> str:
    parts = [
        "Context (14 CFR Part 25 excerpts by section; ordered by lexical relevance):",
        "",
    ]
    for sec, score in picked:
        sid = sec.get("section_id", "")
        title = sec.get("title", "")
        pages = f"{sec.get('start_page', '')}-{sec.get('end_page', '')}"
        parts.append(f"--- section_id={sid} pages={pages} score={score:.4f} title={title}")
        parts.append(str(sec.get("text", ""))[:12000])
        parts.append("")
    parts.append("Question:")
    parts.append(question)
    return "\n".join(parts)


def write_markdown(
    path: Path,
    *,
    prompt_id: str,
    question: str,
    rubric: str,
    model_label: str,
    latency: float,
    picked: list[tuple[dict[str, Any], float]],
    response: str,
    kpis: dict[str, float],
) -> None:
    sec_lines = []
    for sec, score in picked:
        sec_lines.append(
            f"- **{sec.get('section_id')}** (score={score:.4f}) "
            f"pages {sec.get('start_page')}-{sec.get('end_page')} — {sec.get('title')}"
        )
    body = f"""# Route 2 Studio eval - {prompt_id} - {model_label}

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: {prompt_id}
- studio_active_model: `{model_label}`
- latency_seconds: {latency:.3f}
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-{len(picked)} over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | {kpis.get("memory_efficiency_retrieval_mean", 0):.4f} |
| context_isolation_jaccard | {kpis.get("context_isolation_jaccard", 0):.4f} |
| citation_adherence | {kpis.get("citation_adherence", 0):.4f} |

## Question

```text
{question}
```

## Rubric (Benchmark B)

```text
{rubric}
```

## Retrieved sections

{chr(10).join(sec_lines)}

## Model response

```text
{response}
```
"""
    path.write_text(body, encoding="utf-8")


def run_eval(
    studio_url: str,
    token: str,
    sections_path: Path,
    benchmark_json: Path,
    output_dir: Path,
    top_k: int,
    temperature: float,
    top_p: float,
    *,
    resume: bool = False,
) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    status = studio_status(studio_url, token)
    active = status.get("active_model") or (status.get("loaded") or [None])[0]
    if not active:
        raise RuntimeError(
            "No active model in Studio. Load a model in the UI (or POST /api/inference/load) first."
        )

    sections = load_sections(sections_path)
    prompts = load_unique_benchmark_prompts(benchmark_json)
    jsonl_path = output_dir / "route2_studio_eval.jsonl"
    csv_path = output_dir / "route2_studio_eval_summary.csv"

    merged: dict[str, dict[str, Any]] = {}
    if resume and jsonl_path.is_file() and jsonl_path.stat().st_size > 0:
        for raw in jsonl_path.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line:
                continue
            prev = json.loads(line)
            pid = str(prev.get("prompt_id", "")).strip()
            if pid:
                merged[pid] = prev
    if not resume:
        merged = {}

    new_count = 0
    for pr in prompts:
        pid = pr["prompt_id"]
        if pid in merged:
            continue
        picked = pick_top_sections(sections, pr["question"], pr["rubric"], top_k)
        scores = [s for _, s in picked]
        ctx_blob = "\n".join(str(p[0].get("text", "")) for p in picked)
        user_msg = build_user_message(pr["question"], picked)
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT_EN},
            {"role": "user", "content": user_msg},
        ]
        response, latency = studio_chat(
            studio_url,
            token,
            messages,
            temperature=temperature,
            top_p=top_p,
        )
        kpis = {
            "memory_efficiency_retrieval_mean": kpi_memory_efficiency_proxy(scores),
            "context_isolation_jaccard": kpi_context_isolation(response, ctx_blob),
            "citation_adherence": kpi_citation_adherence(response, ctx_blob),
        }
        safe_model = re.sub(r"[^A-Za-z0-9._-]+", "_", str(active))[:80]
        md_name = f"R2_{pr['prompt_id']}_{safe_model}.md"
        write_markdown(
            output_dir / md_name,
            prompt_id=pr["prompt_id"],
            question=pr["question"],
            rubric=pr["rubric"],
            model_label=str(active),
            latency=latency,
            picked=picked,
            response=response,
            kpis=kpis,
        )
        row = {
            "benchmark": "B",
            "route": "route-02-studio",
            "prompt_id": pr["prompt_id"],
            "question": pr["question"],
            "rubric": pr["rubric"],
            "studio_active_model": active,
            "latency_seconds": round(latency, 3),
            "retrieved_section_ids": "|".join(str(p[0].get("section_id", "")) for p in picked),
            "retrieval_lexical_scores": "|".join(f"{s:.4f}" for _, s in picked),
            **{f"kpi_{k}": round(v, 4) for k, v in kpis.items()},
            "markdown_path": str((output_dir / md_name).as_posix()),
        }
        merged[pid] = row
        new_count += 1
        print(f"  eval {pr['prompt_id']} latency_s={latency:.2f}", flush=True)

    if not merged:
        raise RuntimeError("No benchmark rows to write (empty merged eval).")

    all_rows = sorted(merged.values(), key=lambda r: str(r.get("prompt_id", "")))
    jsonl_path.write_text(
        "\n".join(json.dumps(r, ensure_ascii=False) for r in all_rows) + "\n",
        encoding="utf-8",
    )
    fieldnames = list(all_rows[0].keys())
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(all_rows)
    if new_count == 0:
        print(f"  resume: no new prompts (already {len(all_rows)} rows)", flush=True)
    return jsonl_path


def main() -> None:
    root = repo_root_from_script()
    parser = argparse.ArgumentParser(description="Studio Route 2 Benchmark B eval (section context).")
    parser.add_argument("--studio-url", default="http://127.0.0.1:8888")
    parser.add_argument(
        "--sections-jsonl",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "data" / "sections" / "part25_sections.jsonl",
    )
    parser.add_argument(
        "--benchmark-json",
        type=Path,
        default=root / "raw" / "benchmark_outputs" / "benchmark_b_results.json",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "data" / "outputs" / "route2-studio-eval",
    )
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--temperature", type=float, default=0.2)
    parser.add_argument("--top-p", type=float, default=0.9)
    parser.add_argument(
        "--resume",
        action="store_true",
        help="Skip prompt_ids already present in output_dir/route2_studio_eval.jsonl; merge and rewrite outputs.",
    )
    args = parser.parse_args()

    load_route02_dotenv()

    token = resolve_studio_bearer_token(args.studio_url)

    out = run_eval(
        args.studio_url,
        token,
        args.sections_jsonl,
        args.benchmark_json,
        args.output_dir,
        args.top_k,
        args.temperature,
        args.top_p,
        resume=args.resume,
    )
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
