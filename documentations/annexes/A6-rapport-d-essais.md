# A6. Rapport d'essais

> **Objet** : méthode, résultats, constats inattendus, points non essayés.
> **Prérequis** : aucun.
> **Version décrite** : T3 Code 0.1.18, OpenCode 2.6.7, Pi 1.12.0, Claude Code 2.1.352, essais du 26 décembre 2026
> **Statut des informations** : [Vérifié] essai exécuté dans ce dépôt ; [Source] documentation citée ; [Estimation] calcul ou jugement ; [À tester] non essayé
> **Précautions** : les essais écrivent dans la cage et `captures/neuf.sh` efface ses fils.

## Sommaire

- [Méthode](#méthode)
- [Résultats](#résultats)
- [Constats inattendus](#constats-inattendus)
- [Défauts du banc, trouvés et corrigés](#défauts-du-banc-trouvés-et-corrigés)
- [Non testé](#non-testé)
- [Dépannage](#dépannage)
- [Sources](#sources)

## Méthode

Chaque geste du manuel a été fait à la souris par un programme (Playwright), qui prend les captures. Permissions, reprise et captures emploient un **faux modèle** qui répond toujours la même action : on mesure T3 Code et l'agent, pas le talent d'un modèle. La qualité, elle, est mesurée avec un vrai modèle local ([A1](A1-evaluation.md)). Le réseau est écouté depuis l'extérieur du programme, paquet par paquet.

## Résultats

| Essai | Résultat [Vérifié] | Preuve |
|---|---|---|
| Installation sur la machine, puis retrait | réussi ; `~/.claude` inchangé après un démarrage sans fil | [machine](../../banc-essai/resultats/t3code/machine-2026-12-26.txt) |
| Accès avec et sans droit | 11 sur 11 | [accès](../../banc-essai/resultats/t3code/acces-2026-12-26.txt) |
| Permissions, 3 modes, 3 agents, 4 gestes | 36 cas relevés | [permissions](../../banc-essai/resultats/t3code/permissions-2026-12-26.txt) |
| Agent extérieur par MCP | 2 refus attendus, puis accès coupé | [MCP](../../banc-essai/resultats/t3code/essai-mcp-2026-12-26.txt) |
| Coupure brutale, 3 agents | 3 fils repris sur 3 | [reprise](../../banc-essai/resultats/t3code/reprise-2026-12-26.txt) |
| Sauvegarde, restauration, redémarrage | réussi | [exploitation](../../banc-essai/resultats/t3code/exploitation-2026-12-26.txt) |
| Réseau, cinq situations | voir [A5](A5-fonctionnement-interne.md) | fichiers `reseau-*` |
| Port ouvert sur la machine seulement | réussi | [ports](../../banc-essai/resultats/t3code/ports-2026-12-26.txt) |
| Tâches réelles, modèle local | OpenCode 16 sur 20 ; Pi refusé, contexte trop court ([A1](A1-evaluation.md)) | [OpenCode](../../banc-essai/resultats/t3code/banc-2026-12-26-opencode.json), [Pi](../../banc-essai/resultats/t3code/banc-2026-12-26-pi.json) |

## Constats inattendus

1. Le réglage de départ est « Accès complet » : sans intervention, le premier fil agit sans rien demander.
2. « Supervisé » ne protège pas la lecture. Pi lit hors du projet, Pi et Claude Code lisent le fichier `.env`, sans question.
3. Avec OpenCode, la carte d'approbation d'une modification ne montre que le nom du fichier.
4. Pour autoriser un agent extérieur, « Lecture seule » est choisi au départ, mais passe à « Auto » dès que le code est collé.
5. Pi, léger seul (4 outils, 1 400 jetons), devient le plus lourd dans T3 Code (91 outils, 19 500 jetons).
6. Le modèle des titres se rabat tout seul sur Claude Haiku quand le modèle prévu manque : une demande sur l'abonnement, sans question.
7. Une approbation en attente ne survit pas à un redémarrage : le fil est annulé.
8. La documentation dit que Pi en « Auto » se comporte comme « Supervisé ». L'essai montre autre chose : T3 Code lui applique « Accepter les modifications automatiquement ».
9. Avec le vrai modèle local, une correction demandée s'est accompagnée d'un changement non demandé dans une autre fonction.
10. Lancé depuis l'application Claude, T3 Code reçoit ses variables internes. Le script du dépôt les retire.

## Défauts du banc, trouvés et corrigés

- Le premier essai du mode « Auto » comptait comme « fait » une commande que Claude Code avait refusée : le texte de la réponse est maintenant contrôlé.
- Les variables de Claude Code, posées pour toute la cage, faisaient apparaître des modèles Claude dans Pi : elles ne sont plus données qu'à lui.
- Un exemple lisait une adresse qui répond toujours 200, même sans droit. L'adresse a été changée et la révocation revérifiée.

## Non testé

| Point | Raison |
|---|---|
| Durées avec le modèle local | carte graphique partagée avec d'autres mesures : aucune durée publiée |
| Modèle local plus grand, ou contexte plus long | un seul modèle disponible |
| **Claude Code avec un vrai modèle Claude** (0 échange sur les 6 prévus) | la connexion enregistrée sur la machine avait expiré ; se reconnecter demande le propriétaire du compte |
| Codex, Grok, Copilot et les autres agents avec compte | compte nécessaire |
| T3 Connect, téléphone, notifications | compte et appareil nécessaires |
| Mode « Accès complet » | exclu par prudence |
| Demandes de fusion sur GitHub | compte nécessaire |
| Application de bureau, voix, navigateur intégré, tâches planifiées, liens d'invités | hors du besoin |
| Mise à jour vers une version suivante | aucune version plus récente |
| Windows, macOS | essais sous Linux (WSL2) seulement |
| Longue conversation passée d'un agent à un autre | essai sur un fil court seulement |

## Dépannage

| Signe | Cause | Remède |
|---|---|---|
| Un essai de permission reste bloqué | approbation en attente sur le même fichier | redémarrer la cage entre deux modes |
| La capture échoue après un redémarrage | le navigateur partage le réseau de l'ancien conteneur | relancer `lancer_captures.sh` |

## Sources

- Code et documentation, étiquette `v0.1.18` : <https://github.com/pingdotgg/t3code/tree/v0.1.18>
- Application Claude : <https://code.claude.com/docs/en/desktop>, <https://code.claude.com/docs/en/remote-control>
