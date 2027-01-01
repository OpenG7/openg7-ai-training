# P01 — Recomposition de la Vue d’ensemble

## Changement de direction

Je souhaite que tu reconstruises la logique de présentation de la page Vue d’ensemble autour de la maquette `P01-overview.png`.

La maquette P01 ne représente pas une illustration à intégrer dans la page existante. **Elle représente la page elle-même.**

Il ne s'agit donc pas d'adapter P01 à l'architecture visuelle actuelle, mais d'adapter l'architecture visuelle actuelle à P01.

## Principes structurants

- La carte du Fonds occupe 100 % de l'espace de travail disponible, hors navigation, en-tête global et pied de page.
- La carte devient le conteneur principal de l'expérience utilisateur.
- Les indicateurs stratégiques sont superposés à la carte.
- Le panneau « À surveiller » est intégré à cet environnement.
- Les unités de production constituent des nœuds interactifs.
- Les informations secondaires apparaissent à la demande.
- Le mode Liste constitue une représentation alternative des mêmes données.

## Recomposer plutôt que superposer

Ne cherche pas à préserver la disposition HTML actuelle.

Recompose la page autour de P01 en réutilisant les capacités fonctionnelles existantes :

- Sources de données.
- Composants métier.
- Indicateurs.
- États réactifs.
- Permissions.
- Mécanismes d'actualisation.
- Diagnostics.
- Liens contextuels.

Élimine les grandes sections verticales permanentes en redistribuant leur contenu dans les indicateurs, les nœuds interactifs et les panneaux contextuels.

## Expérience attendue

Sur ordinateur, l'administrateur doit pouvoir observer l'ensemble de la chaîne de transformation économique sans devoir faire défiler la page principale.

Le défilement reste possible à l'intérieur des panneaux de consultation lorsque leur contenu le nécessite.

La carte doit être constituée de véritables composants interactifs alimentés par les données du système, et non d'une image statique reproduisant des informations fictives.

Les états opérationnels doivent refléter les données réelles. Une absence de données, une donnée périmée et une valeur à zéro doivent rester distinguables.

## Architecture

Respecter l'approche signal-first.

Chaque unité visuelle doit posséder une responsabilité claire et gérer son état local de manière autonome. Utiliser le store global uniquement lorsque nécessaire.

Préserver les règles métier, les contrats API, les permissions et les mécanismes d'autorisation humaine.

## Direction artistique

Utiliser P01 comme référence pour :

- Les proportions.
- La hiérarchie visuelle.
- L'occupation de l'espace.
- La disposition des indicateurs.
- L'intégration des panneaux.
- La représentation de la chaîne industrielle.
- La cohérence chromatique.

Éviter de reproduire le paysage dans plusieurs sections distinctes.

## Critères d'acceptation

- P01 est reconnaissable dans la structure finale.
- Aucun empilement vertical de grandes cartes administratives en mode Carte sur ordinateur.
- Aucune perte de capacité fonctionnelle.
- Les informations détaillées restent accessibles.
- Les données sont réelles et réactives.
- Le mode Liste reste accessible.
- La navigation au clavier est fonctionnelle.
- La page s'adapte aux différentes dimensions d'écran.
- Les tests existants restent fonctionnels.

**P01 est la cible structurelle. L'implémentation actuelle est le patrimoine fonctionnel à préserver.**

Documente les arbitrages nécessaires et signale les écarts éventuels par rapport à la maquette.