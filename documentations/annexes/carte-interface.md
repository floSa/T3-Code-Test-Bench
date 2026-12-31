# Carte de l'interface

Liste de contrôle de la couverture du manuel : chaque page, menu, onglet, fenêtre et réglage visible de l'interface de T3 Code 0.1.18, avec le chapitre de la partie 1 qui l'explique. Relevé le 26 décembre 2026 par Playwright, une fois connecté (scripts de `banc-essai/t3code/captures/`, texte et inventaire de chaque page dans `banc-essai/resultats/t3code/captures/carte/`). Une capture de repérage par page est gardée dans `../img/carte/`.

## Pages

| Page ou menu | Chemin d'accès | Éléments (boutons, onglets, réglages) | Manuel qui le couvre |
|---|---|---|---|
| Page de connexion | adresse sans code | « Pairing token », « Continue » | 02 |
| Page d'accueil | premier lancement ; Paramètres › À propos › « Page d'accueil » | agents trouvés, « Turn on », « Find my projects », « Start » | 02 |
| Nouveau fil | « Nouveau fil » | saisie, modèle, permission, espace de travail, envoi | 03, 04, 05. Non couvert : pièces jointes, dictée, hors du besoin |
| Fil ouvert | liste de gauche | messages, cartes d'approbation, relance, arrêt | 03, 05, 06 |
| Panneau de droite, détails | fil ouvert | espace de travail, branche, « Modifications », « Lignée » | 03, 05, 06 |
| Panneau « Diff » | ligne « Modifications » | source, fichiers, commentaire sur une ligne | 03, 05 |
| Panneau de droite, autres onglets | bouton « + » du panneau | terminal, fichiers, navigateur | Non couvert : le terminal agit avec tous les droits ; le navigateur demande un téléchargement de 120 Mo, non fait |
| Liste des fils | à gauche | recherche, « Clore », pastille « Approbation » | 03, 05 |
| « Ajouter un projet » | liste des projets | « Dossier local », clonage | 02. Non couvert : clonage, demande un compte pour un dépôt privé |
| Utilisation | icône en barres, Ctrl et U | « Coût », « Tokens », « Limites » | 06 |
| Autorisation d'un agent | page ouverte par l'agent | code, niveau d'accès | 08 |
| Général | Paramètres | langue, notifications, télémétrie | 02. Non couvert : notifications et barre latérale, goûts personnels |
| Apparence | Paramètres | couleurs, largeur, détails du fil | Non couvert : goûts personnels |
| Discussion | Paramètres | envoi, relances, sous-agents | Non couvert : réglages de départ convenables |
| Diffs et pull requests | Paramètres | disposition, couleurs, fusion | 03 pour la lecture. Non couvert : demandes de fusion, compte nécessaire |
| Raccourcis clavier | Paramètres | liste modifiable | 06 (Ctrl et U). Non couvert : le reste, lisible sur la page |
| Voix | Paramètres | dictée, lecture | Non couvert : demande un modèle à télécharger |
| SnapShots | Paramètres | capture d'une fenêtre | Non couvert : application de bureau seulement |
| Fournisseurs | Paramètres | agents, compte, commande, variables | 07, 09 |
| Outils | Paramètres | serveurs MCP donnés aux agents | Non couvert : hors du besoin |
| Conversations | Paramètres | modèle, permission, espace, génération de texte, suggestions | 02 |
| Navigateur | Paramètres | accès des agents au navigateur | Non couvert : navigateur non téléchargé |
| Appareils | Paramètres | simulateurs de téléphone | Non couvert : demande un simulateur |
| Tâches planifiées | Paramètres | « Nouvelle tâche » | Non couvert : agent lancé sans personne pour approuver |
| Projets | Paramètres | nom, icône, actions | 02 (ajout). Non couvert : actions |
| Versions et tickets | Paramètres | GitHub et autres hébergeurs | Non couvert : compte nécessaire |
| Worktrees | Paramètres | emplacement, noms de branches, nettoyage | 05 |
| Environnements | Paramètres | plusieurs ordinateurs | 08 (T3 Connect, décrit sans essai) |
| Partage et accès | Paramètres | accès donnés, lien, réseau, MCP | 08 |
| Maintenance | Paramètres | mises à jour, reprise, veille | 02, 06 |
| Labs | Paramètres | fonctions expérimentales | Non couvert : l'éditeur annonce qu'elles peuvent disparaître |
| À propos | Paramètres | version, licences, page d'accueil | 01. Non couvert : textes légaux |
| Archives | Paramètres | fils archivés | Non couvert : liste simple |
