# RunPod headless runbook (Route 3, option B)

**Arranque do Pod:** podes criar o Pod na **consola web**, por **SSH** (copiar ficheiros) ou pela **API REST** — o agente no IDE **não** usa a tua API key por ti; guia objetivo em [`runpod-api-ssh.md`](runpod-api-ssh.md) com links oficiais ([RunPod overview](https://docs.runpod.io/overview)). **Fluxo recomendado:** segunda janela **Cursor + Remote SSH** no Pod (secção C do guia); sync por script só se preferires: [`Sync-And-Train-RunPod.ps1`](../scripts/Sync-And-Train-RunPod.ps1) / [`sync_and_train_runpod.sh`](../scripts/sync_and_train_runpod.sh) (secção E do guia).

## 1. Local: export dataset

From repo root (`rag-exercicio`):

```bash
python extra-section-chunking/main/routes/route-03-unsloth-finetuning-runpod/scripts/export_sft_jsonl.py \
  --sections-jsonl extra-section-chunking/main/routes/route-02-section-aware-ui-rag/data/sections/part25_sections.jsonl \
  --benchmark-json src/benchmark/benchmark_b_prompts_en.json \
  --out extra-section-chunking/main/routes/route-03-unsloth-finetuning-runpod/data/generated/sft_v1.jsonl
```

Upload `sft_v1.jsonl` to the pod (S3, `scp`, or git-lfs—do not commit large files).

## 2. Pod: environment

- Use an Unsloth-friendly image (CUDA 12.x) or follow [Unsloth install](https://docs.unsloth.ai).
- **Recomendado (RunPod, venv isolada):** usar `scripts/bootstrap_runpod_unsloth_venv.sh` para instalar **Torch 2.4.1** + **Unsloth 2024.12.12 (PyPI)** + deps de **QLoRA**, sem `git+https://github.com/unslothai/unsloth.git` na branch main (essa via puxa torch ≥ 2.11 e quebra stacks antigos).
  ```bash
  cd /workspace/route-03-unsloth-finetuning-runpod
  chmod +x scripts/bootstrap_runpod_unsloth_venv.sh
  # Imagens típicas RunPod com wheels cu121 (ex.: torch 2.4.0+cu121):
  ./scripts/bootstrap_runpod_unsloth_venv.sh
  # Se a imagem usar wheels cu124:
  # TORCH_INDEX=cu124 ./scripts/bootstrap_runpod_unsloth_venv.sh ampere
  source .venv-unsloth/bin/activate
  ```
  Wrapper legado: `scripts/setup_runpod_venv.sh` (cria `.venv` e delega para o bootstrap).
  Pins documentados em `requirements-runpod-cu124-torch24.txt` e no próprio bootstrap.
- **Full fine-tuning (`full_finetune: true`):** o `train_lora.py` actual usa **Transformers puro** (sem importar Unsloth) para evitar patches de atenção incompatíveis; a venv acima ainda serve para **QLoRA** e para ferramentas auxiliares no mesmo Pod.
- Alternativa genérica: `pip install -r requirements-train.txt` e depois Unsloth **só** com extra PyPI alinhada ao teu torch/CUDA (evita `git+https://.../unsloth.git` sem tag de release).
- `huggingface-cli login` (token not in repo).
- Opcional (token no Pod sem colar no chat): copia um `.env` local gitignored para o remoto com `scripts/sync_hf_dotenv_to_runpod.py` (ver `.env.example`); no Pod: `source .env` + `huggingface-cli login --token "$HF_TOKEN" --add-to-git-credential-store`.

## 3. Pod: train (QLoRA / LoRA adapter)

```bash
cd /path/to/rag-exercicio
cp extra-section-chunking/main/routes/route-03-unsloth-finetuning-runpod/configs/train.example.yaml /workspace/train.local.yaml
# Edit dataset_path, output_dir, base_model_id
python extra-section-chunking/main/routes/route-03-unsloth-finetuning-runpod/scripts/train_lora.py --config /workspace/train.local.yaml
```

### 3b. Pod: train (**full fine-tuning**)

Use `configs/train.full_ft.example.yaml` as template: `full_finetune: true`, `use_qlora: false`, and a **non-4-bit** `base_model_id` (bf16/fp16 checkpoint). Expect **higher VRAM** than QLoRA (often 24–40+ GB for 1B + long `max_seq_length`; use a larger RunPod SKU or lower `max_seq_length` / higher `gradient_accumulation_steps`).

Output directory will contain `full_model/` (merged-style full weights), not `adapter/`.

Log in `vault/log.md` (manual): GPU name, CUDA, Unsloth version, wall-clock, final loss, **full_finetune yes/no**.

### 3c. RunPod SKU com orçamento ~**USD 10** (custo vs full FT ~1B)

Para **Llama 3.2 1B** em **full fine-tuning** (bf16 + `adamw_torch`, batch efetivo via `gradient_accumulation_steps`), o gargalo é **VRAM** (pesos + gradientes + estados Adam + activações com `max_seq_length` alto). O YAML em `train.full_ft.example.yaml` (`per_device_train_batch_size: 1`, `gradient_accumulation_steps: 16`, `max_seq_length: 2048`) está calibrado para **não exigir** H100.

| SKU (da lista típica RunPod) | VRAM | Preço/h (indic.) | ~Horas em USD 10 | Notas |
|-------------------------------|------|------------------|------------------|--------|
| **A40** | 48 GB | ~0,44 | ~22 h | **Melhor custo-benefício** para full FT 1B com margem; priorizar se disponibilidade não for bloqueante. |
| RTX PRO 4500 | 32 GB | ~0,64 | ~15 h | Boa segunda opção; costuma aguentar 1B + seq 2048 com GC; se OOM, baixar `max_seq_length` para 1024. |
| RTX 5090 | 32 GB | ~0,99 | ~10 h | Mais cara/h que PRO 4500 para VRAM semelhante; útil se a outra 32 GB estiver indisponível. |
| RTX 4090 | 24 GB | ~0,69 | ~14 h | **Limite:** pode OOM com seq longa; tentar primeiro smoke; sem margem para “qualidade relaxada” do seq length. |
| RTX 4000 Ada / 16–20 GB | — | baixo | — | **Evitar** full FT 1B neste modo. |
| A100 / H100 / PRO 6000 | 80–96+ GB | 1,5–3+ | 3–7 h | Overkill para 1B; **queima o orçamento** sem ganho proporcional em qualidade vs A40. |

**Recomendação prática:** alugar **A40** até esgotar ~USD 10 (ou parar após 1 época + eval se sobrar tempo). **Prova de fumo obrigatória** (§6): poucas centenas de linhas no JSONL, confirmar sem OOM antes da corrida longa — evita perder horas de GPU.

Referência visual de preços: `data/gpu-pods.png` (captura do catálogo; valores podem mudar).

## 4. Download checkpoints

Copy `output_dir` off the pod (`adapter/` for QLoRA or `full_model/` for full FT); keep out of Git.

## 5. Eval (local or pod)

With CUDA and `transformers` (+ `peft` only if using an adapter):

**QLoRA:**

```bash
python extra-section-chunking/main/routes/route-03-unsloth-finetuning-runpod/scripts/eval_route3_benchmark_b.py \
  --base-model <same as training> \
  --adapter-path <path_to_output_dir/adapter> \
  --questions-json src/benchmark/benchmark_b_prompts_en.json \
  --out-jsonl extra-section-chunking/main/routes/route-03-unsloth-finetuning-runpod/data/generated/route3_eval.jsonl \
  --model-label route3_lora_v1
```

**Full fine-tune:** omit `--adapter-path`; point `--base-model` at the saved `full_model` directory (or the same HF id if you only sync config + weights into a folder layout `transformers` expects).

### 5b. Unsloth Studio — mesmas perguntas Benchmark B (paridade paramétrica)

Com o **modelo já carregado** no Studio (GGUF/HF export conforme o teu fluxo Studio):

```bash
# Na máquina onde o Studio está a correr (ex.: localhost:8888)
python extra-section-chunking/main/routes/route-03-unsloth-finetuning-runpod/scripts/studio_route3_benchmark_eval.py \
  --studio-url http://127.0.0.1:8888 \
  --questions-json src/benchmark/benchmark_b_prompts_en.json \
  --output-dir extra-section-chunking/main/routes/route-03-unsloth-finetuning-runpod/data/outputs/route3-studio-eval/llama_ft
```

Credenciais: as mesmas variáveis que `studio_route2_eval.py` (`UNSLOTH_STUDIO_*` ou `.env` em `route-02/.../unsloth-studio-import/.env`).

Depois, regenerar a **tabela única** Llama R1/R2/R3 no paper:

```bash
python extra-section-chunking/main/routes/route-03-unsloth-finetuning-runpod/scripts/aggregate_route3_llama_r123_comparison_tex.py
```

**Interpretação:** não há retrieval na Rota 3; a coluna Mem.\ eff.\ fica ``---''; isolamento/citação usam **rubrica+pergunta** como âncora (não comparável numericamente a R1/R2 como *grounding* em texto CFR injectado). Ver `section_aware_rag_ieee.tex` e legenda da Tab. `route3-llama-r123`.

*(Legado: `aggregate_route3_kpis.py` / `aggregate_route3_hf_offline_kpis.py` geravam tabelas separadas; o PDF IEEE passou a consolidar só `route3_llama_route123_aggregate.tex`.)*

## 6. Smoke: VRAM

Before a long run: set `num_train_epochs: 1`, trim JSONL (`export_sft_jsonl.py --max-rows 500`), confirm no OOM.
