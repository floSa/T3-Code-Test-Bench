#!/usr/bin/env bash
# Crée un accès limité à la lecture, s'en sert, puis le retire. Le jeton n'est jamais affiché.
SORTIE=$(docker exec essai-t3code t3 auth session issue --scope orchestration:read --ttl 10m --label "exemple lecture" --json)
JETON=$(echo "$SORTIE" | python3 -c "import json,sys; print(json.load(sys.stdin)['token'])")
SESSION=$(echo "$SORTIE" | python3 -c "import json,sys; print(json.load(sys.stdin)['sessionId'])")
lire() { curl -s -o /dev/null -w '%{http_code}\n' -H "Authorization: Bearer $JETON" http://127.0.0.1:3773/api/projects; }
echo "lecture : $(lire)"
docker exec essai-t3code t3 auth session revoke "$SESSION" >/dev/null
echo "après révocation : $(lire)"
