#!/usr/bin/env bash
# Sync route-03 folder + data/generated/sft_v1.jsonl to RunPod and optionally run training.
# Usage:
#   export SSH_TARGET="root@1.2.3.4"
#   export SSH_PORT="22142"
#   export IDENTITY_FILE="$HOME/.ssh/id_ed25519"   # optional
#   export REMOTE_WORKSPACE="/workspace/te251-r3"
#   export TRAIN_CONFIG_REMOTE=""                  # default: $REMOTE_WORKSPACE/route-03-.../train.local.yaml
#   export LOCAL_TRAIN_CONFIG=""                   # optional: scp this file to TRAIN_CONFIG_REMOTE
#   export REMOTE_PYTHON="python3"
#   ./sync_and_train_runpod.sh [--skip-sync] [--skip-train] [--dry-run]
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROUTE3_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
ROUTE3_LEAF="$(basename "$ROUTE3_ROOT")"
SFT_PATH="$ROUTE3_ROOT/data/generated/sft_v1.jsonl"

SKIP_SYNC=0
SKIP_TRAIN=0
DRY_RUN=0
for a in "$@"; do
  case "$a" in
    --skip-sync)  SKIP_SYNC=1 ;;
    --skip-train) SKIP_TRAIN=1 ;;
    --dry-run)    DRY_RUN=1 ;;
    *) echo "Unknown arg: $a" >&2; exit 1 ;;
  esac
done

: "${SSH_TARGET:?Set SSH_TARGET=user@host (from RunPod Connect)}"
SSH_PORT="${SSH_PORT:-22}"
REMOTE_WORKSPACE="${REMOTE_WORKSPACE:-/workspace/te251-r3}"
REMOTE_ROUTE3="${REMOTE_WORKSPACE%/}/$ROUTE3_LEAF"
TRAIN_CONFIG_REMOTE="${TRAIN_CONFIG_REMOTE:-$REMOTE_ROUTE3/train.local.yaml}"
REMOTE_PYTHON="${REMOTE_PYTHON:-python3}"

SSH_OPTS=(-p "$SSH_PORT" -o StrictHostKeyChecking=accept-new)
SCP_OPTS=(-P "$SSH_PORT")
if [[ -n "${IDENTITY_FILE:-}" ]]; then
  SSH_OPTS+=(-i "$IDENTITY_FILE")
  SCP_OPTS+=(-i "$IDENTITY_FILE")
fi

run() {
  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[dry-run] $*"
  else
    "$@"
  fi
}

if [[ "$SKIP_SYNC" -eq 0 ]]; then
  [[ -f "$SFT_PATH" ]] || echo "Warning: missing $SFT_PATH (run export_sft_jsonl.py locally first)" >&2
  run ssh "${SSH_OPTS[@]}" "$SSH_TARGET" "mkdir -p \"$REMOTE_WORKSPACE\" && mkdir -p \"$REMOTE_ROUTE3/data/generated\""
  run scp "${SCP_OPTS[@]}" -r "$ROUTE3_ROOT" "${SSH_TARGET}:${REMOTE_WORKSPACE}/"
  if [[ -f "$SFT_PATH" ]]; then
    run scp "${SCP_OPTS[@]}" "$SFT_PATH" "${SSH_TARGET}:${REMOTE_ROUTE3}/data/generated/sft_v1.jsonl"
  fi
  if [[ -n "${LOCAL_TRAIN_CONFIG:-}" ]]; then
    run scp "${SCP_OPTS[@]}" "$LOCAL_TRAIN_CONFIG" "${SSH_TARGET}:${TRAIN_CONFIG_REMOTE}"
  fi
fi

if [[ "$SKIP_TRAIN" -eq 0 ]]; then
  REMOTE_CMD="cd \"$REMOTE_ROUTE3\" && $REMOTE_PYTHON scripts/train_lora.py --config \"$TRAIN_CONFIG_REMOTE\""
  run ssh "${SSH_OPTS[@]}" "$SSH_TARGET" "$REMOTE_CMD"
fi

echo "Done."
