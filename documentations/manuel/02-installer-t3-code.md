# 02. Installer T3 Code

> Ce chapitre apprend à installer T3 Code, à le régler avant le premier fil, à l'arrêter et à le retirer.
> **Point de départ** : Docker installé ; une copie de ce dépôt sur l'ordinateur ; un modèle local qui répond au format OpenAI.
> **Durée** : environ 15 minutes. **Avant** : chapitre 01.

## Ce qu'il faut savoir

Deux installations sont possibles.

| | Dans une cage (ce chapitre) | Directement sur la machine |
|---|---|---|
| Fichiers à portée des agents | ceux de la cage : projet d'essai, données de T3 Code, clé du modèle local | tous les fichiers du compte |
| Agents | ceux de la cage | ceux déjà installés et connectés |
| Pour qui | découvrir, essayer un modèle local | piloter Claude Code avec son abonnement (chapitre 07) |

La **cage** est un conteneur Docker. Elle contient T3 Code, OpenCode, Pi et un petit projet d'essai, `velo-boutique`. Elle garde un accès à internet. Dans tout le manuel, les commandes se lancent depuis le dossier du dépôt.

## Installer

**Étape 1. Dire où est le modèle**
*Où* : terminal, dossier du dépôt.

```bash
cp service/.env.example service/.env
```

Ouvrir `service/.env` et remplir `LLM_CENTRAL_URL` (adresse du modèle, vue depuis un conteneur) et `LLM_CENTRAL_KEY` (sa clé). Ce fichier n'est jamais envoyé dans git.

*Résultat* : le fichier `service/.env` contient deux valeurs.

**Étape 2. Lancer l'installation**
*Où* : terminal, dossier du dépôt.

```bash
service/installer.sh
```

Le programme télécharge T3 Code depuis GitHub, vérifie sa somme de contrôle, construit la cage et la démarre. La télémétrie est coupée avant le premier démarrage.

*Résultat* : le terminal affiche les versions, puis `127.0.0.1:3773`. L'image occupe environ 3 Go.

**Étape 3. Demander une adresse de connexion**
*Où* : terminal, dossier du dépôt.

```bash
service/lien.sh
```

*Résultat* : une adresse de la forme `http://127.0.0.1:3773/pair#token=…` s'affiche. Elle sert **une seule fois**, pendant 5 minutes.

**Étape 4. Ouvrir T3 Code**
*Où* : navigateur du même ordinateur.
Coller l'adresse complète. Sans elle, la page demande un code.

![page de connexion de T3 Code](../img/02-installer/01-appairage.png)
*Écran : page affichée quand l'adresse ne contient pas de code.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Pairing token » | code à usage unique, donné par `service/lien.sh` |
| 2 | « Continue » | ouvre la session |

*Résultat* : la page d'accueil « You're set » s'affiche.

## Régler avant le premier fil

**Étape 5. Activer les agents**
*Où* : page d'accueil, ligne « Add more agents ».
Cliquer sur la ligne, puis sur « Turn on » pour OpenCode et pour Pi. Ne pas cliquer sur « Find my projects ». Finir par « Start ».

![page d'accueil et liste des agents](../img/02-installer/02-accueil.png)
*Écran : page d'accueil, liste des agents dépliée.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Ready » | cet agent est installé et prêt |
| 2 | « Turn on », ligne OpenCode | active OpenCode |
| 3 | « Turn on », ligne Pi | active Pi |
| 4 | « Find my projects » | lit l'historique des agents pour trouver les dossiers de travail |
| 5 | case déjà cochée | ajoute la lecture de la connexion des agents, pour afficher les limites |
| 6 | « Start » | termine l'accueil |
| 7 | « Telemetry is off » | rappel : la télémétrie est coupée |

Sur la capture, Claude est « Ready » parce qu'un faux modèle lui répond ; « Opus 5.6 », affiché plus loin, ne désigne aucun abonnement. Dans une cage ordinaire, Claude affiche « Set up » : sans conséquence pour la suite.

*Résultat* : OpenCode et Pi passent à « Ready », puis une page vide demande un projet.

**Étape 6. Passer en français**
*Où* : roue dentée en bas à gauche, page « General », ligne « Language ».
Choisir « Français ».

![langue et télémétrie](../img/02-installer/03-langue.png)
*Écran : bas de la page « Général », une fois en français.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Langue » | langue de l'interface |
| 2 | « Télémétrie » | grisée ici : l'installation l'a coupée. Ailleurs, choisir « Désactivée » |

*Résultat* : les menus sont en français. Quelques boutons d'agents restent en anglais.

**Étape 7. Exiger une approbation**
*Où* : paramètres, page « Conversations », ligne « Autorisations ».
Remplacer « Accès complet » par « Supervisé ». **C'est le réglage le plus important du manuel.**

![mode de permission de départ](../img/02-installer/04-permission-de-depart.png)
*Écran : choix du mode de permission des nouveaux fils.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Supervisé » | l'agent demande avant chaque commande et chaque modification |
| 2 | « Accès complet » | réglage d'origine : l'agent agit sans demander |

*Résultat* : la ligne affiche « Supervisé ».

**Étape 8. Choisir le modèle de départ**
*Où* : même page, ligne « Modèle ».
Cliquer sur le modèle affiché, puis sur l'icône d'OpenCode, puis sur « chat local ».

![modèle des nouveaux fils](../img/02-installer/05-modele-de-depart.png)
*Écran : choix du modèle des nouveaux fils.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | icône d'OpenCode | montre les modèles de cet agent |
| 2 | « chat local » | modèle local, déclaré à l'étape 1 |

*Résultat* : la ligne affiche « chat local ».

**Étape 9. Choisir qui écrit les titres**
*Où* : même page, plus bas, partie « Génération de texte ».
T3 Code demande à un modèle d'écrire le titre des fils et le nom des branches. Le modèle affiché au départ peut être indisponible (« gpt-6-luna » sur la capture) ; T3 Code se rabat alors sur un autre agent, par exemple Claude Haiku, ce qui consomme l'abonnement. Cliquer sur le modèle affiché et choisir « chat local ». Couper aussi « Suggérer le prochain prompt », qui ajoute une demande après chaque réponse.

![modèle des titres et suggestions](../img/02-installer/06-textes-annexes.png)
*Écran : partie « Génération de texte ».*

| N° | Élément | Rôle |
|---|---|---|
| 1 | icône d'OpenCode | montre ses modèles |
| 2 | « chat local » | écrira les titres et les noms de branches |
| 3 | « Suggérer le prochain prompt » | coupé : aucune demande en plus |

*Résultat* : plus aucun texte annexe ne part vers un modèle en ligne.

**Étape 10. Couper la recherche de mises à jour**
*Où* : paramètres, page « Maintenance », tout en bas de la liste de gauche (la faire défiler).
Couper « Vérification des mises à jour des fournisseurs ».

![page de maintenance](../img/02-installer/09-mises-a-jour.png)
*Écran : page « Maintenance ».*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Vérification des mises à jour des fournisseurs » | coupée : T3 Code n'interroge plus les sites des agents |
| 2 | « Poursuivre les fils après un redémarrage » | un fil interrompu repart seul |

*Résultat* : avec la télémétrie coupée et ce réglage, la cage n'a contacté aucun serveur extérieur pendant une minute de mesure au repos. Le premier démarrage et la page « Utilisation » contactent encore quelques sites (détail : [annexe A5](../annexes/A5-fonctionnement-interne.md#ce-qui-sort-sur-le-réseau)). En contrepartie, les nouvelles versions des agents sont à surveiller à la main.

**Étape 11. Ajouter le projet**
*Où* : fermer les paramètres avec la croix en haut à droite, puis bouton « Ajouter un projet ».
Choisir « Dossier local ».

![choix de la source du projet](../img/02-installer/07-ajouter-un-projet.png)
*Écran : fenêtre « Ajouter un projet ».*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Dossier local » | prend un dossier déjà présent |

*Résultat* : la fenêtre demande un dossier.

**Étape 12. Donner le dossier**
*Où* : même fenêtre.
Écrire `/projets/velo-boutique/`, puis cliquer sur « Ajouter ».

![dossier du projet](../img/02-installer/08-dossier-du-projet.png)
*Écran : dossier du projet d'essai.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | champ du dossier | chemin vu depuis la cage |
| 2 | « Ajouter » | confie ce dossier à T3 Code |

*Résultat* : la page demande « Que devons-nous construire dans velo-boutique ? ».

## Arrêter, redémarrer, retirer

| Besoin | Commande |
|---|---|
| Arrêter, en gardant les fils | `service/arreter.sh` |
| Redémarrer | `service/demarrer.sh` |
| Voir si tout tourne | `service/etat.sh` |
| Sauvegarder | `service/sauvegarder.sh` |
| Supprimer la cage et ses fils (répondre « oui ») ; l'image et les téléchargements restent | `banc-essai/communs/nettoyer.sh` |

Le navigateur reste connecté après un redémarrage. Une session inutilisée pendant 30 jours expire : demander alors une nouvelle adresse avec `service/lien.sh`.

---

*Version décrite : T3 Code 0.1.18, essais du 26 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
