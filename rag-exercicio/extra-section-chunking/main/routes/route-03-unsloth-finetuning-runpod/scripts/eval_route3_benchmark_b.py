"""Evaluate Route 3 model on Benchmark B prompts (English).

Loads a Hugging Face causal LM from ``--base-model`` (local dir or Hub id).
Optional ``--adapter-path`` applies a PEFT LoRA on top. **Full fine-tune:** omit adapter
and point ``--base-model`` at the saved ``full_model`` directory. **No RAG**
(parametric-only contrast). Requires torch + transformers; **peft** only if using an adapter.
CUDA strongly recommended.
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path
from typing import Any

SYSTEM = (
    "You are an aviation regulatory assistant for 14 CFR Part 25 (transport category airplanes). "
    "Answer clearly and cite § 25.x when you refer to a specific section."
)


def load_benchmark(path: Path) -> dict[str, dict[str, str]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    out: dict[str, dict[str, str]] = {}
    for k, v in data.items():
        if isinstance(v, dict):
            out[str(k)] = {
                "question": str(v.get("question", "")),
                "rubric": str(v.get("rubric", "")),
            }
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--base-model", type=str, required=True)
    ap.add_argument("--adapter-path", type=Path, default=None, help="PEFT adapter directory")
    ap.add_argument("--questions-json", type=Path, required=True)
    ap.add_argument("--out-jsonl", type=Path, required=True)
    ap.add_argument("--model-label", type=str, default="route3_peft")
    ap.add_argument("--temperature", type=float, default=0.2)
    ap.add_argument("--max-new-tokens", type=int, default=512)
    args = ap.parse_args()

    try:
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer
    except ImportError as e:
        raise SystemExit(f"Install torch, transformers. {e}") from e

    device = "cuda" if torch.cuda.is_available() else "cpu"
    if device == "cpu":
        print("Warning: CPU inference will be slow.", flush=True)

    tok = AutoTokenizer.from_pretrained(args.base_model, use_fast=True)
    if device == "cuda":
        model = AutoModelForCausalLM.from_pretrained(
            args.base_model,
            torch_dtype=torch.bfloat16,
            device_map="auto",
        )
    else:
        model = AutoModelForCausalLM.from_pretrained(
            args.base_model,
            torch_dtype=torch.float32,
        ).to(device)
    if args.adapter_path and args.adapter_path.is_dir():
        try:
            from peft import PeftModel
        except ImportError as e:
            raise SystemExit(f"Install peft for --adapter-path. {e}") from e
        model = PeftModel.from_pretrained(model, str(args.adapter_path))

    model.eval()
    bench = load_benchmark(args.questions_json)
    args.out_jsonl.parent.mkdir(parents=True, exist_ok=True)

    with args.out_jsonl.open("w", encoding="utf-8") as out_f:
        for prompt_id in sorted(bench.keys()):
            row = bench[prompt_id]
            q = row["question"]
            messages = [
                {"role": "system", "content": SYSTEM},
                {"role": "user", "content": q},
            ]
            if hasattr(tok, "apply_chat_template") and tok.chat_template:
                prompt_text = tok.apply_chat_template(
                    messages, tokenize=False, add_generation_prompt=True
                )
            else:
                prompt_text = f"{SYSTEM}\n\nUser: {q}\n\nAssistant:"
            inputs = tok(prompt_text, return_tensors="pt")
            if device == "cuda":
                inputs = {k: v.to(model.device) for k, v in inputs.items()}
            t0 = time.perf_counter()
            with torch.no_grad():
                gen_kw: dict[str, Any] = {
                    **inputs,
                    "max_new_tokens": int(args.max_new_tokens),
                    "pad_token_id": tok.eos_token_id,
                }
                if args.temperature and args.temperature > 0:
                    gen_kw["do_sample"] = True
                    gen_kw["temperature"] = float(args.temperature)
                else:
                    gen_kw["do_sample"] = False
                out_ids = model.generate(**gen_kw)
            elapsed = time.perf_counter() - t0
            gen = out_ids[0, inputs["input_ids"].shape[1] :]
            text = tok.decode(gen, skip_special_tokens=True).strip()
            record = {
                "prompt_id": prompt_id,
                "question": q,
                "rubric": row.get("rubric", ""),
                "response": text,
                "latency_seconds": round(elapsed, 3),
                "model_label": args.model_label,
                "studio_active_model": args.model_label,
                "route3_parametric_only": True,
                "retrieved_context": "",
                "retrieval_distances": [],
            }
            out_f.write(json.dumps(record, ensure_ascii=False) + "\n")
            print(f"OK {prompt_id} {elapsed:.2f}s", flush=True)

    print(f"Wrote {args.out_jsonl}")


if __name__ == "__main__":
    main()
