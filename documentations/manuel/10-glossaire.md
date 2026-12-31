# 10. Glossaire

> Ce chapitre donne le sens des mots employés dans le manuel.
> **Point de départ** : aucun.
> **Durée** : à consulter au besoin. **Avant** : rien.

| Mot | Sens |
|---|---|
| **Agent de code** | programme qui reçoit une demande, lit et modifie des fichiers, lance des commandes et recommence jusqu'au résultat. Claude Code, OpenCode et Pi en sont. T3 Code n'en est pas un : il les pilote |
| **Appairage** | première connexion d'un navigateur ou d'un téléphone à T3 Code, avec une adresse à usage unique |
| **Approbation** | question posée avant une action : l'agent attend « Approuver » ou « Refuser », écrits « Approve » et « Decline » avec certains agents |
| **Branche** | ligne de travail séparée dans git ; le projet principal ne change pas tant qu'elle n'est pas fusionnée |
| **Cage** | dans ce manuel, le conteneur Docker où tournent T3 Code et ses agents, pour qu'ils ne voient pas les autres fichiers de l'ordinateur. Elle contient le projet d'essai, les données de T3 Code et la clé du modèle local |
| **Checkout** | dossier où se trouvent les fichiers du projet. « Checkout actuel » et « Checkout local » désignent le dossier du projet lui-même |
| **Commit** | version des fichiers enregistrée dans git |
| **Conteneur** | programme isolé du reste de l'ordinateur par Docker, avec ses propres fichiers |
| **Contexte** | tout ce que le modèle relit à chaque réponse : consignes, outils, messages, fichiers lus. Sa taille se compte en jetons et elle est limitée |
| **Délégation** | un agent confie une partie du travail à un autre, dans un fil à part |
| **Dépôt** | dossier suivi par git, avec l'historique de ses versions. Le dépôt « distant » en est la copie sur un serveur |
| **Diff** | liste des lignes retirées et ajoutées dans des fichiers |
| **Espace de travail git** | « worktree » : second dossier du même dépôt, sur sa propre branche. Deux agents peuvent y travailler sans se gêner |
| **Fil** | une conversation avec un agent, liée à un projet |
| **Format OpenAI** | façon la plus répandue de parler à un modèle par le réseau ; la plupart des serveurs de modèles locaux la comprennent |
| **Fournisseur** | dans l'interface, un agent installé et ses réglages |
| **Fusion** | ajout des commits d'une branche dans une autre |
| **Jeton** | selon le cas, morceau de mot lu par un modèle, ou code secret qui ouvre un accès |
| **MCP** | « Model Context Protocol » : façon commune de donner des outils à un agent |
| **Mode de permission** | règle qui dit quand l'agent doit demander avant d'agir |
| **Projet** | dossier de la machine confié à T3 Code |
| **Somme de contrôle** | empreinte d'un fichier ; si elle correspond à celle publiée, le téléchargement est intact |
| **T3 Connect** | service en ligne de l'éditeur, facultatif, qui relie le téléphone à l'ordinateur par internet |
| **Télémétrie** | données d'utilisation envoyées à l'éditeur du logiciel |
| **Transfert de contexte** | conversation donnée au nouvel agent quand on en change en cours de fil ; raccourcie si elle est longue |
| **Tour** | une demande et tout ce que l'agent fait pour y répondre |
| **WSL** | Linux installé dans Windows |

*Version décrite : T3 Code 0.1.18, 26 décembre 2026. Preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
