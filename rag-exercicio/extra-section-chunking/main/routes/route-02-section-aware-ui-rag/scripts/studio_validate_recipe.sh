#!/usr/bin/env bash
# POST /api/data-recipe/validate with a recipe JSON envelope (recipe + optional run + ui).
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
RECIPE_JSON="${1:?Usage: $0 path/to/recipe.json}"

if [[ ! -f "$RECIPE_JSON" ]]; then
  echo "Recipe file not found: $RECIPE_JSON" >&2
  exit 1
fi

PASSWORD=""
if [[ -n "${UNSLOTH_STUDIO_PASSWORD:-}" ]]; then
  PASSWORD="$UNSLOTH_STUDIO_PASSWORD"
elif [[ -f "$BOOTSTRAP_FILE" ]]; then
  PASSWORD="$(tr -d '\r\n' <"$BOOTSTRAP_FILE")"
else
  echo "Set UNSLOTH_STUDIO_PASSWORD or create $BOOTSTRAP_FILE" >&2
  exit 1
fi

LOGIN_JSON="$(UNSLOTH_LOGIN_PASSWORD="$PASSWORD" python3 -c "import json, os; print(json.dumps({'username':'unsloth','password':os.environ['UNSLOTH_LOGIN_PASSWORD']}))")"

RESP="$(curl -sS -X POST "$STUDIO_URL/api/auth/login" \
  -H 'Content-Type: application/json' \
  -d "$LOGIN_JSON")"

TOKEN="$(python3 -c "import json,sys; print(json.load(sys.stdin).get('access_token',''))" <<<"$RESP")"
if [[ -z "$TOKEN" ]]; then
  echo "Login failed: $RESP" >&2
  exit 1
fi

BODY="$(RECIPE_JSON="$RECIPE_JSON" python3 <<'PY'
import json, os
from pathlib import Path
p = Path(os.environ["RECIPE_JSON"])
print(json.dumps(json.loads(p.read_text(encoding="utf-8"))))
PY
)"

OUT="$(curl -sS -X POST "$STUDIO_URL/api/data-recipe/validate" \
  -H "Authorization: Bearer $TOKEN" \
  -H 'Content-Type: application/json' \
  -d "$BODY")"

echo "$OUT" | python3 -m json.tool
python3 -c "import json,sys; d=json.load(sys.stdin); sys.exit(0 if d.get('valid') else 1)" <<<"$OUT"
