
# OpenG7 Funding — Représentation linéaire de la chaîne industrielle

## 1. Mission

Repenser le mode Liste de la Vue d’ensemble afin qu’il devienne une véritable représentation linéaire de la chaîne de transformation industrielle d’OpenG7 Funding.

Actuellement, le mode Liste ressemble à un menu de navigation secondaire. Les unités sont présentées comme des lignes indépendantes, sans relation visuelle, sans hiérarchie opérationnelle et avec des compteurs insuffisamment contextualisés.

**Le mode Liste ne doit pas être un raccourci vers les pages du logiciel. Il doit être une représentation accessible de l’infrastructure industrielle elle-même.**

## 2. Périmètre

Intervenir exclusivement sur le mode Liste de P01 et les composants nécessaires à sa présentation.

Préserver :

- Le mode Carte.
- Le panneau Indicateurs du fonds.
- La navigation administrative.
- Les sources de données.
- Les règles métier.
- Les permissions.
- Les mécanismes d’autorisation humaine.
- Les capacités fonctionnelles existantes.

## 3. Nouvelle structure HTML conceptuelle

```text
Mode Liste
│
├── En-tête
│   ├── Chaîne de transformation
│   ├── Des ressources entrantes aux preuves de livraison
│   └── Sélecteur Carte / Liste
│
├── Chaîne industrielle
│   ├── 01 — Contributions
│   ├── 02 — Facturation
│   ├── 03 — Dossiers et engagements
│   ├── 04 — Salle des moteurs intelligents
│   │   ├── Preflight
│   │   ├── Calendrier IA
│   │   ├── Individuelles
│   │   └── Regroupements
│   ├── 05 — Console de décision
│   └── 06 — Publications et livraisons
│
└── Gouvernance et état contextuel
```

Cette structure représente une lecture fonctionnelle du système. Elle ne doit pas être interprétée comme un ordre d’exécution obligatoire.

Préserver les parcours parallèles, les dépendances réelles et les interventions humaines pouvant survenir à différentes étapes.

## 4. Représentation visuelle

Créer une chaîne verticale inspirée d’un convoyeur industriel.

Chaque unité comporte :

- Un numéro de position.
- Un connecteur vertical.
- Une icône représentative.
- Un titre.
- Une description courte de sa responsabilité.
- Un état opérationnel, lorsque disponible.
- Un compteur explicitement identifié.
- Un contrôle d’ouverture des détails contextuels.

Les connecteurs doivent être discrets et ne pas suggérer une progression active lorsque celle-ci n’est pas confirmée.

Éviter les grandes cartes volumineuses. La représentation doit rester compacte et facilement parcourable.

## 5. Unités de la chaîne

### 01 — Contributions

Responsabilité : réception des ressources financières.

Présenter, selon les données disponibles :

- Contributions confirmées.
- Montants encaissés.
- Net des encaissements.
- Événements Stripe.
- Anomalies éventuelles.

Accès contextuel : registre des contributions.

### 02 — Facturation

Responsabilité : production et remise des documents financiers.

Présenter :

- Factures générées.
- Factures manquantes.
- État de remise des courriels.
- Anomalies éventuelles.

Accès contextuel : registre des factures.

### 03 — Dossiers et engagements

Responsabilité : identification des commanditaires, des pièces et des obligations à honorer.

Présenter :

- Nombre de dossiers.
- Informations à compléter.
- Engagements enregistrés.
- Dossiers bloqués.
- Prestations restant à livrer.

Préserver les définitions métier respectives de dossier, commandite, commanditaire et engagement.

Accès contextuel : dossiers commanditaires.

### 04 — Salle des moteurs intelligents

Responsabilité : préparation, planification et production.

Cette unité doit posséder une identité visuelle plus riche que les autres, puisqu’elle représente le cœur productif de la raffinerie.

Afficher individuellement les quatre turbines opérationnelles :

- Preflight.
- Calendrier IA.
- Individuelles.
- Regroupements.

Chaque turbine peut présenter :

- Son icône.
- Son nom.
- Son état opérationnel.
- Le nombre de traitements actifs.
- Le nombre d’éléments en attente.
- Les interventions nécessaires.
- Un accès contextuel à son espace de travail.

Afficher uniquement les informations réellement disponibles.

La turbine Simulation doit rester accessible, mais être identifiée comme une capacité distincte de la production réelle.

Ne jamais mélanger les compteurs de simulation et de production.

### 05 — Console de décision

Responsabilité : interventions, décisions et autorisations humaines.

Présenter :

- Décisions à prendre.
- Interventions actives.
- Éléments nécessitant une autorisation.
- Blocages nécessitant une intervention humaine.

Accès contextuel : Console de décision.

Ne pas reproduire les mécanismes d’approbation directement dans le mode Liste.

### 06 — Publications et livraisons

Responsabilité : consultation des résultats et des preuves de réalisation.

Présenter distinctement :

- Publications prévues.
- Publications diffusées.
- Prestations réalisées avec preuve.
- Prestations restant à livrer.
- Retards éventuels.

Ne pas assimiler une publication diffusée à l’ensemble des prestations réalisées.

Accès contextuels : registre des publications et dossiers propriétaires des prestations.

## 6. Divulgation progressive

Chaque unité doit permettre d’ouvrir ses informations détaillées sans quitter immédiatement la Vue d’ensemble.

Comportement attendu :

- Un clic sur l’unité ouvre ses détails contextuels.
- Un second clic permet de les refermer.
- Les liens métier permettent d’accéder explicitement aux pages correspondantes.
- L’ouverture des détails ne déclenche aucune opération métier.

Privilégier un mécanisme d’accordéon permettant de limiter l’encombrement vertical.

Réutiliser les panneaux contextuels du mode Carte lorsqu’ils répondent déjà à cette responsabilité.

Ne pas créer deux implémentations concurrentes des mêmes détails métier.

## 7. Langage visuel des états

Harmoniser les états sémantiques entre les modes Carte et Liste.

| État | Couleur indicative | Signification |
|---|---|---|
| Opérationnel | #5EDDA6 | Fonctionnement confirmé |
| En cours | #68D8E3 | Traitement actif |
| En attente | #EAC47A | Condition ou intervention requise |
| Bloqué | #F28D92 | Anomalie empêchant une progression |
| Inactif | #8499A8 | Aucun traitement actif |
| Indéterminé | #8499A8 | État non confirmé |

Utiliser les états métier existants et leurs correspondances sémantiques.

Ne pas introduire de nouveaux statuts métier uniquement pour répondre à un besoin visuel.

Ne jamais déduire qu’une unité est opérationnelle simplement parce que son compteur est à zéro.

Distinguer les états de fonctionnement, de traitement, de disponibilité et de fraîcheur des données.

Ne pas transmettre une information uniquement par la couleur.

## 8. Compteurs et indicateurs

Remplacer les compteurs isolés par des valeurs accompagnées de leur signification.

Exemples :

- 12 factures.
- 3 dossiers à compléter.
- 2 décisions à prendre.
- 5 publications diffusées.

Préserver la portée et les définitions des compteurs existants.

Distinguer :

- Une valeur confirmée à zéro.
- Une donnée indisponible.
- Une donnée périmée.
- Un chargement.
- Une erreur.

Ne pas inventer de compteurs lorsque les sources existantes ne les exposent pas.

## 9. Gouvernance

Rapprocher les informations de gouvernance des unités concernées.

La règle relative à l’autorisation humaine doit être visible dans le contexte de la Console de décision et des publications.

Préserver explicitement la distinction entre :

- Préparation.
- Planification.
- Réservation.
- Autorisation humaine.
- Diffusion.
- Preuve de réalisation.

La représentation visuelle ne doit jamais laisser croire qu’une réservation de créneau constitue une autorisation de diffusion.

## 10. Modèle de présentation partagé

Les modes Carte et Liste représentent le même système.

Ils doivent consommer un modèle de présentation réactif commun, construit à partir des sources existantes.

Mutualiser notamment :

- Identifiants des unités.
- Titres et descriptions.
- Compteurs.
- États opérationnels.
- Métadonnées de fraîcheur.
- Actions contextuelles.
- Permissions.
- Destinations de navigation.

La sélection d’une unité doit rester cohérente lors du passage d’un mode à l’autre.

Ne pas dupliquer les appels API, les calculs métier ou les mécanismes d’actualisation.

La différence entre les deux modes doit relever principalement de la présentation.

## 11. Architecture technique

Respecter l’architecture signal-first du projet.

- Angular standalone.
- TypeScript strict.
- Signals pour la sélection et les états locaux.
- Computed signals pour les représentations dérivées.
- NgRx uniquement lorsque nécessaire.
- Tailwind CSS 4.
- Internationalisation complète.
- Réutilisation des composants existants.

Chaque unité doit posséder une responsabilité visuelle clairement définie.

Le conteneur du mode Liste coordonne la composition, sans devenir propriétaire des règles métier des unités.

## 12. Direction artistique

Préserver la continuité visuelle avec P01 et le panneau Indicateurs du fonds.

| Token | Couleur de référence |
|---|---|
| Arrière-plan | #081C2D |
| Surface | #102C40 |
| Bordures et connecteurs | #326579 |
| Or stratégique | #EAC47A |
| Cyan interactif | #68D8E3 |
| Texte secondaire | #A4BDCE |
| Texte principal | #FFFFFF |

Utiliser les tokens du système de thèmes existant.

### Dimensions indicatives

| Élément | Dimension cible |
|---|---|
| Hauteur d’une unité fermée | 64 à 76 px |
| Espacement entre les unités | 8 à 12 px |
| Espacement intérieur | 12 à 16 px |
| Numéro de position | 28 à 32 px |
| Icône principale | 24 à 28 px |
| Titre | 16 à 18 px |
| Description | 12 à 14 px |
| Valeur principale | 24 à 28 px |

La salle des moteurs peut occuper davantage d’espace pour présenter ses turbines.

Adapter les dimensions aux contraintes réelles de l’espace disponible.

## 13. Accessibilité

Le mode Liste constitue également une alternative accessible au mode Carte.

Préserver ou améliorer :

- Navigation au clavier.
- Ordre de lecture logique.
- Structure HTML sémantique.
- Gestion du focus.
- Libellés accessibles.
- Contrastes.
- États ouverts et fermés accessibles.
- Compatibilité avec les lecteurs d’écran.
- Adaptation aux petits écrans.

Les connecteurs graphiques doivent rester décoratifs pour les technologies d’assistance.

## 14. Critères d’acceptation

- Le mode Liste ne ressemble plus à un menu secondaire.
- Les unités forment une chaîne fonctionnelle visuellement cohérente.
- Les turbines sont individuellement identifiables.
- Les compteurs possèdent des libellés explicites.
- Les états opérationnels reposent sur des données réelles.
- Les détails sont accessibles à la demande.
- Les deux modes partagent les mêmes sources de vérité.
- Les parcours parallèles restent correctement représentés.
- Les simulations restent distinctes de la production.
- Les autorisations humaines sont préservées.
- Aucun changement des règles métier.
- Aucune duplication fonctionnelle inutile.
- Aucune régression du mode Carte.
- Les tests existants passent.

## 15. Livraison

Fournir :

- Les chemins relatifs réels des fichiers modifiés sous `src/app/...`.
- Les composants réutilisés ou restructurés.
- Les décisions de composition.
- Le modèle de présentation partagé.
- Les limitations éventuelles des sources de données.
- Les résultats des tests.
- Les écarts éventuels par rapport à la direction artistique.

**Principe directeur : une seule infrastructure industrielle, deux représentations complémentaires.**

La Carte permet de comprendre le système spatialement. La Liste permet de le comprendre fonctionnellement. Les deux doivent raconter la même histoire, avec les mêmes données et les mêmes responsabilités.
