#!/usr/bin/env bash
# Vérifie que chaque port publié par la solution est lié à 127.0.0.1 et injoignable par l'adresse réseau du poste.
# Lit SOLUTION, PREFIXE et PORTS (ports hôte à tester) dans banc-essai/communs/banc.env. Ne regarde que les conteneurs
# du projet compose <PREFIXE>-<SOLUTION>, ou ceux dont le nom commence ainsi.
# Sortie : banc-essai/resultats/<SOLUTION>/ports-<date>.txt ; code de sortie 1 si aucun conteneur ne tourne, si un port
# est publié ailleurs que sur 127.0.0.1, ou si un conteneur partage le réseau de l'hôte.
cd "$(dirname "$0")/../.."
set -a; . banc-essai/communs/banc.env; set +a
S="banc-essai/resultats/$SOLUTION/ports-$(date +%F).txt"
mkdir -p "$(dirname "$S")"
projet="${PREFIXE}-${SOLUTION}"
liste=$({ docker ps --filter "label=com.docker.compose.project=$projet" --format '{{.Names}}  {{.Ports}}  {{.Networks}}'
          docker ps --filter "name=^${projet}" --format '{{.Names}}  {{.Ports}}  {{.Networks}}'; } | sort -u)
fautifs=$(grep -E '  host$' <<<"$liste"; grep -E '[^ ,]+->' <<<"$liste" | grep -oE '[^ ,]+->[^ ,]+' | grep -vE '^127\.0\.0\.1:')
{
  echo "== $(date -Iseconds)"
  echo "-- ports publiés (docker ps, projet $projet)"
  echo "${liste:-(aucun conteneur en marche : aucune vérification possible)}"
  ip_hote=$(ip -4 -o addr show eth0 2>/dev/null | awk '{print $4}' | cut -d/ -f1)
  echo "-- adresse du poste : ${ip_hote:-inconnue}"
  for port in $PORTS; do
    l=$(curl -s -m 3 -o /dev/null -w '%{http_code}' "http://127.0.0.1:$port/" || true)
    e=$([ -n "$ip_hote" ] && { curl -s -m 3 -o /dev/null -w '%{http_code}' "http://$ip_hote:$port/" || true; } || echo "-")
    echo "port $port : 127.0.0.1 -> HTTP $l ; ${ip_hote:-?} -> HTTP $e (000 = refusé)"
  done
  echo "-- publié ailleurs que sur 127.0.0.1 (doit être vide)"
  echo "${fautifs:-(aucun)}"
} | tee "$S"
[ -n "$liste" ] && [ -z "$fautifs" ]
