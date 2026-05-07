"""Benchmark B eval for Route 4: lexical top-K retrieval over generated wiki Markdown pages.

Reuses token overlap scoring and KPI helpers from ``studio_route2_eval.py``. Requires wiki tree under
``data/wiki`` (``sections/``, ``subparts/``, ``concepts/``).

Prerequisites: Unsloth Studio with target model loaded; same auth as Route 2 (``.env``).
"""

from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import os
import re
from pathlib import Path
from typing import Any


def repo_root_from_script() -> Path:
    return Path(__file__).resolve().parents[5]


def route04_data_dir() -> Path:
    return Path(__file__).resolve().parents[1] / "data"


def import_route02_eval():
    path = (
        Path(__file__).resolve().parents[2]
        / "route-02-section-aware-ui-rag"
        / "scripts"
        / "studio_route2_eval.py"
    )
    spec = importlib.util.spec_from_file_location("studio_route2_eval", path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# Cap body length per wiki page for lexical scoring + injection (full pages can exceed 100k chars).
MAX_WIKI_CHARS_FOR_EVAL = int(os.environ.get("ROUTE4_WIKI_EVAL_MAX_CHARS", "6000"))


def load_wiki_corpus(wiki_root: Path) -> list[dict[str, Any]]:
    """Build pseudo-section dicts compatible with ``pick_top_sections``."""
    docs: list[dict[str, Any]] = []
    for sub in ("sections", "subparts", "concepts"):
        d = wiki_root / sub
        if not d.is_dir():
            continue
        for md in sorted(d.glob("*.md")):
            raw = md.read_text(encoding="utf-8", errors="replace")
            text = raw[:MAX_WIKI_CHARS_FOR_EVAL]
            title = ""
            for line in raw.splitlines():
                if line.startswith("# "):
                    title = line[2:].strip()
                    break
            rel = md.relative_to(wiki_root).as_posix()
            docs.append(
                {
                    "section_id": rel,
                    "title": title,
                    "text": text,
                    "retrieval_label": rel,
                    "cross_references": [],
                    "modal_keywords": [],
                }
            )
    return docs


def build_user_message_wiki(question: str, picked: list[tuple[dict[str, Any], float]]) -> str:
    parts = [
        "Context (Route 4 Markdown LLM Wiki; lexical top-K pages by token overlap):",
        "",
    ]
    for sec, score in picked:
        sid = sec.get("section_id", "")
        parts.append(f"--- wiki_path={sid} score={score:.4f}")
        parts.append(str(sec.get("text", ""))[:5000])
        parts.append("")
    parts.append("Question:")
    parts.append(question)
    return "\n".join(parts)


def write_markdown_r4(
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
    top_k: int,
) -> None:
    sec_lines = []
    for sec, score in picked:
        sec_lines.append(f"- **{sec.get('section_id')}** (score={score:.4f})")
    body = f"""# Route 4 Studio eval - {prompt_id} - {model_label}

## Metadata

- route: route-04-llm-wiki
- prompt_id: {prompt_id}
- studio_active_model: `{model_label}`
- latency_seconds: {latency:.3f}
- retrieval: lexical top-{top_k} over wiki Markdown corpus

## KPI proxies

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | {kpis.get("memory_efficiency_retrieval_mean", 0):.4f} |
| context_isolation_jaccard | {kpis.get("context_isolation_jaccard", 0):.4f} |
| citation_adherence | {kpis.get("citation_adherence", 0):.4f} |

## Question

```text
{question}
```

## Rubric

```text
{rubric}
```

## Retrieved wiki pages

{chr(10).join(sec_lines)}

## Model response

```text
{response}
```
"""
    path.write_text(body, encoding="utf-8")


def run_eval(
    ev: Any,
    studio_url: str,
    token: str,
    wiki_root: Path,
    benchmark_json: Path,
    output_dir: Path,
    top_k: int,
    temperature: float,
    top_p: float,
    *,
    resume: bool = False,
) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    status = ev.studio_status(studio_url, token)
    active = status.get("active_model") or (status.get("loaded") or [None])[0]
    if not active:
        raise RuntimeError("No active model in Studio. Load a model first.")

    corpus = load_wiki_corpus(wiki_root)
    if not corpus:
        raise RuntimeError(f"No wiki pages under {wiki_root} (run generate_wiki.py first).")

    prompts = ev.load_unique_benchmark_prompts(benchmark_json)
    jsonl_path = output_dir / "route4_studio_eval.jsonl"
    csv_path = output_dir / "route4_studio_eval_summary.csv"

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
        picked = ev.pick_top_sections(corpus, pr["question"], pr["rubric"], top_k)
        scores = [s for _, s in picked]
        ctx_blob = "\n".join(str(p[0].get("text", "")) for p in picked)
        user_msg = build_user_message_wiki(pr["question"], picked)
        messages = [
            {"role": "system", "content": ev.SYSTEM_PROMPT_EN},
            {"role": "user", "content": user_msg},
        ]
        response, latency = ev.studio_chat(
            studio_url,
            token,
            messages,
            temperature=temperature,
            top_p=top_p,
        )
        kpis = {
            "memory_efficiency_retrieval_mean": ev.kpi_memory_efficiency_proxy(scores),
            "context_isolation_jaccard": ev.kpi_context_isolation(response, ctx_blob),
            "citation_adherence": ev.kpi_citation_adherence(response, ctx_blob),
        }
        safe_model = re.sub(r"[^A-Za-z0-9._-]+", "_", str(active))[:80]
        md_name = f"R4_{pr['prompt_id']}_{safe_model}.md"
        write_markdown_r4(
            output_dir / md_name,
            prompt_id=pr["prompt_id"],
            question=pr["question"],
            rubric=pr["rubric"],
            model_label=str(active),
            latency=latency,
            picked=picked,
            response=response,
            kpis=kpis,
            top_k=top_k,
        )
        row = {
            "benchmark": "B",
            "route": "route-04-wiki",
            "prompt_id": pr["prompt_id"],
            "question": pr["question"],
            "rubric": pr["rubric"],
            "studio_active_model": active,
            "latency_seconds": round(latency, 3),
            "retrieved_wiki_paths": "|".join(str(p[0].get("section_id", "")) for p in picked),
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
    ev = import_route02_eval()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--studio-url", default=os.environ.get("UNSLOTH_STUDIO_URL", "http://127.0.0.1:8888"))
    parser.add_argument("--wiki-root", type=Path, default=route04_data_dir() / "wiki")
    parser.add_argument(
        "--benchmark-json",
        type=Path,
        default=root / "raw" / "benchmark_outputs" / "benchmark_b_results.json",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=route04_data_dir() / "outputs" / "route4-studio-eval",
    )
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--temperature", type=float, default=0.2)
    parser.add_argument("--top-p", type=float, default=0.9)
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()

    ev.load_route02_dotenv()
    token = ev.resolve_studio_bearer_token(args.studio_url)

    out = run_eval(
        ev,
        args.studio_url,
        token,
        args.wiki_root,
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
