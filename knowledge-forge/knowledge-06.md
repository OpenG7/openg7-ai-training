
# OpenG7 Funding — Indicateurs du fonds, phase 2

## 1. Mission

Poursuivre la refonte UX/UI du panneau « Indicateurs du fonds ».

La première itération concernait les quatre cartes analytiques principales. Cette deuxième itération concerne :

- Sources et dernières lectures.
- Synthèse des opérations.
- Revue des commandites.
- Publications des commandites.
- Activité récente.
- Organisation générale du panneau.

L’objectif est de transformer ce panneau en un instrument de mesure compact, cohérent avec la direction artistique de P01 et la philosophie du système de pilotage industriel intelligent.

Ne pas recommencer les travaux déjà validés.

## 2. Nouvelle organisation du panneau

Remplacer l’empilement vertical des sections dépliables par trois onglets :

- **Indicateurs**
- **Opérations**
- **Activité**

Adopter la structure HTML conceptuelle suivante :

```text
Indicateurs du fonds
│
├── En-tête
│   ├── Icône analytique
│   ├── Titre
│   ├── Sous-titre
│   └── Fermer
│
├── Navigation par onglets
│   ├── Indicateurs
│   ├── Opérations
│   └── Activité
│
├── Barre de contexte
│   ├── Période applicable
│   ├── Périmètre des données
│   └── Actualiser
│
├── Contenu de l’onglet actif
│
└── Pied de panneau
    ├── Sources de données
    ├── Fraîcheur des données
    └── Détails contextuels
```

L’en-tête, les onglets et le pied du panneau doivent rester stables lors du changement d’onglet.

Seule la zone centrale doit défiler lorsque nécessaire.

L’onglet « Indicateurs » est sélectionné par défaut.

## 3. Onglet Indicateurs

Préserver les quatre cartes analytiques issues de la première itération :

- Ressources financières.
- Prestations de commandite.
- Commandites.
- Publications prévues.

Ne pas réintroduire les anciennes grandes boîtes statistiques.

Conserver les valeurs principales, les informations secondaires, les définitions métier et les accès contextuels.

## 4. Onglet Opérations

Transformer la synthèse des opérations en deux cartes analytiques compactes, équilibrées et disposées côte à côte sur ordinateur.

### Carte — Revue des commandites

Présenter les trois indicateurs horizontalement :

| En attente | Approuvées | Refusées |
|---|---|---|
| Valeur | Valeur | Valeur |

Chaque indicateur comporte :

- Une valeur numérique dominante.
- Un libellé court.
- Une couleur sémantique appropriée.

Utiliser l’or pour les éléments en attente, le vert pour les approbations et le rouge atténué pour les refus.

Ajouter une barre de répartition proportionnelle uniquement lorsque les données permettent de calculer une distribution valide.

Lorsque toutes les valeurs sont à zéro, afficher un état vide compact.

Ajouter un accès contextuel vers la Console de décision et préserver l’accès aux dossiers commanditaires lorsque pertinent.

La revue administrative demeure distincte du paiement, de la préparation éditoriale et de la publication.

### Carte — Publications des commandites

Présenter les trois indicateurs horizontalement :

| Brouillons | Planifiées | Publiées |
|---|---|---|
| Valeur | Valeur | Valeur |

Utiliser une hiérarchie visuelle identique à celle de la revue des commandites.

Ajouter :

- Le nombre de fiches avec un statut de publication actif.
- Une représentation proportionnelle si les données le permettent.
- Un accès contextuel vers les turbines.
- Un accès consultatif au registre des publications.

Ne pas transformer cette carte en atelier de préparation ou de planification.

Les opérations de production restent sous la responsabilité des turbines.

### Composition commune

Chaque carte doit contenir :

1. Une icône.
2. Un titre.
3. Trois indicateurs numériques.
4. Une représentation synthétique facultative.
5. Un état contextuel.
6. Des liens vers les espaces métier appropriés.

Éliminer les longues lignes horizontales contenant une seule valeur à leur extrémité.

## 5. Onglet Activité

Transformer la section « Activité récente » en un journal d’activité opérationnelle.

### Première zone — Compteurs quotidiens

Présenter six indicateurs compacts :

- Paiements.
- Factures.
- Publications.
- Revues.
- Demandes d’informations.
- Remboursements administratifs.

Sur ordinateur, privilégier une seule ligne de six indicateurs lorsque la largeur disponible le permet.

Utiliser une grille responsive de trois ou deux colonnes sur les écrans plus étroits.

Chaque indicateur possède une icône, une valeur dominante et un libellé.

### Deuxième zone — Chronologie opérationnelle

Lorsque les sources existantes exposent des événements individuels, présenter une chronologie verticale compacte.

Chaque événement peut contenir :

- Heure.
- Type d’événement.
- Description courte.
- Statut.
- Référence du dossier ou de la transaction.
- Accès contextuel à l’objet propriétaire.

Exemples de catégories :

- Contribution confirmée.
- Facture générée.
- Courriel remis.
- Prestation enregistrée.
- Préparation éditoriale.
- Intervention requise.
- Publication diffusée.
- Preuve de réalisation enregistrée.

Ces catégories sont indicatives. Ne pas inventer d’événements, de transitions ou de données absentes des sources existantes.

Si les sources actuelles ne fournissent que des compteurs agrégés, préserver ces compteurs et documenter la limitation. Ne pas créer une fausse chronologie.

### État vide

Lorsqu’aucune activité n’est enregistrée, afficher un état vide compact :

« Aucune activité enregistrée aujourd’hui. »

Ne pas afficher une grande surface vide ni des éléments décoratifs disproportionnés.

Préserver la date de référence et le fuseau horaire applicable.

## 6. Sources et dernières lectures

Retirer la section « Sources et dernières lectures » du premier niveau de lecture.

La remplacer par un accès compact dans le pied du panneau.

Exemple :

```text
Sources de données · 4 sources · Dernières lectures
```

Au clic, ouvrir un panneau contextuel ou une section dépliable contenant :

- Contributions confirmées.
- Prestations de commandite.
- Synthèse des opérations.
- Activité récente.

Pour chaque source, présenter les informations réellement disponibles :

- Nom de la source.
- Date et heure de dernière lecture.
- État de fraîcheur.
- État de chargement.
- Erreur éventuelle.
- Possibilité de récupération individuelle.

Ne pas afficher une date globale unique si les sources possèdent des dates de lecture différentes.

Déplacer les définitions métier vers les indicateurs auxquels elles appartiennent.

Les métadonnées techniques doivent rester accessibles sans encombrer la consultation principale.

## 7. Actualisation des données

Supprimer la répétition visuelle des grands boutons « Actualiser ».

Introduire une action d’actualisation commune dans la barre de contexte.

Cette action doit coordonner les actualisations pertinentes pour l’onglet actif, en réutilisant les mécanismes existants.

Préserver :

- L’autonomie des sources.
- Les états de chargement individuels.
- Les erreurs partielles.
- Les mécanismes de récupération.
- La distinction entre données fraîches et données conservées.

Un échec d’actualisation ne doit pas effacer une lecture précédente encore consultable.

Ne pas multiplier les appels API lors des changements d’onglet.

## 8. Direction artistique

Reprendre les tokens et les principes artistiques définis lors de la première itération.

Palette de référence P01 :

| Rôle | Couleur |
|---|---|
| Arrière-plan profond | #081C2D |
| Surface analytique | #102C40 |
| Bordures | #326579 |
| Or stratégique | #EAC47A |
| Cyan interactif | #68D8E3 |
| Texte secondaire | #A4BDCE |
| Texte principal | #FFFFFF |
| Succès | #5EDDA6 |
| Erreur ou refus | #F28D92 |

Utiliser le système de thèmes existant et les tokens sémantiques.

Ne pas imposer cette palette aux autres thèmes de l’application.

Privilégier :

- Des valeurs numériques dominantes.
- Des cartes compactes.
- Des icônes cohérentes.
- Des séparations discrètes.
- Des espacements réguliers.
- Une densité informationnelle équilibrée.
- Une navigation par onglets clairement identifiable.

Éviter les graphiques vides, les grandes surfaces inutilisées et les bordures décoratives excessives.

## 9. Architecture technique

Respecter l’architecture signal-first du projet.

- Composants Angular standalone.
- TypeScript strict.
- Signals pour la sélection de l’onglet et les états locaux.
- Computed signals pour les représentations dérivées.
- NgRx uniquement lorsque nécessaire.
- Tailwind CSS 4.
- Internationalisation complète.
- Réutilisation des services et composants existants.

Le conteneur principal coordonne la navigation interne et la disposition.

Chaque onglet possède une responsabilité autonome.

Ne pas dupliquer les sources de données ni les règles métier entre les onglets.

Préserver la gestion du focus, la navigation au clavier et les comportements accessibles du panneau.

## 10. Critères d’acceptation

- Trois onglets remplacent l’empilement des sections.
- Les quatre cartes analytiques principales sont préservées.
- Les statistiques de revue sont présentées horizontalement.
- Les statistiques de publication sont présentées horizontalement.
- Les compteurs quotidiens sont compacts.
- La chronologie repose exclusivement sur des événements réels.
- Les sources et dernières lectures sont accessibles à la demande.
- Les contrôles d’actualisation sont rationalisés.
- Les erreurs partielles restent gérables.
- Les données indisponibles ne sont pas assimilées à des valeurs nulles.
- Les liens respectent la nouvelle architecture fonctionnelle.
- Aucun défilement vertical excessif sur ordinateur.
- Aucun changement des règles métier.
- Aucune perte de fonctionnalité.
- Les tests existants passent.

## 11. Livraison

Fournir :

- Les chemins relatifs réels des fichiers modifiés sous `src/app/...`.
- Les composants réutilisés ou restructurés.
- Les décisions de composition.
- Les limitations éventuelles des sources de données.
- Les résultats des tests.
- Les écarts éventuels par rapport à la direction artistique.

**Principe directeur : l’information doit être disponible en profondeur, mais présentée avec légèreté.**

Le panneau « Indicateurs du fonds » doit permettre de comprendre les performances de la raffinerie économique sans reproduire la complexité de ses mécanismes internes.
