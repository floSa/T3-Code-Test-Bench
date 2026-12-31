#!/usr/bin/env bash
# T3 Code directement sur la machine, pour piloter le Claude Code déjà installé et connecté.
# Tout ce que T3 Code écrit reste dans donnees/t3code-claude/. Adresse : http://127.0.0.1:3774.
# Usage : service/avec-claude.sh demarrer | lien | arreter | etat | desinstaller
set -euo pipefail
cd "$(dirname "$0")/.."
RACINE=$PWD; D="$RACINE/donnees/t3code-claude"; PORT=3774
set -a; . banc-essai/communs/banc.env; set +a
export T3CODE_HOME="$D/t3" T3CODE_TELEMETRY_ENABLED=false
T3="$D/programme/t3"
# Lancé depuis l'application Claude, ce script hériterait de ses variables internes, qui empêchent Claude Code de se connecter.
for v in $(compgen -e | grep -E '^(CLAUDE|ANTHROPIC|AI_AGENT)' || true); do unset "$v"; done
vivant() { [ -f "$D/pid" ] && kill -0 "$(cat "$D/pid")" 2>/dev/null; }
case "${1:-}" in
demarrer)
  service/telecharger.sh
  if [ ! -x "$T3" ]; then
    mkdir -p "$D/programme"; tar -xzf "donnees/telechargements/t3-$VERSION-linux-x64.tar.gz" -C "$D/programme" --strip-components=1
  fi
  service/projet-jouet.sh "$D/projets/velo-boutique"
  # Le premier démarrage demande une approbation pour chaque action, au lieu de l'accès complet prévu par T3 Code.
  [ -f "$T3CODE_HOME/userdata/settings.json" ] || { mkdir -p "$T3CODE_HOME/userdata"
    echo '{ "defaultRuntimeMode": "approval-required" }' > "$T3CODE_HOME/userdata/settings.json"; }
  vivant && { echo "déjà en marche"; exit 0; }
  cd "$D/projets"
  nohup setsid "$T3" serve --host 127.0.0.1 --port "$PORT" > >(sed -uE "s/(token(=|%3D)|Token: )[A-Z0-9]+/\1(masqué)/g" > "$D/journal.txt") 2>&1 &
  echo $! > "$D/pid"
  for _ in $(seq 60); do curl -sf -o /dev/null "http://127.0.0.1:$PORT/" && break; sleep 1; done
  curl -sf -o /dev/null "http://127.0.0.1:$PORT/" || { echo "pas de réponse : voir donnees/t3code-claude/journal.txt" >&2; exit 1; }
  "$HOME/.local/bin/claude" auth status 2>/dev/null | grep -q '"loggedIn": true' || echo "Attention : Claude Code n'est pas connecté sur cette machine (commande : claude auth login)."
  echo "T3 Code répond sur http://127.0.0.1:$PORT. Pour y entrer : service/avec-claude.sh lien";;
lien) "$T3" auth pairing create --ttl 5m --base-url "http://127.0.0.1:$PORT";;
arreter)
  vivant || { echo "déjà arrêté"; exit 0; }
  kill "$(cat "$D/pid")"; for _ in $(seq 30); do vivant || break; sleep 1; done
  vivant && { echo "toujours en marche : PID $(cat "$D/pid")" >&2; exit 1; }
  rm -f "$D/pid"; echo "T3 Code arrêté";;
etat) vivant && { echo "en marche"; ps -o pid,rss,etime,comm --ppid "$(cat "$D/pid")" -p "$(cat "$D/pid")"; } || echo "arrêté"; ss -ltn | grep ":$PORT " || true;;
desinstaller) "$0" arreter; rm -rf "$D"; echo "supprimé : donnees/t3code-claude/";;
*) sed -n '2,4p' "$0"; exit 2;;
esac
