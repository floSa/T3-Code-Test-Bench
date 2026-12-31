#!/usr/bin/env bash
# Confie une tâche depuis un terminal ou un programme, dans le mode de départ réglé dans T3 Code, et attend la réponse.
t3() { docker exec -w /projets/velo-boutique essai-t3code t3 "$@"; }
t3 thread start . "Bonjour" --provider opencode --model local/chat --wait 2>&1 | sed -E 's/mcp:[0-9a-f-]+/(identifiant du fil)/'
