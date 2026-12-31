#!/usr/bin/env bash
# Pose la configuration d'OpenCode et de Pi : un seul modèle permis, celui du serveur local décrit dans service/.env.
# La clé n'est pas recopiée : les deux agents la lisent dans la variable LLM_CENTRAL_KEY du conteneur.
set -euo pipefail
cd "$(dirname "$0")/.."
[ -f service/.env ] || { echo "service/.env absent : copier service/.env.example en service/.env, puis le remplir" >&2; exit 1; }
URL=$(grep '^LLM_CENTRAL_URL=' service/.env | cut -d= -f2-)
H=donnees/t3code/home
install -D -m 600 service/opencode.json "$H/.config/opencode/opencode.json"
install -D -m 600 service/pi-settings.json "$H/.pi/agent/settings.json"
sed "s#\$LLM_CENTRAL_URL#$URL#" service/pi-models.json > "$H/.pi/agent/models.json"
echo "agents configurés pour le modèle local"
