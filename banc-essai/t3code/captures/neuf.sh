#!/usr/bin/env bash
# Repart d'une installation neuve de la cage, pour rejouer tout le manuel. Les données précédentes de la cage sont supprimées.
set -euo pipefail
cd "$(dirname "$0")/../../.."
service/compose.sh down -t 5 >/dev/null 2>&1 || true
docker run --rm -v "$PWD/donnees:/d" essai-t3code:0.1.18 rm -rf /d/t3code/home /d/t3code/projets /d/t3code/navigateur.json /d/t3code/appairage.txt /d/t3code/code-mcp.txt
service/installer.sh | tail -2
sleep 4
banc-essai/t3code/captures/preparer.sh
