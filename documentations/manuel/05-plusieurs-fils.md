# 05. Travailler sur plusieurs fils

> Ce chapitre apprend à faire avancer deux tâches à la fois sans que les agents se gênent.
> **Point de départ** : T3 Code ouvert sur `velo-boutique` ; un premier fil terminé.
> **Durée** : environ 10 minutes. **Avant** : chapitre 03.

## Ce qu'il faut savoir

Deux agents dans le même dossier modifient les mêmes fichiers. Un **espace de travail git** (« worktree » à l'écran) règle le problème : c'est un second dossier du même dépôt, sur sa propre branche. Les changements d'un fil n'arrivent dans le projet qu'après une fusion.

L'espace part du dernier commit. Les changements non enregistrés du projet n'y sont pas.

## Lancer un second fil à part

**Étape 1. Choisir l'espace de travail**
*Où* : page « Nouveau fil », panneau de droite, ligne « Checkout actuel ».
Cliquer sur la ligne, puis sur « Nouveau worktree ».

![choix de l'espace de travail](../img/05-plusieurs-fils/01-choisir-l-espace.png)
*Écran : où l'agent va travailler.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Checkout actuel » | directement dans le dossier du projet |
| 2 | « Nouveau worktree » | dans un dossier à part, sur une nouvelle branche |

*Résultat* : la ligne affiche « Nouveau worktree ».

**Étape 2. Envoyer la demande**
*Où* : zone de saisie.
Écrire `Écris une note dans NOTES.md.`, envoyer, puis approuver.

![second fil dans son espace](../img/05-plusieurs-fils/02-deux-fils.png)
*Écran : deux fils, dont un attend une approbation.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Approbation » | ce fil attend une réponse |
| 2 | « t3-… » | dossier à part, créé pour ce fil |
| 3 | « t3/note-de-projet » | branche de ce fil ; son nom est écrit par le modèle des titres |

*Résultat* : l'agent travaille dans son dossier. L'autre fil peut continuer.

**Étape 3. Comparer avec le projet**
*Où* : ligne « Modifications », une fois le fil terminé.
Cliquer sur la ligne.

![changements du fil](../img/05-plusieurs-fils/03-changements-du-fil.png)
*Écran : ce que la branche ajoute à « main ».*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Modifications » | comparaison avec la branche « main » |
| 2 | « NOTES.md » | fichier nouveau, présent dans ce fil seulement |

*Résultat* : `NOTES.md` n'existe pas dans le dossier du projet.

## Ramener le travail dans le projet

T3 Code sait enregistrer, envoyer et ouvrir une demande de fusion sur un hébergeur git. Cette partie demande un compte et n'a pas été essayée. En local, deux commandes suffisent, dans un terminal :

```bash
git -C <dossier du fil> add -A && git -C <dossier du fil> commit -m "Note de projet"
git -C <dossier du projet> merge t3/note-de-projet
```

## Ranger

- « Clore », au survol d'un fil, le retire de la liste active. Un nouveau message le fait revenir.
- Les espaces de travail restent sur le disque. La page « Worktrees » des paramètres les liste.

## Ce que cela coûte

- Un agent ouvert garde un programme en mémoire. Avec un modèle local, les demandes se suivent au lieu d'avancer ensemble.
- Chaque nouveau fil demande un titre, et parfois un nom de branche, au modèle des titres.

---

*Version décrite : T3 Code 0.1.18, essais du 26 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
