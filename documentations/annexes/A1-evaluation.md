# A1. Évaluation

> **Objet** : qualité avec un modèle local, coût caché, verdict argumenté.
> **Prérequis** : chapitres 01 et 07.
> **Version décrite** : T3 Code 0.1.18, OpenCode 2.6.7, Pi 1.12.0, essais du 26 décembre 2026
> **Statut des informations** : [Vérifié] essai exécuté dans ce dépôt ; [Source] documentation citée ; [Estimation] calcul ou jugement ; [À tester] non essayé
> **Précautions** : un seul modèle, un très petit projet, quatre répétitions. Ces chiffres disent si le montage tient, pas ce que vaut un modèle.

## Sommaire

- [Cinq tâches avec un modèle local](#cinq-tâches-avec-un-modèle-local)
- [Pi et Claude Code](#pi-et-claude-code)
- [Demandes en plus](#demandes-en-plus)
- [Verdict](#verdict)
- [Dépannage](#dépannage)
- [Sources](#sources)

## Cinq tâches avec un modèle local

[Vérifié] Modèle : Qwen3.5-4B, 16 384 jetons de contexte, serveur au format OpenAI. Agent : OpenCode, piloté par l'interface de T3 Code en mode « Supervisé ». Un programme tient la place de la personne : il approuve les modifications et les commandes de lecture ou de test, refuse le reste. Un contrôle indépendant juge le résultat.

| Tâche | Contrôle | Réussies | Approbations par essai |
|---|---|---|---|
| corriger | le total est juste, y compris pour un panier vide | 4 sur 4 | 4 à 6 |
| ajouter | la fonction est juste, un test la nomme | 4 sur 4 | 5 à 7 |
| valider | `ValueError` hors de 0 à 100, calcul inchangé | 4 sur 4 | 1 |
| expliquer | aucun fichier modifié, la quantité est citée | 4 sur 4 | 0 ou 1 |
| documenter | les deux vraies fonctions sont citées, 16 lignes au plus | 0 sur 4 | 1 |

**16 sur 20.** Limites de ces contrôles :

- « Expliquer » est jugé de façon large. Une des quatre réponses donne un mauvais chiffre (35 au lieu de 25).
- « Corriger » ne vérifie pas l'absence d'autres changements. Un essai de plus, fait pour la capture du chapitre 07, a réécrit une fonction que personne n'avait demandé de toucher.

Aucune durée n'est publiée : la carte graphique servait à d'autres mesures.

## Pi et Claude Code

[Vérifié] Pi dans T3 Code : refus du serveur dès la première demande, 21 715 jetons pour 16 384 possibles. Pi seul, avec le même modèle, répond correctement à la tâche « expliquer ». La différence vient des 87 outils ajoutés par T3 Code. Aucun réglage pour les retirer n'a été trouvé.

[Vérifié] Claude Code dirigé vers un modèle déclaré à 16 384 jetons : « the prompt exceeds the model's context window » dès le premier message.

[Source] La FAQ de l'éditeur répond « non » à la question des modèles locaux. L'essai précise : non par T3 Code lui-même, oui par OpenCode.

## Demandes en plus

[Vérifié] Chaque nouveau fil envoie une demande de titre au modèle choisi pour cela. Avec le modèle local occupé par le fil lui-même, elle dépasse souvent la limite de 45 secondes, et le titre reste le début de la demande.

[Source] « Suggérer le prochain prompt », actif au départ, ajoute une demande après chaque réponse.

## Verdict

[Estimation]

| Situation | Conseil |
|---|---|
| Claude seulement, sur ordinateur et téléphone | **ne pas installer** : l'application Claude couvre le besoin |
| Claude et un autre agent, chaque semaine | essayer, d'abord dans la cage |
| Garder un agent sur modèle local pour de petites tâches | oui, avec OpenCode ; prévoir 32 000 jetons de contexte ou plus |
| Projet confidentiel | seulement avec un modèle local, télémétrie coupée, « Supervisé » |
| Besoin d'un outil stable | attendre : une version change chaque jour |

Pour : une seule liste pour plusieurs marques, passage d'un agent à l'autre, délégation, reprise après coupure, accès par jetons limités.

Contre : « Accès complet » au départ, télémétrie active au départ, lecture sans question même en « Supervisé », approbation sans voir le changement avec OpenCode, demandes cachées pour les titres, rythme de changement.

Ce verdict ne repose sur aucun échange réel avec Claude dans T3 Code ([A6](A6-rapport-d-essais.md#non-testé)).

## Dépannage

| Signe | Cause | Remède |
|---|---|---|
| `ContextWindowExceededError` | demande plus grande que le contexte du modèle | OpenCode au lieu de Pi, ou contexte plus long |
| Titre égal au début de la demande | modèle des titres trop lent | sans gravité ; renommer le fil |

## Sources

- [Claude Code, contexte court](../../banc-essai/resultats/t3code/claude-contexte-2026-12-26.txt)
- [OpenCode, 20 essais](../../banc-essai/resultats/t3code/banc-2026-12-26-opencode.json), [Pi, 1 essai](../../banc-essai/resultats/t3code/banc-2026-12-26-pi.json), [Pi seul](../../banc-essai/resultats/t3code/pi-seul-2026-12-26.txt), [tailles](../../banc-essai/resultats/t3code/tailles-2026-12-26.txt)
- Tâches et contrôles : `banc-essai/t3code/captures/banc_local.py`
- FAQ de l'éditeur : <https://github.com/pingdotgg/t3code/blob/v0.1.18/docs/user/faq.md>
