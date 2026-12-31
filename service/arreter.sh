#!/usr/bin/env bash
# Arrête T3 Code (données conservées). Ne touche à aucun service partagé géré ailleurs.
set -euo pipefail
cd "$(dirname "$0")/.."
service/compose.sh stop
echo "T3 Code arrêté."
