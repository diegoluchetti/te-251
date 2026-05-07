# Route 3 — Unsloth LoRA/QLoRA (RunPod, headless)

**Option B (canonical):** GPU pod + `train_lora.py` + YAML config for reproducibility.

## Design spec

`docs/superpowers/specs/2026-05-02-route-3-runpod-finetune-design.md`

## Implementation plan

`docs/superpowers/plans/2026-05-02-route-3-runpod-finetune.md`

## Layout

| Path | Role |
|------|------|
| `scripts/export_sft_jsonl.py` | Build SFT JSONL from `part25_sections.jsonl` + Benchmark B seeds |
| `scripts/train_lora.py` | Unsloth training: **QLoRA** (default YAML) or **full fine-tuning** (`full_finetune: true`, see `configs/train.full_ft.example.yaml`) |
| `scripts/Sync-And-Train-RunPod.ps1` | Windows: `scp` route-03 + `sft_v1.jsonl`, optional `ssh train_lora.py` |
| `scripts/sync_and_train_runpod.sh` | WSL/Linux: same via env vars |
| `scripts/bootstrap_runpod_unsloth_venv.sh` | Pod: venv `.venv-unsloth` + Torch 2.4.1 + Unsloth **2024.12.12** + deps QLoRA (sem `git main`) |
| `scripts/sync_hf_dotenv_to_runpod.py` | PC: `scp` de `.env` (HF) para o Pod sem ecoar o token |
| `scripts/studio_route3_benchmark_eval.py` | Studio: Benchmark B (mesmas perguntas/decoding que R2; sem retrieval) |
| `scripts/aggregate_route3_llama_r123_comparison_tex.py` | Gera `paper/route3_llama_route123_aggregate.tex` (Llama R1 vs R2 vs R3) |
| `scripts/aggregate_route3_kpis.py` | (Legado) tabela só-R3; substituído pela comparação acima |
| `scripts/aggregate_route3_hf_offline_kpis.py` | (Legado) eval CPU Transformers; não entra no PDF consolidado |
| `.env.example` | Template de variáveis (copiar para `.env` local; nunca commit) |
| `scripts/setup_runpod_venv.sh` | Wrapper: cria `.venv` e chama o bootstrap |
| `requirements-runpod-cu124-torch24.txt` | Pins documentados para o mesmo stack |
| `configs/train.example.yaml` | Example hyperparameters |
| `harness/runbook.md` | Pod setup, env vars, commands |
| `data/generated/` | Local/pod output for datasets and eval (gitignored) |

## Secrets

Never commit HF tokens or RunPod keys. Use environment variables on the pod only.

Prefer workflow **C)** in [`harness/runpod-api-ssh.md`](harness/runpod-api-ssh.md): second Cursor window with **Remote SSH** on the Pod (see [RunPod: Connect to Cursor](https://docs.runpod.io/pods/configuration/connect-to-ide)).

RunPod automation (API / SSH / optional sync scripts): see [`harness/runpod-api-ssh.md`](harness/runpod-api-ssh.md).

## Default section corpus

Prefer `extra-section-chunking/main/routes/route-02-section-aware-ui-rag/data/sections/part25_sections.jsonl` (canonical extract in this repo). Override with `--sections-jsonl`.
