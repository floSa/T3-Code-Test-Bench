#!/usr/bin/env bash
# Installation rejouable et idempotente de T3 Code 0.1.18.
# Journal : banc-essai/resultats/t3code/installation-<date>.log (chaque erreur rencontrée y reste : elle nourrit le dépannage).
set -euo pipefail
cd "$(dirname "$0")/.."
set -a; . banc-essai/communs/banc.env; set +a
D="$PWD/donnees/$SOLUTION"
LOG="banc-essai/resultats/$SOLUTION/installation-$(date +%F).log"
mkdir -p "$D" "$(dirname "$LOG")"
exec > >(tee -a "$LOG") 2>&1
echo "=== installation $(date -Iseconds)"
t0=$(date +%s)

# 1. compose officiel à la version figée (copie gardée dans le dépôt, empreinte vérifiée)
OFF=service/officiel/docker-compose.yml
mkdir -p service/officiel
[ -f "$OFF" ] || curl -sSfL "REPLACE_URL_DU_COMPOSE_OFFICIEL_A_LA_VERSION" -o "$OFF"
echo "REPLACE_SHA256  $OFF" | sha256sum -c -

# 2. secrets générés localement, une seule fois (jamais affichés, jamais suivis par git)
if [ ! -f "$D/.env" ]; then
  umask 077
  cat > "$D/.env" <<EOT
DONNEES=../../donnees/$SOLUTION
# REPLACE : variables obligatoires de l'application ; secrets générés ici par : openssl rand -hex 32
EOT
fi
. "$D/.env"
ID=donnees/IDENTIFIANTS-LOCAUX.txt
if ! grep -q "$NOM" "$ID" 2>/dev/null; then
  umask 077
  cat >> "$ID" <<EOT
== $NOM (identifiants fictifs locaux, générés le $(date +%F)) ==
Interface : $URL_UI
# REPLACE : compte et mot de passe de l'application
EOT
fi

# 3. réseau, démarrage, attente de l'état sain
docker network inspect "$RESEAU" >/dev/null 2>&1 || docker network create "$RESEAU" >/dev/null
service/compose.sh up -d
pret=0
for _ in $(seq 120); do curl -s -m 5 -o /dev/null -w '%{http_code}' "$URL_UI/" | grep -qE '^(200|30[0-9])$' && { pret=1; break; }; sleep 2; done
[ $pret = 1 ] || { echo "ÉCHEC : pas de réponse sur $URL_UI après 4 minutes"; service/compose.sh logs --tail 50; exit 1; }
echo "interface : prête sur $URL_UI"

# 4. configuration initiale (REPLACE : compte, réglages, branchements) puis vérification fonctionnelle minimale
# (importer un document ou créer un objet, obtenir un résultat visible)

# ports : uniquement 127.0.0.1
docker ps --filter "label=com.docker.compose.project=${PREFIXE}-${SOLUTION}" --format '{{.Names}} {{.Ports}}'
echo "durée : $(( $(date +%s) - t0 )) s"
