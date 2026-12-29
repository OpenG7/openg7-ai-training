---
id: OGT-0001
title: OpenG7 Funding - Système de pilotage industriel intelligent
date: 2026-12-27
source_repository: openg7-funding-platform
category: software-architecture
subcategory: functional-deduplication
language: fr
status: pending-validation
human_reviewed: true
implementation_validated: false
tags:
  - architecture
  - refactoring
  - separation-of-concerns
  - industrial-orchestration
  - human-in-the-loop
  - signal-first
---


# OpenG7 Funding — Système de pilotage industriel intelligent

**Périmètre :** `/admin/fundraiser`

**Vision :** Faire évoluer OpenG7 Funding d'une application administrative traditionnelle vers un système de pilotage industriel intelligent.

**Mission :** Rationaliser l'architecture fonctionnelle et la navigation administrative en supprimant les doublons et en redistribuant les responsabilités entre la console de décision, les turbines intelligentes et les registres métier.

## 1. Identité de l'application

Sous le titre principal de l'application administrative, afficher le nouveau sous-titre :

**Système de pilotage industriel intelligent**

Ce sous-titre doit remplacer le sous-titre existant de l'application administrative, respecter son identité visuelle et être internationalisé.

## 2. Transformer Décisions

Faire évoluer la page « Décisions » vers une véritable **Console de décision**.

Cette console doit centraliser les opérations nécessitant une intervention ou une décision humaine :

- Modération des commanditaires.
- Interventions actives.
- Approbations et refus.
- Validations éditoriales.
- Confirmations et autorisations administratives applicables.

Préserver le principe du carrousel permettant de traiter un élément à la fois.

Chaque élément doit présenter son contexte, son état, les motifs nécessitant une intervention et les actions autorisées.

Prévoir une classification par type de décision, sans dupliquer les règles métier existantes.

## 3. Retirer la page À traiter

Intégrer les responsabilités de la page « À traiter » dans la Console de décision.

Une fois ses fonctionnalités transférées et vérifiées :

- Retirer son entrée du menu.
- Préserver les liens et accès historiques nécessaires.
- Rediriger les anciennes routes lorsque cela est approprié.

## 4. Retirer la page Preflight autonome

La Salle des moteurs intelligents devient le point d'entrée principal des opérations de production.

Transférer progressivement les fonctionnalités pertinentes de Preflight vers sa turbine :

- Mon comptoir.
- Recette locale.
- Propositions.
- Préparation éditoriale.
- État du service.
- Diagnostic.

Redistribuer les informations relatives aux parcours et aux preuves vers les dossiers propriétaires et les registres appropriés lorsque nécessaire.

Ne retirer la page autonome qu'après avoir vérifié l'accessibilité de toutes ses fonctionnalités utiles.

## 5. Retirer la page Prestations de services

Cette page présente désormais des chevauchements fonctionnels avec la Salle des moteurs intelligents et la Console de décision.

Redistribuer ses responsabilités :

- **Traitement et préparation :** turbines correspondantes.
- **Interventions et autorisations :** Console de décision.
- **Engagements contractuels et suivi individuel :** dossier du commanditaire.
- **Preuves de réalisation :** dossiers et registres appropriés.

Préserver les modèles métier des prestations. Le retrait de la page ne doit entraîner aucune suppression de données ni de capacités opérationnelles.

## 6. Repositionner Publications

Transformer la page « Publications » en **Registre des publications**.

Sa responsabilité devient principalement consultative :

- Historique des publications.
- Recherche et filtrage.
- Consultation des contenus.
- Destination et compte de diffusion.
- Dates de diffusion.
- Résultats et anomalies.
- Preuves de réalisation.
- Accès au dossier propriétaire.
- Raccourcis contextuels vers les turbines concernées.

Les opérations de préparation, de regroupement et de planification doivent être principalement réalisées dans les turbines correspondantes.

## 7. Nouvelle navigation

### Pilotage

- Vue d'ensemble
- Console de décision
- Salle des moteurs intelligents

### Opérations

- Contributions
- Commanditaires
- Qualité des commandites
- Registre des publications

### Finances

- Factures
- Dépenses et allocations
- Transparence

### Système

- Courriels
- Audit
- Configuration
- Accès et sessions

Préserver l'Assistant et étudier son repositionnement comme accès transversal, disponible indépendamment de la page consultée.

## 8. Responsabilités architecturales

Respecter désormais les principes suivants :

| Responsabilité | Emplacement |
|---|---|
| Comprendre l'état global | Vue d'ensemble |
| Prendre une décision humaine | Console de décision |
| Produire et traiter | Salle des moteurs intelligents |
| Gérer un commanditaire | Dossier propriétaire |
| Consulter les résultats | Registres métier |
| Retracer les opérations | Audit |
| Obtenir de l'assistance | Assistant |

Les turbines doivent devenir des unités de travail autonomes, avec leurs propres files, interfaces contextuelles, états opérationnels et mécanismes de diagnostic.

La Console de décision doit permettre d'exercer transversalement l'autorité administrative sans recréer les mécanismes métier des turbines.

## 9. Méthode de développement

Procéder par incréments.

1. Inventorier les routes, composants, services et fonctionnalités actuels.
2. Identifier les doublons et les fonctionnalités exclusives de chaque page.
3. Établir une matrice de redistribution des responsabilités.
4. Faire évoluer la Console de décision.
5. Intégrer les responsabilités d'À traiter.
6. Transférer les fonctionnalités de Preflight.
7. Redistribuer les responsabilités de Prestations de services.
8. Transformer Publications en registre consultatif.
9. Actualiser la navigation et le sous-titre de l'application.
10. Vérifier les tests, permissions, liens et redirections.

Ne pas supprimer prématurément les composants existants.

Respecter l'architecture Angular standalone, signal-first, TypeScript strict, Tailwind CSS 4 et les mécanismes d'internationalisation existants.

## 10. Capitalisation du savoir

Documenter cette nouvelle philosophie administrative dans la documentation permanente du repository et référencer les principes pertinents depuis `AGENTS.md`.

Les futurs agents doivent comprendre qu'une nouvelle responsabilité métier ne justifie pas automatiquement la création d'une nouvelle page administrative.

## 11. Critères d'acceptation

- Aucun doublon fonctionnel inutile dans la navigation.
- Une Console de décision centralisant les interventions humaines.
- Une Salle des moteurs intelligents assumant les opérations de production.
- Un registre consultatif des publications.
- Aucune perte de fonctionnalité ni de donnée.
- Préservation des permissions, validations et mécanismes d'audit.
- Conservation de la distinction entre préparation, réservation, autorisation et diffusion.
- Affichage du sous-titre « Système de pilotage industriel intelligent ».

Fournir les chemins relatifs des fichiers modifiés, les décisions architecturales et les résultats des tests.

**Principe directeur : la Vue d'ensemble permet de comprendre, la Console de décision permet de décider, la Salle des moteurs permet de produire et les registres permettent de consulter.**


