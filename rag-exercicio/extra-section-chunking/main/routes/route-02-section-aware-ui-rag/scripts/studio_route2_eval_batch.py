"""Run Route 2 Studio eval for the three Benchmark B models (R2-DD-010) in one go.

Loads each checkpoint via ``POST /api/inference/unload`` (best-effort, then ``/api/inference/load``),
waits for ``active_model``, runs ``run_eval`` into a dedicated subdirectory, then merges Route 1
vs Route 2 with ``compare_route1_route2_bench.py``.

Prerequisites: Unsloth Studio reachable; auth in ``.env`` (see ``studio_route2_eval.py``); models
resolvable by Studio (identifiers below). Optional ``HF_TOKEN`` / ``HUGGINGFACE_HUB_TOKEN`` for gated Hub pulls.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path


# Identifiers from ``GET /api/models/list`` aligned to Ollama Route 1 ids (R2-DD-010).
DEFAULT_MODEL_SLUGS: tuple[tuple[str, str], ...] = (
    ("unsloth/gemma-3-1b-it", "gemma3_1b"),
    ("unsloth/Qwen2.5-0.5B-Instruct", "qwen2_5_0_5b"),
    ("unsloth/Llama-3.2-1B-Instruct", "llama3_2_1b"),
)


def _import_eval():
    import importlib.util

    path = Path(__file__).resolve().parent / "studio_route2_eval.py"
    spec = importlib.util.spec_from_file_location("studio_route2_eval", path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main() -> None:
    ev = _import_eval()
    root = ev.repo_root_from_script()
    route02 = Path(__file__).resolve().parents[1]
    default_parent = route02 / "data" / "outputs" / "route2-studio-eval"

    parser = argparse.ArgumentParser(
        description="Batch Route 2 Studio eval: load 3 models, eval, optional CSV merge vs Route 1."
    )
    parser.add_argument("--studio-url", default="http://127.0.0.1:8888")
    parser.add_argument("--parent-output-dir", type=Path, default=default_parent)
    parser.add_argument(
        "--sections-jsonl",
        type=Path,
        default=route02 / "data" / "sections" / "part25_sections.jsonl",
    )
    parser.add_argument(
        "--benchmark-json",
        type=Path,
        default=root / "raw" / "benchmark_outputs" / "benchmark_b_results.json",
    )
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--temperature", type=float, default=0.2)
    parser.add_argument("--top-p", type=float, default=0.9)
    parser.add_argument("--load-timeout", type=float, default=900.0, help="HTTP timeout for POST /load (seconds).")
    parser.add_argument("--wait-active-timeout", type=float, default=600.0, help="Poll until active model (seconds).")
    parser.add_argument("--max-seq-length", type=int, default=4096)
    parser.add_argument("--no-4bit", action="store_true", help="Set load_in_4bit=false (more VRAM).")
    parser.add_argument("--skip-compare", action="store_true")
    parser.add_argument(
        "--no-resume",
        action="store_true",
        help="Ignore existing route2_studio_eval.jsonl per model directory (full re-run).",
    )
    parser.add_argument(
        "--only-slugs",
        default="",
        metavar="SLUGS",
        help=(
            "Comma-separated output directory slugs to run (subset of gemma3_1b,qwen2_5_0_5b,llama3_2_1b). "
            "Example: --only-slugs llama3_2_1b skips Gemma/Qwen loads after Gemma+Qwen already finished."
        ),
    )
    parser.add_argument(
        "--compare-output-csv",
        type=Path,
        default=root / "extra-section-chunking" / "evaluation" / "retrieval_comparison.csv",
    )
    parser.add_argument(
        "--skip-kpi-tex",
        action="store_true",
        help="Do not regenerate paper/route2_kpis_aggregate.tex after compare.",
    )
    args = parser.parse_args()

    only_slugs: set[str] | None = None
    raw_only = (args.only_slugs or "").strip()
    if raw_only:
        only_slugs = {s.strip() for s in raw_only.split(",") if s.strip()}
        known = {slug for _, slug in DEFAULT_MODEL_SLUGS}
        unknown = only_slugs - known
        if unknown:
            parser.error(
                f"--only-slugs: unknown slug(s) {sorted(unknown)}; use one or more of: {', '.join(sorted(known))}"
            )

    ev.load_route02_dotenv()
    token = ev.resolve_studio_bearer_token(args.studio_url)
    hf = (os.environ.get("HF_TOKEN") or os.environ.get("HUGGINGFACE_HUB_TOKEN") or "").strip() or None
    load_4bit = not args.no_4bit

    args.parent_output_dir.mkdir(parents=True, exist_ok=True)

    for model_path, slug in DEFAULT_MODEL_SLUGS:
        if only_slugs is not None and slug not in only_slugs:
            continue
        out_dir = args.parent_output_dir / slug
        print(f"\n=== {slug} | load {model_path} ===", flush=True)
        ev.studio_inference_unload(args.studio_url, token, model_path)
        ev.studio_inference_load(
            args.studio_url,
            token,
            model_path,
            hf_token=hf,
            max_seq_length=args.max_seq_length,
            load_in_4bit=load_4bit,
            is_lora=False,
            timeout_s=args.load_timeout,
        )
        active = ev.wait_until_model_active(
            args.studio_url,
            token,
            timeout_s=args.wait_active_timeout,
        )
        print(f"active_model={active!r}", flush=True)
        jsonl = ev.run_eval(
            args.studio_url,
            token,
            args.sections_jsonl,
            args.benchmark_json,
            out_dir,
            args.top_k,
            args.temperature,
            args.top_p,
            resume=not args.no_resume,
        )
        print(f"Wrote {jsonl}", flush=True)
        ev.studio_inference_unload(args.studio_url, token, model_path)

    if not args.skip_compare:
        compare = Path(__file__).resolve().parent / "compare_route1_route2_bench.py"
        cmd = [
            sys.executable,
            str(compare),
            "--route1-json",
            str(args.benchmark_json),
            "--route2-jsonl-dir",
            str(args.parent_output_dir),
            "--output-csv",
            str(args.compare_output_csv),
        ]
        print("\n=== compare Route 1 vs Route 2 ===", flush=True)
        print(" ".join(cmd), flush=True)
        subprocess.run(cmd, check=True)

    if not args.skip_kpi_tex:
        agg2 = Path(__file__).resolve().parent / "aggregate_route2_kpis.py"
        agg1 = Path(__file__).resolve().parent / "aggregate_route1_kpis.py"
        print("\n=== aggregate Route 2 KPIs for paper ===", flush=True)
        subprocess.run([sys.executable, str(agg2), "--parent-dir", str(args.parent_output_dir)], check=True)
        print("\n=== aggregate Route 1 KPIs for paper ===", flush=True)
        subprocess.run([sys.executable, str(agg1), "--benchmark-json", str(args.benchmark_json)], check=True)


if __name__ == "__main__":
    main()
