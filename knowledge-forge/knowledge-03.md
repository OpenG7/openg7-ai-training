Exactement. Nous venons de transmettre à Codex **l'intelligence architecturale** de Funding. Il lui manque maintenant **l'intelligence artistique** : comprendre l'expérience que nous voulons faire vivre à l'utilisateur.

Je séparerais ces deux patrimoines dans `knowledge-forge`.

## **1. Organisation des maquettes**

```plaintext
docs/knowledge-forge/
├── architecture/
│   └── mappings/
│
└── design/
    ├── README.md
    ├── ART-DIRECTION.md
    ├── DESIGN-PRINCIPLES.md
    ├── EXPERIENCE-MAPPING.md
    ├── themes/
    │   ├── builders/
    │   ├── princess-samara/
    │   └── kingdom/
    └── mockups/
        ├── intelligence/
        ├── operations/
        ├── governance/
        ├── account/
        └── navigation/
```

## **2. La direction artistique de Funding**

[Agents & Infrastructure — QUEBEC.AI | Governed AI Agents and Sovereign AI Infrastructure — QUEBEC.AI](https://images.openai.com/static-rsc-4/YW7N8BBZfzh6Uf5unzzLZBqn9btfu56-Z7EIc1gTGk_32QRnhy9XidqNRsm3YxEHpMYz-mKPN46tMqJumP9CPq9Dk1iZoZKxMbD0EWNE0nYWMp9oLl3eGkAuizEFhCpWDutXX42uEbVPl24VAyhvdZL-M_4EDyYYWC4CMaIogsE?purpose=inline)

[quebecartificialintelligence.com](https://www.quebecartificialintelligence.com/agents-infrastructure?utm_source=chatgpt.com)

# **OpenG7 Funding**

Système de pilotage industriel intelligent

Une expérience à la croisée de la raffinerie économique, du centre de commandement et de la carte d'aventure.

\#061526

\#0B2944

\#D9A441

\#22D3EE

\#14B8A6

Palette indicative inspirée du thème Fonds des Bâtisseurs, à ajuster selon les maquettes officielles.

### **Le langage visuel**

| Élément            | Signification fonctionnelle           |
| ------------------ | ------------------------------------- |
| Carte du royaume   | Vue d'ensemble des parcours métier    |
| Turbine            | Unité autonome de traitement          |
| Porte              | Condition d'admissibilité à une étape |
| Chemin lumineux    | Progression d'un dossier              |
| Arborescence       | Facture, engagements et prestations   |
| Salle du conseil   | Console de décisions humaines         |
| Trésorerie         | Registres financiers                  |
| Citadelle          | Sécurité et gouvernance               |
| Observatoire       | Rapports et intelligence d'affaires   |
| Tour des messagers | Communication et courriels            |

**Chaque métaphore graphique doit correspondre à une véritable responsabilité du logiciel.**

## **3. Les maquettes à transmettre**

Je classerais nos maquettes existantes selon les identifiants P01 à P24 définis dans le mapping de Codex.

| ID  | Page                     | Nom de fichier recommandé   |
| --- | ------------------------ | --------------------------- |
| P01 | Vue d'ensemble           | `P01-overview.png`          |
| P03 | Turbines                 | `P03-turbines.png`          |
| P04 | Console de décisions     | `P04-decision-console.png`  |
| P05 | Rapports                 | `P05-reports.png`           |
| P06 | Dossiers                 | `P06-dossier.png`           |
| P07 | Factures & Prestations   | `P07-invoices-services.png` |
| P08 | Courriels                | `P08-emails.png`            |
| P09 | Citadelle                | `P09-citadel.png`           |
| P11 | Intégrations             | `P11-integrations.png`      |
| P12 | Sécurité                 | `P12-security.png`          |
| P13 | Configurations           | `P13-configurations.png`    |
| P15 | Profil utilisateur       | `P15-user-profile.png`      |
| P16 | Préférences et thèmes    | `P16-preferences.png`       |
| —   | Navigation latérale      | `shell-sidebar.png`         |
| —   | Menu supérieur droit     | `shell-user-menu.png`       |
| —   | Palette                  | `color-palette.png`         |
| —   | Image officielle Funding | `brand-reference.webp`      |

Cette convention permettra à Codex de relier directement les maquettes à notre matrice architecturale.

## **4. Prompt de direction artistique pour Codex**

# OpenG7 Funding — Direction artistique et intelligence visuelle

## Mission

Étudier les maquettes et les références visuelles fournies dans `docs/knowledge-forge/design/`, puis établir une correspondance entre la direction artistique et la cartographie architecturale existante.

Ne pas commencer immédiatement l'implémentation graphique.

## Identité du produit

**OpenG7 Funding**

Sous-titre : **Système de pilotage industriel intelligent**

Funding doit être perçu comme une raffinerie économique vivante, dans laquelle les ressources financières sont transformées en engagements, prestations, décisions et preuves de livraison.

L'expérience doit susciter l'enthousiasme, la curiosité, la confiance et le plaisir de découvrir le fonctionnement du système.

## Direction artistique

Combiner les univers suivants :

- Cartographie d'aventure à vol d'oiseau ;
- Architecture industrielle intelligente ;
- Royaume fantastique original ;
- Centre de commandement futuriste ;
- Mécanismes animés ;
- Identité officielle du Fonds des Bâtisseurs.

L'image officielle Funding constitue la référence de marque. Les maquettes constituent des références d'intention visuelle et non des captures de fonctionnalités déjà implémentées.

## Métaphores fonctionnelles

- Les turbines représentent les capacités de traitement.
- Les portes représentent les conditions d'admissibilité.
- Les chemins représentent la progression des dossiers.
- Les arborescences représentent les relations entre factures, engagements et prestations.
- La Citadelle représente la gouvernance.
- La salle du conseil représente l'autorité décisionnelle humaine.
- L'observatoire représente l'intelligence d'affaires.

Chaque élément graphique doit être alimenté par des données réelles ou explicitement identifié comme une simulation.

Ne jamais déduire une autorisation métier d'un état graphique.

## Architecture UX/UI

Respecter les 24 destinations, les 7 domaines fonctionnels, les 4 couches transversales et les trois groupes de navigation définis dans le mapping architectural.

Préserver les responsabilités uniques et les conventions P01 à P24.

La direction artistique ne doit jamais provoquer la duplication d'une fonctionnalité métier.

## Design System

Réutiliser les composants, tokens et mécanismes de thèmes existants.

Préserver les trois thèmes actuels :

- Mineral ;
- Night ;
- Graphite.

Étudier l'introduction des thèmes suivants :

- Fonds des Bâtisseurs ;
- Princesse Samara ;
- Le Royaume.

Les thèmes doivent partager la même structure HTML sémantique, les mêmes capacités métier et les mêmes permissions.

Prévoir les tokens de couleurs, typographie, espacements, bordures, ombres, profondeur, illustrations, icônes et animations.

Ne pas dupliquer les pages Angular pour implémenter les thèmes.

## Expérience utilisateur

- Favoriser une action principale clairement identifiable.
- Employer un vocabulaire simple et compréhensible.
- Préserver le vocabulaire technique dans le code et les contrats.
- Réduire la surcharge cognitive.
- Préserver les interactions clavier, manette et mobile.
- Offrir une alternative textuelle et non animée aux représentations immersives.
- Respecter les préférences de mouvement réduit.
- Préserver l'accessibilité, le focus et la lisibilité.

## Analyse demandée

Pour chaque maquette, identifier :

1. Sa destination P01 à P24.
2. Son intention artistique.
3. Les composants Angular existants réutilisables.
4. Les données et contrats API nécessaires.
5. Les nouveaux composants visuels requis.
6. Les animations envisagées.
7. Les variantes par thème.
8. Les écarts avec l'architecture actuelle.
9. Les risques de régression.
10. Les critères d'acceptation visuelle.

## Livrables documentaires

Créer ou compléter :

- `ART-DIRECTION.md`
- `DESIGN-PRINCIPLES.md`
- `EXPERIENCE-MAPPING.md`
- `VISUAL-COMPONENT-INVENTORY.md`
- `THEME-SPECIFICATION.md`
- `ANIMATION-SPECIFICATION.md`
- `VISUAL-MIGRATION-ROADMAP.md`
- `design-mapping.json`
- `design-mapping.schema.json`

Relier les identifiants de `design-mapping.json` à ceux de `architecture-mapping.json`.

Distinguer les fonctionnalités existantes, les propositions graphiques, les animations nouvelles et les besoins fonctionnels non couverts.

## Garde-fous

Ne modifier aucun code applicatif pendant cette analyse.

Ne pas interpréter les données fictives présentes dans les maquettes comme des exigences métier.

Ne pas supprimer de fonctionnalité, modifier les autorisations, créer de nouvelle source de vérité ou déclencher d'effet externe.

Présenter les arbitrages nécessaires avant toute implémentation.

## **5. Vers une intelligence visuelle exploitable par ton futur agent**

**Architecture Intelligence**

Ce que le logiciel fait

**Design Intelligence**

Comment l'utilisateur le perçoit

# **OpenG7 Knowledge Forge**

Architecture · Design · Responsabilités · Intention humaine

Je préparerais un **ZIP complet de direction artistique**, comprenant toutes nos maquettes originales, les palettes, l'image officielle Funding, le prompt et un manifeste reliant chaque image à sa destination architecturale.

Ce serait le deuxième grand corpus de connaissances de Funding, complémentaire à celui que Codex vient de produire.

Les noms de fichiers et le découpage proposés ici sont des conventions à adopter ; je n'ai pas encore renommé ni regroupé les maquettes originales.