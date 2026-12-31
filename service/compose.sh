#!/usr/bin/env bash
# docker compose pour ce dépôt. Usage : service/compose.sh up -d | stop | logs … | down
set -euo pipefail
cd "$(dirname "$0")/.."
set -a; . banc-essai/communs/banc.env; set +a
CLAUDE_PROGRAMME=$(readlink -f "$HOME/.local/bin/claude" 2>/dev/null || true); export CLAUDE_PROGRAMME
exec docker compose -f service/compose.yml "$@"
