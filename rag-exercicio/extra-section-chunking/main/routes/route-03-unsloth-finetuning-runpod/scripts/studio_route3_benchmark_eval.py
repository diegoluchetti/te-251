"""Run Benchmark B (English prompts) through Unsloth Studio — Route 3 parametric parity.

Use when the **fine-tuned** (or baseline) GGUF/HF model is already loaded in Studio.

Differences vs ``studio_route2_eval.py``:
- No section retrieval: the model answers from **parametric memory** only.
- KPI proxies reuse the same formulas as Route~2, but the ``context`` string passed to
  Jaccard / citation checks is the **Benchmark~B rubric + question** (audit anchor), *not*
  retrieved CFR excerpts. This keeps JSONL schema compatible with ``aggregate_route2_kpis.py``-style
  tooling while making the semantic interpretation **not** directly comparable to Route~2's
  ``ctx_blob`` from ``part25_sections.jsonl`` (document that in the paper). Aggregate with
  ``aggregate_route3_llama_r123_comparison_tex.py`` into ``paper/route3_llama_route123_aggregate.tex``.

Prerequisites: Unsloth Studio running; model loaded; auth like Route~2 (``UNSLOTH_STUDIO_*`` / ``.env``).
"""

from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import os
from pathlib import Path
from typing import Any

# Reuse lexical helpers from Route 2 (same file depth → same ``parents[5]`` root).
def _load_route2_eval_module():
    here = Path(__file__).resolve()
    r2 = here.parents[2] / "route-02-section-aware-ui-rag" / "scripts" / "studio_route2_eval.py"
    r2 = r2.resolve()
    spec = importlib.util.spec_from_file_location("studio_route2_eval", r2)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load Route 2 module from {r2}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def repo_root_from_script() -> Path:
    return Path(__file__).resolve().parents[5]


def load_env_file(path: Path) -> None:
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
    root = repo_root_from_script()
    for candidate in (
        root
        / "extra-section-chunking"
        / "main"
        / "routes"
        / "route-02-section-aware-ui-rag"
        / "data"
        / "unsloth-studio-import"
        / ".env",
        root / ".env",
    ):
        load_env_file(candidate)


def load_benchmark_questions(path: Path) -> dict[str, dict[str, str]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    out: dict[str, dict[str, str]] = {}
    for k, v in data.items():
        if isinstance(v, dict):
            out[str(k)] = {
                "question": str(v.get("question", "")),
                "rubric": str(v.get("rubric", "")),
            }
    return out


# Decoding matches Route~2 Studio defaults (``studio_route2_eval.py``): temperature 0.2, top_p 0.9.
# No injected CFR excerpts: system prompt mirrors Route~2 *tone* without claiming excerpt-only grounding.
SYSTEM_R3 = (
    "Answer concisely, technically, and faithfully for 14 CFR Part 25 (transport category airplanes). "
    "When you state a regulatory requirement tied to a specific subsection, cite Part 25 section markers "
    "(e.g., §25.x) when appropriate. If the question is underspecified, say what is missing."
)


def run_eval(
    r2: Any,
    studio_url: str,
    token: str,
    questions: dict[str, dict[str, str]],
    output_dir: Path,
    temperature: float,
    top_p: float,
    *,
    resume: bool,
) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    status = r2.studio_status(studio_url, token)
    active = status.get("active_model") or (status.get("loaded") or [None])[0]
    if not active:
        raise RuntimeError(
            "No active model in Studio. Load your fine-tuned (or baseline) checkpoint first."
        )

    jsonl_path = output_dir / "route3_studio_eval.jsonl"
    csv_path = output_dir / "route3_studio_eval_summary.csv"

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
    for pid in sorted(questions.keys()):
        if pid in merged:
            continue
        row = questions[pid]
        q = row["question"]
        rub = row.get("rubric", "")
        ctx_for_kpi = f"{rub}\n\n{q}".strip()
        messages = [
            {"role": "system", "content": SYSTEM_R3},
            {"role": "user", "content": q},
        ]
        response, latency = r2.studio_chat(
            studio_url,
            token,
            messages,
            temperature=temperature,
            top_p=top_p,
        )
        kpis = {
            "memory_efficiency_retrieval_mean": 0.0,
            "context_isolation_jaccard": r2.kpi_context_isolation(response, ctx_for_kpi),
            "citation_adherence": r2.kpi_citation_adherence(response, ctx_for_kpi),
        }
        out_row = {
            "benchmark": "B",
            "route": "route-03-studio-parametric",
            "prompt_id": pid,
            "question": q,
            "rubric": rub,
            "studio_active_model": active,
            "latency_seconds": round(latency, 3),
            "retrieved_section_ids": "",
            "retrieval_lexical_scores": "",
            **{f"kpi_{k}": round(v, 4) for k, v in kpis.items()},
            "kpi_note": "parametric: context_for_kpi = rubric+question (not CFR excerpts)",
        }
        merged[pid] = out_row
        new_count += 1
        print(f"  eval {pid} latency_s={latency:.2f}", flush=True)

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
    print(f"Wrote {jsonl_path} (+ {csv_path}); new rows this run: {new_count}", flush=True)
    return jsonl_path


def main() -> None:
    root = repo_root_from_script()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--studio-url", default="http://127.0.0.1:8888")
    parser.add_argument(
        "--questions-json",
        type=Path,
        default=root / "src" / "benchmark" / "benchmark_b_prompts_en.json",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parents[1]
        / "data"
        / "outputs"
        / "route3-studio-eval"
        / "llama_ft",
    )
    parser.add_argument("--temperature", type=float, default=0.2)
    parser.add_argument("--top-p", type=float, default=0.9)
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()

    load_route02_dotenv()
    r2 = _load_route2_eval_module()
    token = r2.resolve_studio_bearer_token(args.studio_url)
    qs = load_benchmark_questions(args.questions_json)
    if not qs:
        raise SystemExit(f"No prompts in {args.questions_json}")

    run_eval(
        r2,
        args.studio_url,
        token,
        qs,
        args.output_dir,
        args.temperature,
        args.top_p,
        resume=args.resume,
    )


if __name__ == "__main__":
    main()
