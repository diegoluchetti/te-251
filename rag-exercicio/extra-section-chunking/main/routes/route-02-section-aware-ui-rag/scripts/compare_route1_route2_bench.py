"""Merge Route 1 Benchmark B JSON with Route 2 Studio eval JSONL into a comparison CSV.

Route 1 source: ``raw/benchmark_outputs/benchmark_b_results.json`` (Open WebUI RAG).
Route 2 source: ``route2_studio_eval.jsonl`` from ``studio_route2_eval.py`` (one or many files).

Each Route 1 row carries ``model`` (e.g. ``gemma3:1b``). Route 2 rows carry ``studio_active_model``.
When ``--route2-jsonl-dir`` is set, all ``**/route2_studio_eval.jsonl`` under that directory are read
and each Route 1 row is paired with the Route 2 row matching **both** ``prompt_id`` and the **same
model family** (gemma / qwen / llama substring heuristic vs Route 1 id). This supports the required
three-way comparison (R2-DD-010).
"""

from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path


def repo_root_from_script() -> Path:
    return Path(__file__).resolve().parents[5]


def load_route1_by_prompt(path: Path) -> dict[str, list[dict]]:
    with path.open(encoding="utf-8") as handle:
        data = json.load(handle)
    by_pid: dict[str, list[dict]] = defaultdict(list)
    for row in data:
        pid = str(row.get("prompt_id", "")).strip()
        if pid:
            by_pid[pid].append(row)
    return by_pid


def _read_route2_jsonl(path: Path, model_substr: str) -> list[dict]:
    rows: list[dict] = []
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            row = json.loads(line)
            m = str(row.get("studio_active_model", ""))
            if model_substr and model_substr.lower() not in m.lower():
                continue
            rows.append(row)
    return rows


def collect_route2_rows(file: Path | None, dir_path: Path | None, model_substr: str) -> list[dict]:
    paths: list[Path] = []
    if file and file.is_file():
        paths.append(file)
    if dir_path and dir_path.is_dir():
        paths.extend(sorted(dir_path.rglob("route2_studio_eval.jsonl")))
    out: list[dict] = []
    for p in paths:
        out.extend(_read_route2_jsonl(p, model_substr))
    return out


def studio_matches_route1_model(studio_model: str, route1_model: str) -> bool:
    """Heuristic: Studio GGUF path/name vs Ollama-style id from Route 1."""
    s = studio_model.lower()
    m = route1_model.strip().lower()
    if m == "gemma3:1b":
        return "gemma" in s
    if m == "qwen2.5:0.5b":
        return "qwen" in s
    if m == "llama3.2:1b":
        return "llama" in s
    return False


def pick_route2_for_row(rows: list[dict], prompt_id: str, route1_model: str) -> dict | None:
    cand = [
        r
        for r in rows
        if str(r.get("prompt_id", "")) == prompt_id
        and studio_matches_route1_model(str(r.get("studio_active_model", "")), route1_model)
    ]
    return cand[-1] if cand else None


def main() -> None:
    root = repo_root_from_script()
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--route1-json",
        type=Path,
        default=root / "raw" / "benchmark_outputs" / "benchmark_b_results.json",
    )
    parser.add_argument(
        "--route2-jsonl",
        type=Path,
        default=None,
        help="Single route2_studio_eval.jsonl (optional if --route2-jsonl-dir is set).",
    )
    parser.add_argument(
        "--route2-jsonl-dir",
        type=Path,
        default=None,
        help="Directory tree containing one route2_studio_eval.jsonl per Route 1 model run (recommended).",
    )
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=root / "extra-section-chunking" / "evaluation" / "retrieval_comparison.csv",
    )
    parser.add_argument(
        "--route2-model-substring",
        default="",
        help="Only merge Route 2 rows whose studio_active_model contains this substring (e.g. gemma).",
    )
    args = parser.parse_args()

    default_dir = (
        root
        / "extra-section-chunking"
        / "main"
        / "routes"
        / "route-02-section-aware-ui-rag"
        / "data"
        / "outputs"
        / "route2-studio-eval"
    )
    route2_file = args.route2_jsonl
    route2_dir = args.route2_jsonl_dir
    if route2_file is None and route2_dir is None:
        route2_file = default_dir / "route2_studio_eval.jsonl"
    if route2_file and not route2_file.is_file() and route2_dir is None:
        route2_file = None
        route2_dir = default_dir

    r1 = load_route1_by_prompt(args.route1_json)
    r2_all = collect_route2_rows(route2_file, route2_dir, args.route2_model_substring)

    out_rows: list[dict[str, str]] = []
    for pid, r1_list in sorted(r1.items()):
        for r1_row in r1_list:
            model = str(r1_row.get("model", ""))
            r2_row = pick_route2_for_row(r2_all, pid, model)
            out = {
                "prompt_id": pid,
                "model_route1": model,
                "route1_latency_s": str(r1_row.get("latency_seconds", "")),
                "route1_retrieved_pages": ",".join(str(x) for x in (r1_row.get("retrieved_pages") or [])),
                "route1_status": str(r1_row.get("status", "")),
            }
            if r2_row:
                out.update(
                    {
                        "route2_studio_model": str(r2_row.get("studio_active_model", "")),
                        "route2_latency_s": str(r2_row.get("latency_seconds", "")),
                        "route2_retrieved_section_ids": str(r2_row.get("retrieved_section_ids", "")),
                        "route2_kpi_memory_efficiency": str(
                            r2_row.get("kpi_memory_efficiency_retrieval_mean", "")
                        ),
                        "route2_kpi_context_isolation": str(r2_row.get("kpi_context_isolation_jaccard", "")),
                        "route2_kpi_citation_adherence": str(r2_row.get("kpi_citation_adherence", "")),
                    }
                )
            else:
                out.update(
                    {
                        "route2_studio_model": "",
                        "route2_latency_s": "",
                        "route2_retrieved_section_ids": "",
                        "route2_kpi_memory_efficiency": "",
                        "route2_kpi_context_isolation": "",
                        "route2_kpi_citation_adherence": "",
                    }
                )
            out_rows.append(out)

    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    if not out_rows:
        args.output_csv.write_text("", encoding="utf-8")
        print(f"No rows to write (empty Route 1?): {args.output_csv}")
        return
    fieldnames = list(out_rows[0].keys())
    with args.output_csv.open("w", encoding="utf-8", newline="") as handle:
        w = csv.DictWriter(handle, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(out_rows)
    print(f"Wrote {args.output_csv} ({len(out_rows)} rows)")


if __name__ == "__main__":
    main()
