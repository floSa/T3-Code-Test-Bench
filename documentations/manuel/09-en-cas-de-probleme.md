# 09. En cas de problème

> Ce chapitre apprend à réparer à partir du message affiché.
> **Point de départ** : un message d'erreur ou un comportement inattendu.
> **Durée** : à consulter au besoin. **Avant** : chapitre 02.

<!-- sans-capture : chapitre de consultation, les messages sont cités dans le tableau -->

## Installation et connexion

| Message ou signe | Cause | Remède |
|---|---|---|
| `service/.env absent` | modèle non déclaré | chapitre 02, étape 1 |
| La page demande « Pairing token » | session absente ou expirée, ou adresse déjà utilisée | `service/lien.sh`, puis ouvrir la nouvelle adresse |
| `invalid_credential` | code déjà utilisé, expiré ou retiré | nouvelle adresse |
| La page ne s'ouvre pas | T3 Code arrêté | `service/etat.sh`, puis `service/demarrer.sh` |

## Agents et modèles

| Message ou signe | Cause | Remède |
|---|---|---|
| « Non installé » dans « Fournisseurs » | programme de l'agent introuvable | installer l'agent, ou donner son chemin à la ligne « Commande » |
| « Non connecté » pour Claude | connexion absente ou expirée | dans un terminal : `claude auth login` |
| Claude Code connecté au terminal, mais pas dans T3 Code | T3 Code lancé depuis l'application Claude : il peut hériter de ses variables internes | le lancer depuis un terminal ordinaire ; `service/avec-claude.sh` retire ces variables |
| « the prompt exceeds the model's context window » dès le premier message | modèle local avec une mémoire trop petite pour cet agent | prendre OpenCode, ou un modèle avec plus de contexte (chapitre 07) |
| Des modèles gratuits en ligne apparaissent dans OpenCode | c'est son réglage d'origine | dans la cage, la configuration ne permet que le modèle local |
| « Could not rename the worktree branch » | nom non généré par le modèle des titres, ou refusé par git ; le détail suit le message | sans gravité : la branche garde un nom technique |

## Pendant le travail

| Message ou signe | Cause | Remède |
|---|---|---|
| Un fil reste sur « Travaille depuis… » sans rien demander | un autre fil attend une approbation sur le même fichier | répondre à l'autre fil |
| Fil arrêté après un redémarrage | une approbation était en attente | renvoyer un message |
| L'agent a agi sans rien demander | fil en « Accès complet » | l'arrêter avec le bouton rouge, relire « Modifications ». Changer le mode de ce fil (chapitre 04), puis celui des prochains (chapitre 02, étape 7) |
| Un changement est mauvais | aucun commit n'a été fait | commande à la fin du chapitre 03 |

## Tout remettre à zéro

Sauvegarder, puis supprimer et réinstaller :

```bash
service/sauvegarder.sh
banc-essai/communs/nettoyer.sh
service/installer.sh
```

---

*Version décrite : T3 Code 0.1.18, essais du 26 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
