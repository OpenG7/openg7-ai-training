
# OpenG7 Funding — Refonte du panneau Indicateurs du fonds

## 1. Mission

Repenser entièrement la présentation du panneau « Indicateurs du fonds » accessible depuis la Vue d’ensemble.

Le panneau actuel reprend essentiellement les anciennes sections statistiques dans un conteneur superposé. Cette approche préserve les fonctionnalités, mais ne répond pas suffisamment aux objectifs de densité informationnelle, de lisibilité et de cohérence artistique de P01.

Transformer ce panneau en un véritable tableau de bord analytique compact.

**La carte permet d’observer. Les indicateurs permettent de mesurer. Les registres permettent d’approfondir.**

## 2. Périmètre

Intervenir uniquement sur le panneau « Indicateurs du fonds » et ses composants associés.

Ne pas modifier :

- La structure principale de P01.
- La navigation administrative.
- Les règles métier.
- Les contrats API.
- Les définitions des indicateurs.
- Les mécanismes de permissions.

Réutiliser les sources de données et les capacités fonctionnelles existantes.

## 3. Nouvelle structure HTML

Recomposer le panneau selon la structure suivante :

- En-tête du panneau.
  - Icône analytique.
  - Titre : « Indicateurs du fonds ».
  - Sous-titre : « Mesurer la transformation des ressources. »
  - Bouton de fermeture.
- Barre de contexte.
  - Période de consultation.
  - Périmètre des données.
  - Indicateur de fraîcheur.
  - Action d’actualisation globale.
- Grille analytique de quatre cartes.
  - Ressources financières.
  - Prestations de commandite.
  - Commandites.
  - Publications prévues.
- Pied de panneau.
  - Informations relatives à la provenance et à la fraîcheur des données.
  - Avertissements contextuels lorsque nécessaires.

La grille doit comporter deux colonnes équilibrées sur ordinateur et une seule colonne sur les petits écrans.

## 4. Carte — Ressources financières

Donner la priorité visuelle aux montants.

Présenter, selon les données réellement disponibles :

- Encaissements confirmés : valeur principale.
- Net des encaissements : valeur secondaire.
- État des données financières.
- Lien vers le registre des contributions.

Déplacer les explications concernant les montants et leur couverture dans une infobulle accessible ou une section de détails dépliable.

Respecter les devises et les périmètres financiers existants. Ne pas additionner des montants exprimés dans des devises différentes sans mécanisme de conversion autorisé.

Ne pas afficher artificiellement « 0 $ » lorsque les données financières sont indisponibles.

## 5. Carte — Prestations de commandite

Présenter :

- Réalisées avec preuve : valeur principale.
- Restant à livrer : valeur secondaire.
- En retard parmi les prestations ouvertes.
- Accès contextuel aux engagements et prestations.

Lorsque des prestations existent, envisager une représentation visuelle compacte de leur progression, uniquement si les données permettent de calculer un ratio fiable.

Ne pas afficher une progression artificielle lorsque le dénominateur est nul.

Utiliser les couleurs sémantiques pour distinguer les prestations réalisées, ouvertes et en retard.

## 6. Carte — Commandites

Présenter :

- Nombre de dossiers avec paiement confirmé : valeur principale.
- Évolution temporelle, si disponible.
- Accès aux dossiers commanditaires.

Préserver la définition métier actuelle : un organisme peut posséder plusieurs dossiers.

Ne pas assimiler automatiquement le nombre de commandites au nombre d’organismes ou au nombre d’engagements.

Remplacer les graphiques vides par un état vide compact et explicite.

## 7. Carte — Publications prévues

Présenter :

- Nombre de fiches actives à préparer ou à publier : valeur principale.
- Comparaison temporelle, si disponible.
- Accès contextuel aux turbines concernées.

Préserver la définition actuelle du comptage par commandite, cible et canal, ainsi que l’exclusion des lots et des créneaux.

Ne pas confondre une publication prévue, une réservation de créneau, une autorisation humaine et une publication effectivement diffusée.

## 8. Hiérarchie visuelle

Chaque carte doit respecter une structure homogène :

1. Icône et titre.
2. Valeur principale.
3. Libellé de la valeur principale.
4. Indicateurs secondaires.
5. État contextuel éventuel.
6. Lien vers le registre ou l’espace métier correspondant.

Les chiffres doivent être les éléments les plus visibles.

Les textes explicatifs ne doivent plus occuper une part importante de la surface disponible.

Éviter les hauteurs fixes excessives, les espaces vides et les grandes séparations verticales.

### Dimensions indicatives

| Élément | Dimension |
|---|---|
| Hauteur cible des cartes | 180 à 240 px |
| Espacement intérieur | 20 px |
| Espacement entre les cartes | 16 px |
| Valeurs principales | 32 à 40 px |
| Titres | 16 à 18 px |
| Textes secondaires | 12 à 14 px |
| Largeur maximale du panneau | Environ 1 100 px |

Ces dimensions constituent des objectifs de composition et non des contraintes rigides.

## 9. Direction artistique

Assurer une continuité visuelle avec la maquette P01.

Palette de référence :

| Token sémantique | Couleur |
|---|---|
| Arrière-plan profond | #081C2D |
| Surface analytique | #102C40 |
| Bordure | #326579 |
| Or stratégique | #EAC47A |
| Cyan interactif | #68D8E3 |
| Texte secondaire | #A4BDCE |
| Texte principal | #FFFFFF |

Intégrer ces couleurs au système de thèmes existant plutôt que de disperser des valeurs hexadécimales dans les composants.

Préserver les autres thèmes pris en charge par l’application.

Rechercher une esthétique industrielle, institutionnelle, élégante et sobre.

Éviter les effets lumineux excessifs, les bordures décoratives inutiles et les animations distrayantes.

## 10. Actualisation et fraîcheur des données

Réduire la répétition des boutons « Actualiser » et des messages relatifs aux dernières lectures.

Introduire une action d’actualisation globale lorsque les contrats existants le permettent.

Chaque source doit néanmoins conserver :

- Son état de chargement.
- Sa date de dernière lecture.
- Son état d’erreur.
- Son état de fraîcheur.
- Sa capacité de récupération individuelle.

Une erreur partielle ne doit pas rendre indisponible l’ensemble du panneau.

Distinguer explicitement les états suivants :

- Données disponibles.
- Valeur confirmée à zéro.
- Données indisponibles.
- Données périmées.
- Chargement.
- Erreur de récupération.

Ne jamais présenter une ancienne lecture comme une donnée fraîche.

## 11. Divulgation progressive

Les informations complémentaires doivent être accessibles à la demande.

Utiliser selon le besoin :

- Infobulles accessibles.
- Détails dépliables.
- Liens contextuels.
- Indicateurs de statut.
- Graphiques compacts lorsque les données le justifient.

Ne pas ajouter de nouveaux panneaux permanents pour présenter des informations secondaires.

Les graphiques doivent apporter une information réelle et non remplir artificiellement l’espace.

## 12. Architecture technique

Respecter l’architecture signal-first du projet.

- Composants Angular standalone.
- TypeScript strict.
- Signals pour les états locaux.
- Computed signals pour les valeurs dérivées.
- NgRx uniquement lorsque le partage global est nécessaire.
- Tailwind CSS 4.
- Internationalisation de tous les textes.
- Réutilisation des composants et tokens existants.
- Aucune duplication des appels API ou des règles métier.

Chaque carte analytique doit posséder une responsabilité claire et une autonomie suffisante.

Le conteneur du panneau coordonne la disposition et les interactions communes, sans devenir propriétaire de toute la logique métier.

## 13. Accessibilité

Préserver ou améliorer :

- La navigation au clavier.
- La gestion du focus à l’ouverture et à la fermeture.
- La fermeture avec la touche Échap.
- Les contrastes.
- Les libellés accessibles.
- La lecture des valeurs par les technologies d’assistance.
- La restitution du focus à l’élément déclencheur.
- L’adaptation aux petits écrans.

Ne pas transmettre une information uniquement par la couleur.

## 14. Critères d’acceptation

- Les quatre cartes analytiques sont visuellement équilibrées.
- Les valeurs principales sont immédiatement identifiables.
- Le panneau est significativement plus compact.
- Les espaces vides excessifs ont disparu.
- Les graphiques sans données sont remplacés par des états vides appropriés.
- Les informations secondaires restent accessibles.
- Les états de fraîcheur sont compréhensibles.
- Les erreurs partielles sont correctement gérées.
- Aucun montant ni indicateur fictif n’est introduit.
- Aucune fonctionnalité métier n’est perdue.
- La direction artistique est cohérente avec P01.
- Les thèmes existants restent fonctionnels.
- Les tests existants passent.

## 15. Livraison

Fournir :

- La liste des fichiers modifiés avec leurs chemins relatifs réels sous `src/app/...`.
- Les décisions de composition retenues.
- Les composants réutilisés.
- Les éventuelles limitations des sources de données.
- Les résultats des tests.
- Les écarts éventuels par rapport à la direction artistique.

**Principe directeur : préserver 100 % de la valeur informationnelle tout en réduisant significativement la surface nécessaire à sa consultation.**

Le panneau « Indicateurs du fonds » doit devenir un instrument de mesure de la raffinerie économique, et non une accumulation de boîtes administratives.
