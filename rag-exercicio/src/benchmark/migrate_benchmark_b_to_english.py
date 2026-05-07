"""Rewrite Benchmark B rows to English prompts and clear Route~1 execution fields for re-run.

Reads ``benchmark_b_prompts_en.json`` (same directory), backs up the current
``raw/benchmark_outputs/benchmark_b_results.json`` under ``raw/benchmark_outputs/archive/``,
then updates every row: ``question``, ``rubric``; clears ``response``, ``retrieved_context``,
``retrieved_pages``, ``retrieval_distances``, ``latency_seconds``; sets ``status`` to
``pending_route1_rerun`` so ``run_route1_benchmark_b_openwebui.py`` can refill via Open WebUI.

Route~2 must be re-executed separately (``studio_route2_eval_batch.py``) after this migration.
"""

from __future__ import annotations

import argparse
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def main() -> None:
    root = repo_root()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--benchmark-json",
        type=Path,
        default=root / "raw" / "benchmark_outputs" / "benchmark_b_results.json",
    )
    parser.add_argument(
        "--prompts-en",
        type=Path,
        default=Path(__file__).resolve().parent / "benchmark_b_prompts_en.json",
    )
    args = parser.parse_args()

    prompts = json.loads(args.prompts_en.read_text(encoding="utf-8"))
    data = json.loads(args.benchmark_json.read_text(encoding="utf-8"))

    archive_dir = root / "raw" / "benchmark_outputs" / "archive"
    archive_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    backup = archive_dir / f"benchmark_b_results_pt_{stamp}.json"
    shutil.copy2(args.benchmark_json, backup)
    print(f"Backed up to {backup}")

    for row in data:
        pid = str(row.get("prompt_id", "")).strip()
        if pid not in prompts:
            raise SystemExit(f"Missing English prompt for {pid!r} in {args.prompts_en}")
        en = prompts[pid]
        row["question"] = en["question"]
        row["rubric"] = en["rubric"]
        row["response"] = ""
        row["retrieved_context"] = ""
        row["retrieved_pages"] = []
        row["retrieval_distances"] = []
        row["latency_seconds"] = 0.0
        row["status"] = "pending_route1_rerun"
        row["rag_enabled"] = bool(row.get("rag_enabled", True))

    args.benchmark_json.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {args.benchmark_json} ({len(data)} rows, English prompts, cleared R1 fields)")


if __name__ == "__main__":
    main()
