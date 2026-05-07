#!/usr/bin/env bash
# Back-compat wrapper — prefer scripts/bootstrap_runpod_unsloth_venv.sh
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
export VENV_DIR="${VENV_DIR:-$ROOT/.venv}"
exec "$ROOT/scripts/bootstrap_runpod_unsloth_venv.sh" "$@"
