#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENV_FILE="$SCRIPT_DIR/../data/unsloth-studio-import/.env"
if [[ -f "$ENV_FILE" ]]; then
  set -a
  # shellcheck disable=SC1090
  source "$ENV_FILE"
  set +a
fi

STUDIO_URL="${STUDIO_URL:-http://127.0.0.1:8888}"
BOOTSTRAP_FILE="${BOOTSTRAP_FILE:-$HOME/.unsloth/studio/auth/.bootstrap_password}"
SEED_FILE="${1:-$HOME/te251-route2-unsloth-import/part25_section_seed.jsonl}"

if [[ ! -f "$SEED_FILE" ]]; then
  echo "Seed JSONL not found: $SEED_FILE" >&2
  exit 1
fi

PASSWORD=""
if [[ -n "${UNSLOTH_STUDIO_PASSWORD:-}" ]]; then
  PASSWORD="$UNSLOTH_STUDIO_PASSWORD"
elif [[ -f "$BOOTSTRAP_FILE" ]]; then
  PASSWORD="$(tr -d '\r\n' <"$BOOTSTRAP_FILE")"
else
  echo "No password available. Either:" >&2
  echo "  export UNSLOTH_STUDIO_PASSWORD='your-studio-password'" >&2
  echo "or ensure bootstrap file exists: $BOOTSTRAP_FILE" >&2
  exit 1
fi

LOGIN_JSON="$(UNSLOTH_LOGIN_PASSWORD="$PASSWORD" python3 -c "import json, os; print(json.dumps({'username':'unsloth','password':os.environ['UNSLOTH_LOGIN_PASSWORD']}))")"

RESP="$(curl -sS -X POST "$STUDIO_URL/api/auth/login" \
  -H 'Content-Type: application/json' \
  -d "$LOGIN_JSON")"

TOKEN="$(python3 -c "import json,sys; print(json.load(sys.stdin).get('access_token',''))" <<<"$RESP")"
if [[ -z "$TOKEN" ]]; then
  echo "Login failed. Response:" >&2
  echo "$RESP" >&2
  exit 1
fi

SEED_BASENAME="$(basename "$SEED_FILE")"
UP="$(curl -sS -X POST "$STUDIO_URL/api/datasets/upload" \
  -H "Authorization: Bearer $TOKEN" \
  -F "file=@${SEED_FILE};filename=${SEED_BASENAME}")"

echo "$UP" | python3 -m json.tool
