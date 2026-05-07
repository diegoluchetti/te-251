"""Headless Unsloth training on a CUDA machine (RunPod).

Supports:
- **QLoRA** (default): 4-bit base + LoRA adapters via ``get_peft_model``.
- **Full fine-tuning**: all trainable base weights (``full_finetune: true``); **no** 4-bit load.

Install Unsloth per https://docs.unsloth.ai before running.
"""

from __future__ import annotations

import argparse
import json
import random
import time
from pathlib import Path
from typing import Any

import yaml


def load_yaml(path: Path) -> dict[str, Any]:
    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_jsonl_messages(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            if "messages" not in obj:
                continue
            rows.append(obj)
    return rows


def split_rows(
    rows: list[dict[str, Any]],
    train_ratio: float,
    val_ratio: float,
    test_ratio: float,
    seed: int,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    if train_ratio <= 0:
        raise SystemExit("train_ratio must be > 0.")
    if val_ratio < 0 or test_ratio < 0:
        raise SystemExit("val_ratio and test_ratio must be >= 0.")
    total_ratio = train_ratio + val_ratio + test_ratio
    if total_ratio <= 0:
        raise SystemExit("At least one split ratio must be > 0.")
    if total_ratio > 1.0:
        raise SystemExit("train_ratio + val_ratio + test_ratio must be <= 1.0.")

    shuffled = list(rows)
    random.Random(seed).shuffle(shuffled)
    n = len(shuffled)

    n_train = int(n * train_ratio)
    n_val = int(n * val_ratio)
    n_test = int(n * test_ratio)

    used = n_train + n_val + n_test
    if used < n:
        n_train += n - used

    if n_train == 0 and n > 0:
        n_train = 1
        if n_val > 0:
            n_val -= 1
        elif n_test > 0:
            n_test -= 1

    train_rows = shuffled[:n_train]
    val_rows = shuffled[n_train : n_train + n_val]
    test_rows = shuffled[n_train + n_val : n_train + n_val + n_test]
    return train_rows, val_rows, test_rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, required=True)
    args = parser.parse_args()
    cfg = load_yaml(args.config)
    full_finetune = bool(cfg.get("full_finetune", False))
    use_qlora = bool(cfg.get("use_qlora", True)) and not full_finetune

    try:
        import torch
        from datasets import Dataset
        from transformers import (
            AutoModelForCausalLM,
            AutoTokenizer,
            Trainer,
            TrainingArguments,
            default_data_collator,
        )
    except ImportError as e:
        raise SystemExit(
            "Missing dependency (install transformers stack on a CUDA machine). Original error: "
            + str(e)
        ) from e

    if not torch.cuda.is_available():
        raise SystemExit("CUDA is required for this training script.")

    base_model_id = str(cfg["base_model_id"])
    dataset_path = Path(cfg["dataset_path"])
    output_dir = Path(cfg["output_dir"])
    max_seq_length = int(cfg.get("max_seq_length", 2048))
    if full_finetune and bool(cfg.get("use_qlora", False)):
        print(
            "Note: full_finetune=True disables 4-bit / QLoRA (Unsloth incompatible mix).",
            flush=True,
        )

    output_dir.mkdir(parents=True, exist_ok=True)
    rows = load_jsonl_messages(dataset_path)
    if not rows:
        raise SystemExit(f"No training rows with 'messages' in {dataset_path}")

    seed = int(cfg.get("seed", 42))
    train_ratio = float(cfg.get("train_ratio", 0.70))
    val_ratio = float(cfg.get("val_ratio", 0.15))
    test_ratio = float(cfg.get("test_ratio", 0.15))

    if full_finetune:
        dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
        model = AutoModelForCausalLM.from_pretrained(
            base_model_id,
            torch_dtype=dtype,
        )
        tokenizer = AutoTokenizer.from_pretrained(
            base_model_id,
            use_fast=True,
        )
        if tokenizer.pad_token is None and tokenizer.eos_token is not None:
            tokenizer.pad_token = tokenizer.eos_token
        # Full FT path avoids Unsloth monkeypatch conflicts on some stacks.
        model.gradient_checkpointing_enable()
    else:
        try:
            from unsloth import FastLanguageModel
        except ImportError as e:
            raise SystemExit(
                "QLoRA mode requires Unsloth. Install it or set full_finetune: true. "
                f"Original error: {e}"
            ) from e
        model, tokenizer = FastLanguageModel.from_pretrained(
            model_name=base_model_id,
            max_seq_length=max_seq_length,
            dtype=None,
            load_in_4bit=use_qlora,
        )
        if tokenizer.pad_token is None and tokenizer.eos_token is not None:
            tokenizer.pad_token = tokenizer.eos_token
        model = FastLanguageModel.get_peft_model(
            model,
            r=int(cfg.get("lora_r", 16)),
            lora_alpha=int(cfg.get("lora_alpha", 16)),
            lora_dropout=float(cfg.get("lora_dropout", 0.0)),
            bias="none",
            use_gradient_checkpointing="unsloth",
            random_state=seed,
            use_rslora=False,
            loftq_config=None,
        )

    train_rows, val_rows, test_rows = split_rows(
        rows=rows,
        train_ratio=train_ratio,
        val_ratio=val_ratio,
        test_ratio=test_ratio,
        seed=seed,
    )
    if not train_rows:
        raise SystemExit("Split produced empty train set; adjust ratios.")
    print(
        f"Dataset split -> train={len(train_rows)} val={len(val_rows)} test={len(test_rows)}",
        flush=True,
    )

    train_ds = Dataset.from_list([{"messages": r["messages"]} for r in train_rows])
    val_ds = Dataset.from_list([{"messages": r["messages"]} for r in val_rows]) if val_rows else None
    test_ds = Dataset.from_list([{"messages": r["messages"]} for r in test_rows]) if test_rows else None

    def formatting_prompts_func(examples: dict[str, Any]) -> dict[str, Any]:
        texts = [
            tokenizer.apply_chat_template(msgs, tokenize=False)
            for msgs in examples["messages"]
        ]
        return {"text": texts}

    train_ds = train_ds.map(
        formatting_prompts_func,
        batched=True,
        remove_columns=["messages"],
    )
    if val_ds is not None:
        val_ds = val_ds.map(
            formatting_prompts_func,
            batched=True,
            remove_columns=["messages"],
        )
    if test_ds is not None:
        test_ds = test_ds.map(
            formatting_prompts_func,
            batched=True,
            remove_columns=["messages"],
        )

    def tokenize_for_lm(examples: dict[str, Any]) -> dict[str, Any]:
        out = tokenizer(
            examples["text"],
            truncation=True,
            max_length=max_seq_length,
            padding="max_length",
        )
        out["labels"] = [ids[:] for ids in out["input_ids"]]
        return out

    train_ds = train_ds.map(tokenize_for_lm, batched=True, remove_columns=["text"])
    if val_ds is not None:
        val_ds = val_ds.map(tokenize_for_lm, batched=True, remove_columns=["text"])
    if test_ds is not None:
        test_ds = test_ds.map(tokenize_for_lm, batched=True, remove_columns=["text"])

    use_bf16 = torch.cuda.is_bf16_supported()
    optim = str(cfg.get("optim", "adamw_8bit" if not full_finetune else "adamw_torch"))
    eval_steps = int(cfg.get("eval_steps", cfg.get("logging_steps", 10)))
    has_eval = val_ds is not None and len(val_rows) > 0
    training_args = TrainingArguments(
        output_dir=str(output_dir),
        per_device_train_batch_size=int(cfg.get("per_device_train_batch_size", 1)),
        gradient_accumulation_steps=int(cfg.get("gradient_accumulation_steps", 8)),
        warmup_ratio=float(cfg.get("warmup_ratio", 0.03)),
        num_train_epochs=float(cfg.get("num_train_epochs", 1)),
        learning_rate=float(cfg.get("learning_rate", 2e-5 if full_finetune else 2e-4)),
        logging_steps=int(cfg.get("logging_steps", 10)),
        save_steps=int(cfg.get("save_steps", 200)),
        eval_steps=eval_steps,
        seed=seed,
        bf16=use_bf16,
        fp16=not use_bf16,
        optim=optim,
        group_by_length=True,
        evaluation_strategy="steps" if has_eval else "no",
        save_strategy="steps",
        load_best_model_at_end=bool(cfg.get("load_best_model_at_end", has_eval)),
        metric_for_best_model=str(cfg.get("metric_for_best_model", "eval_loss")),
        greater_is_better=bool(cfg.get("greater_is_better", False)),
        report_to="none",
    )

    trainer = Trainer(
        model=model,
        tokenizer=tokenizer,
        train_dataset=train_ds,
        eval_dataset=val_ds,
        args=training_args,
        data_collator=default_data_collator,
    )

    t0 = time.perf_counter()
    train_result = trainer.train()
    elapsed = time.perf_counter() - t0
    val_metrics: dict[str, Any] = {}
    test_metrics: dict[str, Any] = {}
    if has_eval:
        val_metrics = trainer.evaluate(eval_dataset=val_ds)
    if test_ds is not None and len(test_rows) > 0:
        test_metrics = trainer.evaluate(eval_dataset=test_ds, metric_key_prefix="test")

    if full_finetune:
        save_dir = output_dir / "full_model"
        save_dir.mkdir(parents=True, exist_ok=True)
        model.save_pretrained(str(save_dir))
        tokenizer.save_pretrained(str(save_dir))
        artifact_msg = f"Full weights saved to {save_dir}"
    else:
        adapter_dir = output_dir / "adapter"
        adapter_dir.mkdir(parents=True, exist_ok=True)
        model.save_pretrained(str(adapter_dir))
        tokenizer.save_pretrained(str(adapter_dir))
        artifact_msg = f"LoRA adapter saved to {adapter_dir}"

    meta = {
        "base_model_id": base_model_id,
        "dataset_path": str(dataset_path.resolve()),
        "rows_total": len(rows),
        "train_rows": len(train_rows),
        "val_rows": len(val_rows),
        "test_rows": len(test_rows),
        "split": {
            "train_ratio": train_ratio,
            "val_ratio": val_ratio,
            "test_ratio": test_ratio,
        },
        "wall_clock_seconds": round(elapsed, 3),
        "train_metrics": getattr(train_result, "metrics", {}),
        "val_metrics": val_metrics,
        "test_metrics": test_metrics,
        "full_finetune": full_finetune,
        "use_qlora": use_qlora,
        "config": cfg,
    }
    (output_dir / "train_meta.json").write_text(
        json.dumps(meta, indent=2, default=str), encoding="utf-8"
    )
    print(f"Done. {artifact_msg} | train_s={elapsed:.1f}")


if __name__ == "__main__":
    main()
