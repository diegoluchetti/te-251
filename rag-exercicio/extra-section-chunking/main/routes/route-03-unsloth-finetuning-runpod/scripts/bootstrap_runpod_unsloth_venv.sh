#!/usr/bin/env bash
# Route 3 — venv reprodutível no RunPod: Torch 2.4.x + Unsloth 2024.12.12 (PyPI) + deps QLoRA.
#
# Porquê este script:
# - Evita `pip install unsloth @ git+...` na branch main (puxa torch>=2.11 e quebra o stack).
# - Instala `unsloth==2024.12.12` com `--no-deps` e depois pins explícitos, para NÃO puxar build de flash-attn
#   (comum falhar em build isolation sem torch visível).
# - No fim, faz re-pin explícito de `torch==2.4.1` (o resolver pode tentar alinhar a 2.4.0 por metadados do xformers).
#
# Uso (na pasta route-03-unsloth-finetuning-runpod):
#   chmod +x scripts/bootstrap_runpod_unsloth_venv.sh
#   ./scripts/bootstrap_runpod_unsloth_venv.sh              # A40 / Ampere, index cu121 (default)
#   TORCH_INDEX=cu124 ./scripts/bootstrap_runpod_unsloth_venv.sh ampere
#   ./scripts/bootstrap_runpod_unsloth_venv.sh standard    # extra cu*-torch240 não-Ampere
#
# Modos do train_lora.py:
# - full_finetune: true  → Transformers puro (não importa Unsloth).
# - full_finetune: false → QLoRA via Unsloth (precisa deste venv).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

ARCH="${1:-ampere}"
TORCH_INDEX="${TORCH_INDEX:-cu121}"

case "$ARCH" in
  ampere|a40|A40|standard|nonampere|turing) ;;
  *)
    echo "Usage: $0 [ampere|standard]" >&2
    echo "  ampere|standard — reservado para futuras variantes (hoje o pin é o mesmo)" >&2
    exit 2
    ;;
esac

case "$TORCH_INDEX" in
  cu121|cu124) ;;
  *)
    echo "TORCH_INDEX must be cu121 or cu124 (got: $TORCH_INDEX)" >&2
    exit 2
    ;;
esac

TORCH_URL="https://download.pytorch.org/whl/${TORCH_INDEX}"

VENV_DIR="${VENV_DIR:-$ROOT/.venv-unsloth}"
if [[ -n "${VIRTUAL_ENV:-}" ]]; then
  echo "Already inside venv: $VIRTUAL_ENV — run: deactivate" >&2
fi

python3 -m venv "$VENV_DIR"
# shellcheck source=/dev/null
source "$VENV_DIR/bin/activate"

python -m pip install -U pip setuptools wheel

python -m pip install torch==2.4.1 --index-url "$TORCH_URL"

echo "Installing Unsloth with --no-deps (avoids flash-attn builds pulled by some optional extra chains)." >&2
python -m pip install --no-deps "unsloth==2024.12.12" "unsloth_zoo==2024.12.7"

python -m pip install \
  "transformers==4.46.3" \
  "trl==0.12.0" \
  "datasets==3.0.0" \
  "peft==0.13.2" \
  "accelerate==1.0.1" \
  "xformers==0.0.27.post2" \
  "bitsandbytes==0.44.1" \
  "sentencepiece>=0.2.0" \
  "pyyaml>=6.0" \
  "huggingface_hub>=0.24.0" \
  "packaging" \
  "psutil" \
  "tqdm" \
  "pillow" \
  "tyro" \
  "hf-transfer" \
  "protobuf>=3.20,<4" \
  "cut-cross-entropy==24.12.3"

echo "Re-pinning torch==2.4.1 from ${TORCH_URL} (resolver may have pulled torch 2.4.0 for xformers metadata)." >&2
python -m pip install --force-reinstall torch==2.4.1 --index-url "$TORCH_URL"

python - <<'PY'
import torch
print("torch:", torch.__version__, "cuda:", torch.version.cuda, "cuda_available:", torch.cuda.is_available())
import transformers
print("transformers:", transformers.__version__)
import trl
print("trl:", trl.__version__)
import unsloth
print("unsloth OK")
PY

echo
echo "Activate:"
echo "  source $VENV_DIR/bin/activate"
echo "Then:"
echo "  huggingface-cli login"
echo "  python scripts/train_lora.py --config /workspace/train.local.yaml"
