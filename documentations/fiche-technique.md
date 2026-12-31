# Fiche technique

Relevé du 26 décembre 2026.

## Composants

| Composant | Version | Source | Licence |
|---|---|---|---|
| T3 Code | 0.1.18, publiée le 26 décembre 2026 | archive de GitHub, SHA-256 `f0e117ca1fd9…` | MIT (code ; marques exclues) |
| OpenCode | 2.6.7 | npm, `@opencode/cli` | MIT |
| Pi | 1.12.0 | npm, `@earendil-works/pi-coding-agent` | MIT |
| Claude Code | 2.1.352 | programme de la machine, monté en lecture seule | propriétaire |
| Image de base | `node:26.15.1-trixie-slim` | `sha256:a74d63785665…` | MIT, Debian |
| Playwright, captures seulement | 1.65.1 | `sha256:0ab41a374313…` | Apache 2.0 |

Playwright 1.66.1 existe ; la 1.65.1, déjà présente, a été gardée. Elle ne sert qu'aux captures.

## Projet

| Point | Valeur |
|---|---|
| Dépôt | <https://github.com/pingdotgg/t3code>, créé le 8 février 2026 |
| Popularité | 112 678 étoiles, 2 839 tickets ouverts |
| Rythme | une version de travail par nuit |
| Agents reconnus | Claude Code, Codex, OpenCode, Grok Build, Antigravity, Kiro, Pi, Muse Code, fx, GitHub Copilot, et tout agent au format ACP |
| Formes | page web, application de bureau, applications iPhone et Android |

## Réglages du dépôt

| Réglage | Valeur | Fichier |
|---|---|---|
| Adresse, cage | `http://127.0.0.1:3773` | `banc-essai/communs/banc.env` |
| Adresse, installation directe | `http://127.0.0.1:3774` | `service/avec-claude.sh` |
| Télémétrie | coupée (`T3CODE_TELEMETRY_ENABLED=false`) | `service/compose.yml` |
| Mémoire de la cage | 3 Go au plus | `service/compose.yml` |
| Contexte annoncé aux agents | 16 384 jetons, 4 096 en sortie | `service/opencode.json`, `service/pi-models.json` |
| Données | `donnees/t3code/`, ignoré par git | `service/compose.yml` |

Fonctionnement : [annexe A5](annexes/A5-fonctionnement-interne.md).
