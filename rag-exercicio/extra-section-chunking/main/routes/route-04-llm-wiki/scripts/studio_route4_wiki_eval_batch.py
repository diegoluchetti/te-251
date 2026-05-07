"""Batch Route 4 Studio eval: load each Benchmark B model, run wiki lexical retrieval eval."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path


DEFAULT_MODEL_SLUGS: tuple[tuple[str, str], ...] = (
    ("unsloth/gemma-3-1b-it", "gemma3_1b"),
    ("unsloth/Qwen2.5-0.5B-Instruct", "qwen2_5_0_5b"),
    ("unsloth/Llama-3.2-1B-Instruct", "llama3_2_1b"),
)


def _import_route02_eval():
    import importlib.util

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


def main() -> None:
    ev = _import_route02_eval()
    root = ev.repo_root_from_script()
    route04 = Path(__file__).resolve().parents[1]
    default_parent = route04 / "data" / "outputs" / "route4-studio-eval"

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--studio-url", default="http://127.0.0.1:8888")
    parser.add_argument("--parent-output-dir", type=Path, default=default_parent)
    parser.add_argument("--wiki-root", type=Path, default=route04 / "data" / "wiki")
    parser.add_argument(
        "--benchmark-json",
        type=Path,
        default=root / "raw" / "benchmark_outputs" / "benchmark_b_results.json",
    )
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--temperature", type=float, default=0.2)
    parser.add_argument("--top-p", type=float, default=0.9)
    parser.add_argument("--load-timeout", type=float, default=900.0)
    parser.add_argument("--wait-active-timeout", type=float, default=600.0)
    parser.add_argument("--max-seq-length", type=int, default=4096)
    parser.add_argument("--no-4bit", action="store_true")
    parser.add_argument(
        "--only-slugs",
        default="",
        help="Comma-separated subset: gemma3_1b,qwen2_5_0_5b,llama3_2_1b",
    )
    parser.add_argument("--no-resume", action="store_true")
    args = parser.parse_args()

    only_slugs: set[str] | None = None
    raw_only = (args.only_slugs or "").strip()
    if raw_only:
        only_slugs = {s.strip() for s in raw_only.split(",") if s.strip()}

    ev.load_route02_dotenv()
    token = ev.resolve_studio_bearer_token(args.studio_url)
    hf = (os.environ.get("HF_TOKEN") or os.environ.get("HUGGINGFACE_HUB_TOKEN") or "").strip() or None
    load_4bit = not args.no_4bit

    args.parent_output_dir.mkdir(parents=True, exist_ok=True)
    script = Path(__file__).resolve().parent / "studio_route4_wiki_eval.py"

    for model_path, slug in DEFAULT_MODEL_SLUGS:
        if only_slugs is not None and slug not in only_slugs:
            continue
        out_dir = args.parent_output_dir / slug
        print(f"\n=== R4 {slug} | load {model_path} ===", flush=True)
        ev.studio_inference_unload(args.studio_url, token, model_path)
        ev.studio_inference_load(
            args.studio_url,
            token,
            model_path,
            hf_token=hf,
            max_seq_length=args.max_seq_length,
            load_in_4bit=load_4bit,
            timeout_s=args.load_timeout,
        )
        ev.wait_until_model_active(args.studio_url, token, timeout_s=args.wait_active_timeout)

        cmd = [
            sys.executable,
            str(script),
            "--studio-url",
            args.studio_url,
            "--wiki-root",
            str(args.wiki_root),
            "--benchmark-json",
            str(args.benchmark_json),
            "--output-dir",
            str(out_dir),
            "--top-k",
            str(args.top_k),
            "--temperature",
            str(args.temperature),
            "--top-p",
            str(args.top_p),
        ]
        if not args.no_resume:
            cmd.append("--resume")
        subprocess.run(cmd, check=True)
        print(f"Done {slug} -> {out_dir / 'route4_studio_eval.jsonl'}", flush=True)


if __name__ == "__main__":
    main()
