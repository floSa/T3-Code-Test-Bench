# A3. Automatiser

> **Objet** : lire et lancer des fils depuis un terminal, un programme ou un autre agent.
> **Prérequis** : chapitres 02 et 08.
> **Version décrite** : T3 Code 0.1.18, essais du 26 décembre 2026
> **Statut des informations** : [Vérifié] essai exécuté dans ce dépôt ; [Source] documentation citée ; [Estimation] calcul ou jugement ; [À tester] non essayé
> **Précautions** : un programme lancé sans personne devant l'écran n'a personne pour approuver ; ne pas compenser par « Accès complet ».

## Sommaire

- [Ligne de commande](#ligne-de-commande)
- [Accès limité pour un programme](#accès-limité-pour-un-programme)
- [Serveur MCP](#serveur-mcp)
- [Dépannage](#dépannage)
- [Sources](#sources)

## Ligne de commande

[Vérifié] Trois exemples dans `banc-essai/exemples/`, sorties d'origine dans `sorties_verifiees.txt` :

| Exemple | Effet |
|---|---|
| `01-lire-les-fils.sh` | liste les fils et leur état |
| `02-acces-de-lecture.sh` | crée un accès de lecture, s'en sert, le retire |
| `03-confier-une-tache.sh` | lance un fil et attend la réponse |

[Vérifié] `t3 thread start` ne permet pas de choisir le mode de permission : le fil prend le mode de départ réglé dans « Conversations ». Avec `--wait`, le code de sortie vaut 0 si l'agent a fini, 1 en cas d'échec, 2 s'il attend une réponse.

## Accès limité pour un programme

[Vérifié] `t3 auth session issue --scope orchestration:read --ttl 10m` donne un jeton qui lit (200) mais ne peut rien modifier (403). Après `t3 auth session revoke`, il est refusé (401). Sans l'option `--scope`, le jeton peut tout faire.

## Serveur MCP

[Vérifié] Adresse : `http://127.0.0.1:3773/mcp`. L'autorisation passe par une page du navigateur (OAuth), avec un code à usage unique. Un agent autorisé en lecture voit la liste complète des 68 outils, mais ceux qui modifient lui sont refusés.

[Source] Depuis Claude Code : `claude mcp add --transport http t3 http://127.0.0.1:3773/mcp`, puis `claude mcp login t3`. L'autorisation dure 30 jours. [À tester] Non essayé : cette commande écrit dans la configuration de Claude Code.

## Dépannage

| Signe | Cause | Remède |
|---|---|---|
| 401 | jeton absent, expiré ou retiré | en créer un autre |
| 403 `insufficient_scope` | jeton de lecture employé pour agir | donner le droit voulu |
| `capability_denied` | agent MCP en lecture seule | le reconnecter avec un autre niveau |
| `runtime_mode_escalation_denied` | mode demandé plus large que celui accordé | demander un mode plus strict |

## Sources

- Résultats : [accès](../../banc-essai/resultats/t3code/acces-2026-12-26.txt), [MCP](../../banc-essai/resultats/t3code/essai-mcp-2026-12-26.txt)
- Documentation officielle, étiquette `v0.1.18` : <https://github.com/pingdotgg/t3code/tree/v0.1.18/docs/user>
