# 06. Changer d'agent, déléguer, reprendre

> Ce chapitre apprend à passer un fil d'un agent à un autre, à faire travailler un agent pour un autre et à retrouver un fil après une coupure.
> **Point de départ** : le fil « Note de projet » du chapitre 05.
> **Durée** : environ 10 minutes. **Avant** : chapitre 05.

## Ce qu'il faut savoir

C'est la partie que l'application d'un seul fabricant ne propose pas. Deux gestes à ne pas confondre :

| Geste | Effet |
|---|---|
| Changer d'agent | le même fil continue avec un autre agent |
| Déléguer | l'agent reste le même, mais il confie une tâche à un second agent, dans un fil enfant |

> **Condition.** Pi reçoit de T3 Code une consigne d'environ 22 000 jetons. Les étapes 1 à 4 demandent donc un modèle d'au moins 32 000 jetons de contexte. Avec les 16 384 jetons déclarés par ce dépôt, Pi est refusé. Pour un modèle plus grand, corriger ce nombre dans `service/opencode.json` et `service/pi-models.json`, puis relancer `service/installer.sh`. Les captures viennent du faux modèle.

## Passer le fil à un autre agent

**Étape 1. Choisir le nouvel agent**
*Où* : fil ouvert, nom du modèle en bas à droite de la zone de saisie.
Cliquer sur « chat local », puis sur l'icône de Pi, puis sur « chat local ».

![choix d'un autre agent](../img/06-changer-d-agent/01-changer-d-agent.png)
*Écran : modèles proposés par Pi.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | icône de Pi | nouvel agent |
| 2 | « chat local » | son modèle |

*Résultat* : le fil garde son texte ; Pi répondra au prochain message.

**Étape 2. Continuer**
*Où* : zone de saisie.
Écrire un message et l'envoyer.

![transfert de contexte](../img/06-changer-d-agent/02-transfert.png)
*Écran : le nouvel agent a reçu la conversation.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Transfert de contexte » | T3 Code a donné la conversation au nouvel agent |
| 2 | réponse | ici, un faux modèle confirme avoir reçu l'historique |

*Résultat* : le nouvel agent connaît les messages et le résultat des actions. Le raisonnement et les pièces jointes ne sont pas transmis. Une longue conversation est raccourcie ; répéter une consigne importante dans le message suivant.

## Déléguer une tâche

**Étape 3. Demander la délégation**
*Où* : nouveau fil (icône au crayon), avec Pi.
Écrire `Délègue à OpenCode l'écriture d'une fiche.` L'agent prépare la tâche et demande l'autorisation.

![demande de délégation](../img/06-changer-d-agent/03-demande-de-delegation.png)
*Écran : la tâche que Pi veut confier.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Approbation de commande » | texte exact de la tâche, agent visé, espace de travail à part |
| 2 | « Approuver » | lance le second agent |

Le faux modèle a choisi ici la tâche et le titre « Note du projet ». Ce fil enfant n'est pas le fil « Note de projet » du chapitre 05.

*Résultat* : un fil enfant démarre.

**Étape 4. Approuver pour l'agent enfant**
*Où* : même fil.
Les demandes de l'enfant remontent ici. Le texte technique au milieu de la capture vient du faux modèle.

![tâche déléguée](../img/06-changer-d-agent/04-tache-deleguee.png)
*Écran : le fil parent et son agent enfant.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Note du projet » | fil enfant ; un clic l'ouvre |
| 2 | « Approbation requise par » | l'enfant demande une autorisation |
| 3 | « Approve » | répond sans changer de fil |
| 4 | « Lignée » | liste des agents enfants |

*Résultat* : à la fin, le résultat revient au parent, qui reprend la main. L'enfant n'a jamais plus de droits que le parent.

## Reprendre après une coupure

Si T3 Code s'arrête brutalement pendant qu'un agent travaille, il relance le fil au redémarrage. Essai fait avec les trois agents : la réponse coupée est perdue, le fil repart et garde ses messages. L'essai portait sur des fils d'une seule demande, avec le faux modèle. Après trois plantages de suite, T3 Code attend un message (documentation officielle).

Une **approbation en attente** au moment de l'arrêt est annulée : le fil s'arrête sans rien exécuter. Renvoyer un message pour le relancer.

## Suivre la consommation

**Étape 5. Autoriser ou refuser la lecture**
*Où* : icône en barres, en bas à gauche, ou touches Ctrl et U.
Couper l'interrupteur des agents à ne pas lire, puis répondre.

![autorisation de lire la consommation](../img/06-changer-d-agent/05-autoriser-la-lecture.png)
*Écran : question posée à la première ouverture.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Claude » | lit l'historique de toutes les sessions de l'ordinateur, et la connexion |
| 2 | « Ne pas autoriser » | aucune lecture |
| 3 | « Autoriser » | lit les agents dont l'interrupteur est actif |

*Résultat* : trois onglets, « Coût », « Tokens » et « Limites ». Le coût est une estimation au tarif de l'API, pas la somme payée avec un abonnement.

---

*Version décrite : T3 Code 0.1.18, essais du 26 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
