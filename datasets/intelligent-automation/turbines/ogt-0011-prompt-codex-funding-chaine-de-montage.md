# Codex — refonte UI/UX de la Salle des moteurs Funding

## Mission

Réorganise la Salle des moteurs existante pour qu'elle représente une chaîne de montage numérique, et non un inventaire de machines indépendantes. Utilise `maquette-funding-chaine-de-montage.html` comme référence de structure, d'interaction et de hiérarchie, et `salle_des_moteurs_funding_futuriste.png` comme référence artistique. Ne transforme pas la maquette en une image cliquable : les textes, voyants, cartes, dossiers et commandes doivent être des éléments HTML accessibles. Réutilise les illustrations de turbines déjà présentes dans Funding.

Tu connais déjà les règles du dépôt et le périmètre métier : conserve-les. Cette demande concerne principalement la présentation et la composition des composants existants. Ne réécris pas les processus Preflight, Calendrier AI, publication, paiement ou simulation.

## Structure cible (pseudo-HTML sémantique, noms non imposés)

```html
<main class="engine-room">
  <header class="engine-room-header">
    <!-- Identité OpenG7, titre Salle des moteurs, état global si justifié -->
  </header>
  <section class="production-chain" aria-labelledby="production-title">
    <header><!-- Happy Paths · Golden Paths / Autonomie supervisée --></header>
    <ol class="assembly-line">
      <li class="assembly-stage"><!-- Entrée : prestation --></li>
      <li class="assembly-stage"><!-- Turbine PF : Preflight --></li>
      <li class="assembly-stage"><!-- Relais : dossier préparé + note qualité --></li>
      <li class="assembly-stage"><!-- Turbine AI : Calendrier AI --></li>
      <li class="assembly-stage"><!-- Relais : créneaux proposés --></li>
      <li class="assembly-stage"><!-- Point de contrôle : validation humaine --></li>
      <li class="assembly-stage"><!-- Relais : réservation confirmée + publication autorisée --></li>
      <li class="assembly-stage"><!-- Turbine G7 : publications des commanditaires --></li>
      <li class="assembly-stage"><!-- Sortie : résultat de diffusion --></li>
    </ol>
    <div class="conveyor" aria-hidden="true"></div>
    <section class="funding-destinations" aria-label="Destinations de Funding">
      <!-- Facebook et LinkedIn pour OpenG7 et OpenG20 selon les données existantes -->
    </section>
  </section>
  <section class="engine-room-secondary">
    <!-- Turbine Simulation dans un banc d'essai clairement distinct -->
    <!-- Repères de lecture et légende des états -->
  </section>
  <!-- Panneau d'inspection conditionnel, ouvert sur sélection seulement -->
</main>
```

La chaîne est horizontale sur écran large et verticale dans le même ordre DOM lorsque l'espace ne permet plus une lecture confortable. La ligne principale occupe toute la largeur au repos. Le panneau d'inspection ne doit pas réduire en permanence la surface disponible. Le convoyeur est décoratif et ne doit pas suggérer un mouvement de dossiers qui n'est pas attesté par les données.

## Comportement

- Les trois turbines principales ont une taille cohérente, une mission courte et un état lisible. Les illustrations ne remplacent jamais les libellés.
- Sélectionner une turbine, une destination ou le point de contrôle ouvre un panneau contextuel. Ne démarre aucune opération à la sélection. Fermer par bouton et Échap ; gérer le focus et son retour. Choisir une autre étape remplace le contenu du panneau.
- Le panneau réutilise les diagnostics, dates, missions et accès métier déjà disponibles. Préserver les repères techniques et leurs nuances dans la vue détaillée. Les accès métier utilisent les routes/actions existantes, avec les permissions existantes. Ne pas inventer de commandes ni de routes.
- Le poste de validation humaine est une représentation de conditions, pas un nouveau moteur ni un workflow d'approbation supplémentaire. Une réservation de créneau doit être confirmée et le contenu exact doit être autorisé avant diffusion. Ne pas présumer que ces décisions sont nécessairement simultanées ou réalisées dans un ordre que le code n'impose pas.
- Calendrier AI propose des créneaux ; il ne les réserve pas automatiquement. La qualité Preflight ne vaut pas autorisation. Funding publie uniquement si les conditions serveur existantes sont réunies.
- Les quatre destinations restent rattachées à Funding, sans duplication artificielle du moteur global. Préserver leurs observations et leur mode de diffusion propre.
- La simulation reste un banc d'essai séparé. Respecter les protections existantes empêchant les effets réels en simulation ; ne pas ajouter de possibilité de diffusion réelle depuis la maquette.

## Sémantique des états

Séparer la configuration/activation, la présence du processus, l'activité observée, la fraîcheur des observations, le mode simulation/réel, et les résultats des publications. Un signal ancien ne prouve ni arrêt ni incident ; une absence de mesure n'est pas un zéro ; un cycle terminé n'est pas une preuve de diffusion. Pas de statut global vert sans mesure autorisant cette conclusion. Ne pas afficher de nombre de dossiers, de progression, de taux d'autonomie ou d'animation de production s'il n'existe pas de source fiable. Les dossiers du convoyeur sont des **types d'intrants/extrants**, pas des objets réels, sauf si le dépôt fournit déjà un suivi exploitable. Toute donnée d'exemple de la maquette est à remplacer ou à omettre.

## Intégration Angular

- Commence par localiser les composants actuels sous `src/app/...` (ou leur équivalent réel dans le monorepo) et les contrats métier. Les chemins ci-dessous sont indicatifs, non des fichiers attestés : `src/app/features/engine-room/engine-room.component.ts`, `src/app/features/engine-room/engine-room.component.html`, `src/app/features/engine-room/engine-room.component.css`. Utilise les vrais chemins du dépôt ; évite les fichiers doublons.
- Respecte la version et les conventions déjà installées. Architecture standalone et signal-first : `signal()` pour la sélection locale et l'ouverture du panneau, `computed()` pour les données dérivées, inputs/outputs typés, store NgRx uniquement pour les données/événements qui le nécessitent. Ne duplique pas l'état métier. Pas de nouveau store pour une sélection purement visuelle.
- Tailwind et styles locaux selon les conventions existantes ; utiliser les tokens du thème OpenG7 (bleu nuit, acier, accents or). HTML natif, boutons accessibles, ordre de tabulation logique, contraste suffisant, `prefers-reduced-motion`, responsive. Textes via les clés i18n existantes ou nouvelles clés dans les catalogues appropriés, pas de texte métier codé en dur.
- La référence HTML embarque des vignettes recadrées uniquement pour le prototype. Réutilise les vrais assets du dépôt plutôt que les images intégrées à cette maquette. N'ajoute aucune dépendance de rendu 3D.

## Validation attendue

1. Au chargement : chaîne complète visible, aucun panneau ni moteur présélectionné, aucune action métier déclenchée.
2. Sélection / fermeture / changement d'étape fonctionnels au clavier et à la souris ; aucun déclenchement métier implicite.
3. Cas réels existants conservés : observation ancienne, données indisponibles, simulation et incident confirmé ; pas d'état inventé.
4. Les navigations et autorisations existantes restent valides. Les tests des relais, de la réservation et de l'autorisation restent inchangés dans leur logique.
5. Vérifie visuellement les écrans large, intermédiaire et mobile, sans défilement horizontal ni libellés tronqués. Exécute les tests et vérifications déjà prévus par le dépôt ; rapporte les commandes, résultats, chemins modifiés et éventuels écarts.

Livrer une refonte ciblée et fonctionnelle de l'interface existante, pas un nouveau système de production. Si un compteur, un état ou un accès n'est pas exposé par un contrat réel, conserve un libellé neutre ou omets-le et indique le manque dans ton compte rendu.
