# 10. Glossaire

> Ce chapitre donne le sens des mots employés dans le manuel.
> **Point de départ** : aucun.
> **Durée** : à consulter au besoin. **Avant** : rien.

| Mot | Sens |
|---|---|
| **Agent de code** | programme qui reçoit une demande, lit et modifie des fichiers, lance des commandes et recommence jusqu'au résultat. Claude Code, OpenCode et Pi en sont. T3 Code n'en est pas un : il les pilote |
| **Appairage** | première connexion d'un navigateur ou d'un téléphone à T3 Code, avec une adresse à usage unique |
| **Approbation** | question posée avant une action : l'agent attend « Approuver » ou « Refuser » |
| **Branche** | ligne de travail séparée dans git ; le projet principal ne change pas tant qu'elle n'est pas fusionnée |
| **Cage** | dans ce manuel, le conteneur Docker où tournent T3 Code et ses agents, pour qu'ils ne voient que le projet d'essai |
| **Contexte** | tout ce que le modèle relit à chaque réponse : consignes, outils, messages, fichiers lus. Sa taille se compte en jetons et elle est limitée |
| **Délégation** | un agent confie une partie du travail à un autre, dans un fil à part |
| **Diff** | liste des lignes retirées et ajoutées dans des fichiers |
| **Espace de travail git** | « worktree » : second dossier du même dépôt, sur sa propre branche. Deux agents peuvent y travailler sans se gêner |
| **Fil** | une conversation avec un agent, liée à un projet |
| **Fournisseur** | dans l'interface, un agent installé et ses réglages |
| **Jeton** | selon le cas, morceau de mot lu par un modèle, ou code secret qui ouvre un accès |
| **MCP** | « Model Context Protocol » : façon commune de donner des outils à un agent |
| **Mode de permission** | règle qui dit quand l'agent doit demander avant d'agir |
| **Projet** | dossier de la machine confié à T3 Code |
| **T3 Connect** | service en ligne de l'éditeur, facultatif, qui relie le téléphone à l'ordinateur par internet |
| **Télémétrie** | données d'utilisation envoyées à l'éditeur du logiciel |
| **Transfert de contexte** | résumé de la conversation donné au nouvel agent quand on en change en cours de fil |
| **WSL** | Linux installé dans Windows |

*Version décrite : T3 Code 0.1.18, 26 décembre 2026. Preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
