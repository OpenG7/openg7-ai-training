intelligence d'affaires d'entrainement avancé a faire classer

Inspiration humaine : je peux demander a codex pour demander de générer un document d'intelligence de mapping entre l'existant et l'audit d'architecture

prompt : 

# OpenG7 Funding — Architectural Intelligence Mapping

## Mission

Produire un document d'intelligence architecturale établissant une correspondance exhaustive, vérifiable et traçable entre le code existant d'OpenG7 Funding Platform et l'architecture cible décrite dans les documents suivants :

- `OpenG7-Funding-Audit-Architecture-2026-12-29.md`
- `Prompt-Codex-OpenG7-Funding-Migration.md`

Cette mission est exclusivement analytique et documentaire. Ne modifier aucun code applicatif.

## 1. Inventaire de l'existant

Analyser l'ensemble du dépôt et recenser :

- Routes Angular et guards ;
- Pages, composants, directives et pipes ;
- Services, clients HTTP et façades ;
- Signals, stores NgRx et providers ;
- Modèles métier et contrats API ;
- Endpoints, repositories et workers ;
- Turbines intelligentes et intégrations IA ;
- Permissions et responsabilités ;
- Composants du Design System ;
- Traductions, thèmes et tokens graphiques ;
- Tests unitaires, intégration et E2E.

Identifier les fonctionnalités effectivement implémentées, partielles, simulées ou absentes.

## 2. Correspondance avec l'architecture cible

Construire une matrice reliant chaque élément existant à sa destination dans les 24 pages, les 7 modules fonctionnels et les 4 couches transversales proposés.

Pour chaque correspondance, documenter :

- Identifiant stable ;
- Fichier source et symbole ;
- Responsabilité actuelle ;
- Dépendances entrantes et sortantes ;
- Route actuelle ;
- Destination cible ;
- Fonctions à préserver ;
- Règles métier associées ;
- Permissions ;
- Tests existants ;
- Tests manquants ;
- Niveau de risque ;
- Degré de confiance du mapping ;
- Justification de la transformation ;
- Lot de migration recommandé.

Classifier chaque élément selon les actions suivantes :

- `KEEP` — conserver ;
- `MOVE` — déplacer ;
- `MERGE` — fusionner ;
- `REFACTOR` — refactoriser ;
- `EXTRACT` — extraire ;
- `CREATE` — créer ;
- `DEPRECATE` — déprécier ;
- `REMOVE` — retirer après démonstration de l'absence de régression ;
- `REVIEW` — arbitrage nécessaire.

Une fonctionnalité peut participer à plusieurs surfaces de consultation, mais elle doit conserver un propriétaire métier unique.

## 3. Cartographie des parcours métier

Cartographier les parcours de bout en bout :

- Contribution ;
- Commandite ;
- Paiement Stripe ;
- Facturation ;
- Qualification des engagements ;
- Collecte des informations ;
- Préparation Preflight ;
- Calendrier IA ;
- Décision humaine ;
- Autorisation de publication ;
- Exécution ;
- Preuve de livraison ;
- Remboursement et note de crédit ;
- Transparence financière ;
- Audit et réconciliation.

Pour chaque parcours, identifier les composants, services, endpoints, modèles, événements, transitions d'état et tests associés.

## 4. Analyse des écarts

Détecter :

- Les doublons fonctionnels ;
- Les règles métier dupliquées ;
- Les dépendances circulaires ;
- Les composants excessivement couplés ;
- Les responsabilités mal positionnées ;
- Les fonctionnalités orphelines ;
- Les routes historiques encore utilisées ;
- Les risques de régression ;
- Les contradictions entre l'audit et le code réel.

Le code réel fait foi. Lorsqu'une recommandation de l'audit contredit une capacité existante, documenter cette contradiction et proposer un arbitrage.

## 5. Graphe de connaissances architecturales

Produire un mapping exploitable par un humain et par un agent d'intelligence artificielle.

Identifier notamment les relations suivantes :

- `OWNS`
- `DEPENDS_ON`
- `CALLS`
- `EXPOSES`
- `CONSUMES`
- `PROTECTS`
- `TESTS`
- `IMPLEMENTS`
- `DUPLICATES`
- `MIGRATES_TO`
- `PRESERVES`
- `REPLACES`

Chaque relation doit être accompagnée de preuves issues du dépôt lorsque celles-ci sont disponibles.

## 6. Livrables

Créer le répertoire documentaire suivant, en respectant les conventions existantes du dépôt :

`docs/architecture/intelligence-mapping/`

Produire :

- `README.md` — synthèse et guide de navigation.
- `CURRENT-ARCHITECTURE.md` — cartographie de l'existant.
- `TARGET-ARCHITECTURE.md` — architecture cible ajustée.
- `MIGRATION-MATRIX.md` — matrice exhaustive de migration.
- `BUSINESS-JOURNEYS.md` — parcours métier.
- `DESIGN-SYSTEM-MAPPING.md` — composants, tokens et thèmes.
- `SECURITY-MAPPING.md` — permissions et autorisations.
- `DEPENDENCY-GRAPH.md` — graphes Mermaid des dépendances.
- `GAP-ANALYSIS.md` — écarts et arbitrages.
- `MIGRATION-ROADMAP.md` — ordre de transformation.
- `architecture-mapping.json` — représentation structurée exploitable par les agents IA.
- `architecture-mapping.schema.json` — schéma de validation du mapping.

## 7. Critères de qualité

Chaque constat doit être référencé par un chemin de fichier, un symbole et, lorsque possible, une plage de lignes et le SHA Git examiné.

Distinguer explicitement :

- Faits observés ;
- Déductions ;
- Recommandations ;
- Hypothèses ;
- Informations non vérifiées.

Ne pas inventer de relations ni de fonctionnalités.

Mesurer la couverture réelle de l'inventaire et signaler les éléments non cartographiés. Ne déclarer aucun test réussi s'il n'a pas été exécuté.

La documentation devra pouvoir servir de référentiel pour les futurs travaux de refactorisation et d'entraînement des agents OpenG7.

## 8. Garde-fous

Ne modifier aucun code applicatif, contrat API, schéma de base de données, test existant ou configuration opérationnelle.

Ne lancer aucun traitement externe, déploiement ou opération de production.

Ne créer aucun commit ni push sans autorisation.

À la fin, présenter un bilan de la couverture documentaire, les principales conclusions et les arbitrages nécessitant une validation humaine.

L'objectif n'est pas encore de transformer Funding, mais de lui permettre de comprendre sa propre architecture avant sa transformation.