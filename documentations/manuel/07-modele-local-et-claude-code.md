# 07. Modèle local et Claude Code

> Ce chapitre apprend à brancher un modèle local, à savoir ce qu'il faut en attendre, et à piloter le Claude Code déjà installé.
> **Point de départ** : T3 Code ouvert sur `velo-boutique`.
> **Durée** : environ 10 minutes. **Avant** : chapitres 02 à 04.

## Ce qu'il faut savoir

L'éditeur écrit que T3 Code ne prend pas en charge les modèles locaux. C'est exact pour T3 Code lui-même : il ne parle à aucun modèle pour faire le travail. **Mais l'agent, lui, peut avoir un modèle local.** OpenCode et Pi acceptent n'importe quel serveur au format OpenAI. T3 Code voit alors un agent ordinaire.

Le modèle se règle donc **dans la configuration de l'agent**, pas dans T3 Code.

## Vérifier l'agent et son modèle

**Étape 1. Ouvrir la page des agents**
*Où* : paramètres, page « Fournisseurs ».
Cliquer sur « OpenCode ».

![page des agents, OpenCode](../img/07-modele-local/01-agent-pret.png)
*Écran : OpenCode, prêt avec un modèle local.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « OpenCode » | point vert et « Connecté » : l'agent répond |
| 2 | interrupteur | active ou retire cet agent |
| 3 | « Commande » | programme lancé ; à remplir si T3 Code ne le trouve pas |
| 4 | « Ajouter une variable » | adresse ou clé donnée à cet agent seulement |

*Résultat* : « Connecté » veut dire que le programme est trouvé. Cela ne prouve pas que le modèle répond : seul un premier message le montre.

La cage écrit la configuration elle-même. Pour un OpenCode déjà installé, copier la partie `providers` de `service/opencode.json` dans `~/.config/opencode/opencode.json`, puis remplacer l'adresse, la clé et le nom du modèle. Pour Pi, le modèle est `service/pi-models.json`, à placer dans `~/.pi/agent/models.json`.

## Ce qu'un petit modèle local sait faire

**Étape 2. Relire ce que le modèle a vraiment changé**
*Où* : fil terminé, ligne « Modifications », puis la flèche devant le fichier.
La demande était : `Corrige l'erreur de panier.py, puis lance les tests.`

![réponse d'un vrai modèle local](../img/07-modele-local/03-reponse-du-modele-local.png)
*Écran : réponse d'un vrai modèle local, durée masquée.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | correction de « total » | demandée, et juste |
| 2 | « remise » | **personne ne l'a demandée** ; la phrase parle d'« explications » |
| 3 | lignes rouge et verte | en réalité, le calcul de « remise » a été réécrit |

*Résultat* : l'erreur est corrigée et les tests passent, mais un changement en trop est à refuser. Sans relecture, il passait inaperçu : la carte d'approbation d'OpenCode n'avait montré que « panier.py ».

Vingt demandes ont été faites par OpenCode dans T3 Code, avec un modèle de 4 milliards de paramètres (Qwen3.5-4B) et 16 384 jetons de contexte :

| Demande, faite quatre fois | Réussie |
|---|---|
| corriger une erreur et lancer les tests | 4 sur 4 |
| ajouter une fonction et son test | 4 sur 4 |
| refuser une valeur interdite | 4 sur 4 |
| expliquer une erreur sans rien modifier | 4 sur 4 |
| écrire une courte notice d'utilisation | **0 sur 4** |

La notice inventait des fonctions ; l'une d'elles était écrite dans un autre langage que le projet. Le modèle n'avait pas ouvert les fichiers.

**À retenir**

- Le détour par OpenCode **fonctionne**. Il convient à de petites corrections que des tests vérifient, pas à un travail sans contrôle.
- **Pi ne fonctionne pas** dans T3 Code avec 16 384 jetons : la première demande en compte 21 715, à cause des outils que T3 Code lui ajoute. Pi seul, hors de T3 Code, répond avec le même modèle.
- **Claude Code** est lui aussi trop gros pour ce contexte.
- Un modèle local occupé rend souvent les titres trop tard (limite de 45 secondes) : le fil garde alors le début de la demande comme titre.
- Les durées ne sont pas données : la carte graphique servait à d'autres calculs pendant l'essai.

## Piloter le Claude Code de la machine

> **Non essayé avec un vrai modèle Claude.** La connexion enregistrée sur la machine d'essai avait expiré. Ce qui suit a été vérifié jusqu'à l'ouverture de T3 Code ; les échanges eux-mêmes ne l'ont pas été.

La cage ne reçoit jamais les identifiants de Claude. Pour employer un abonnement, T3 Code s'installe donc directement sur la machine, sans cage.

**Étape 3. Vérifier la connexion de Claude Code**
*Où* : terminal ordinaire, hors de l'application Claude.

```bash
claude auth status
```

*Résultat* : `"loggedIn": true`. Sinon, lancer `claude auth login`. Être connecté dans l'application Claude ne suffit pas : le programme du terminal a sa propre connexion.

**Étape 4. Lancer T3 Code à côté de Claude Code**
*Où* : même terminal, dossier du dépôt.

```bash
service/avec-claude.sh demarrer
service/avec-claude.sh lien
```

*Résultat* : une adresse en `http://127.0.0.1:3774` s'affiche. Télémétrie coupée et mode « Supervisé » sont déjà réglés. Dans la page d'accueil, cliquer seulement sur « Start ». Refaire ensuite les étapes 6 (langue), 10 (mises à jour), 11 et 12 (projet) du chapitre 02. À l'étape 12, donner le chemin complet du dossier du dépôt, suivi de `/donnees/t3code-claude/projets/velo-boutique/`. Dans « Génération de texte », choisir le plus petit modèle de Claude et couper « Suggérer le prochain prompt ».

**Étape 5. Lire l'état de Claude**
*Où* : paramètres, page « Fournisseurs », « Claude ».

![page des agents, Claude](../img/07-modele-local/02-claude-non-connecte.png)
*Écran : Claude Code trouvé, mais pas connecté.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Non connecté » | le programme est là, le compte manque |
| 2 | « Se connecter » | ouvre la connexion de Claude ; elle remplace celle du terminal |
| 3 | « Dossier de configuration » | où sont les réglages et la connexion ; en choisir un autre permet un second compte |

*Résultat* : une fois connecté, Claude apparaît dans le choix du modèle.

Trois choses à savoir avant le premier fil :

- **Les mêmes règles s'appliquent.** D'après la documentation, Claude Code garde ses consignes, ses skills et ses réglages habituels.
- **L'abonnement est consommé** comme dans le terminal. Les titres des fils en consomment aussi (chapitre 02, étape 9).
- **Tous les fichiers du compte sont à portée**, puisqu'il n'y a pas de cage.

Pour arrêter ou retirer cette installation : `service/avec-claude.sh arreter`, `service/avec-claude.sh desinstaller`.

---

*Version décrite : T3 Code 0.1.18, essais du 26 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
