# Route 3 (Unsloth fine-tuning on RunPod) — draft implementation plan

Status: **Option B scaffold implemented** under `extra-section-chunking/main/routes/route-03-unsloth-finetuning-runpod/` (export, `train_lora.py`, eval harness, runbook). First GPU run still **pending** (owner: SKU + HF model).

## Goal

Compare **parametric memory** (LoRA/QLoRA on Part~25–style tasks) against **external memory** (R1/R2) on the **same Benchmark B problem framing**, using the same sub-1B model families where feasible.

## Constraints (owner decisions)

- **Budget:** RunPod (or equivalent) hourly GPU; pick **one** primary GPU class for reproducibility (e.g. A40/L40S/4090 — to be confirmed after price/availability check).
- **Data:** Reuse validated section records and Benchmark B prompts; training mix should include direct section QA, multi-section synthesis, modal-language probes, citation-required answers, and abstention when context is insufficient (already sketched in the IEEE draft).
- **Safety:** no secrets in repo; HF tokens and RunPod API keys only in local env / CI secrets.

## Phases

1. **Export training JSONL** from `part25_sections.jsonl` + benchmark seeds (script TBD under `route-03-unsloth-finetuning-runpod/`).
2. **Notebook or headless Unsloth** train LoRA with frozen hyperparameters logged in `vault/log.md` (lr, epochs, max seq length, base model HF id).
3. **Export merged model or adapter** + optional GGUF for local smoke tests.
4. **Evaluation harness** aligned with Benchmark B (same prompts as R1/R2); store outputs under `raw/benchmark_outputs/` or route-specific `data/outputs/`.
5. **Paper row:** fill Route~3 column in the comparison matrix; latency = train wall-clock + inference (disclose separately).

## Open questions (need owner input)

- Which **base checkpoint** mirrors production best (same as Ollama tag vs HF `unsloth/...` id)?
- Train **one** representative model first vs all three (cost trade-off).
- Whether to serve fine-tuned weights via **Ollama** (import) or **Studio** for apples-to-apples with R2.

## Next step after owner wakes

Schedule a short pass: pick GPU SKU, cap trial budget (USD), confirm dataset v1 freeze, then implement phase 1 exporter.
