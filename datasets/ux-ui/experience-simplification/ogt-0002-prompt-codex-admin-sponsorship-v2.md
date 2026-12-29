# Prompt Codex — OpenG7 Funding Platform : Dossier de commandite UX/UI V2

## Mission

Mettre à jour l'expérience administrateur de la page
`/admin/fundraiser/sponsors` en prenant comme spécification la section
**« Blueprint V2 — réorganisation UX/UI cible inspirée de la maquette 4K »**
du document `admin-sponsorship-dossier-blueprint-v2.md` et en respectant tout
l'inventaire fonctionnel `DOS-*` qui suit dans ce document.

Le document source constitue un inventaire du code local au 18 octobre 2026,
pas une preuve que l'état actuel du dépôt est identique : **audite d'abord le
code réel avant de modifier quoi que ce soit**. Si un contrat a changé, indique
précisément la divergence et adapte prudemment la solution.

## Objectif UX

Transformer l'en-tête et l'Aperçu en un poste de pilotage compact et intuitif :
liste latérale des commandites, identité et statuts indépendants du dossier,
repères de progression **factuels**, une seule action prioritaire, synthèse
navigable des blocages, accès contextuel à l'Assistant, contenu métier par onglet.
Style premium light OpenG7, dragon/Canada en branding discret. Optimiser en
premier pour écran 1920×1080 à mise à l'échelle Windows 125 % (tester avec
viewport CSS réel proche de 1536×864), puis autres tailles.

## Invariants métier à ne JAMAIS dégrader

- Paiement ≠ consentement ≠ revue ≠ préparation approuvée ≠ visibilité Web
  ≠ autorisation sociale ≠ livraison prouvée.
- L'API demeure l'autorité des permissions, révisions, préconditions,
  états et opérations externes ; conserver rôle T/G/O, confirmations,
  modération, journalisation et identifiants idempotents.
- Aucun bouton de carte récapitulative ne doit directement approuver,
  rembourser, mettre en file un courriel ou publier. Il doit naviguer vers
  l'organisme propriétaire et ses confirmations existantes.
- Préserver les cinq onglets canoniques `overview`, `identity`, `publication`,
  `billing`, `audit` et les alias profonds `media`/`refund`.
- **Ne pas créer un sixième onglet Identité** : distinguer visuellement
  « Identité et soumission » et « Revue des médias » dans le même onglet.
- Ne pas réintroduire l'Assistant intégré dans Aperçu : lien contextuel
  `/admin/fundraiser/assistant?sponsorshipId=<id>` seulement.
- Conserver la fiche de préparation partagée, `PreparationDetailsMode`, les
  contrôles dynamiques `not_required`, le `MediaReviewWorkspace`, le tiroir
  partagé de livraison sociale et les transitions de revue/refus/remboursement.
- Les prestations de l'accord originel ne doivent pas être reconstruites depuis
  les seuils actuels ; l'assistance historique reste versionnée et validée humainement.
- La colonne droite de la maquette est **informative et optionnelle**, pas une
  nouvelle colonne d'utilitaires permanente ; sous 1680 CSS px, replier cette
  information dans le contenu sans rétrécir l'espace métier.

## Procédure demandée

1. **Inventaire ciblé, sans mutation** : lire le blueprint et inspecter les
   composants existants (page/template/styles/onglets/en-tête/next-step/progress,
   liste, dossier identité/médias, publication/finances/historique). Relever le
   câblage des inputs/outputs et les tests existants. Publier un plan de fichiers
   et risques avant modifications importantes.
2. **Lot A — présentation** : réduire la barre d'outils à une hiérarchie nette
   (retour/voisins, suivi, activité, `Plus`, assistant contextuel), condenser les
   statuts, restyler liste/onglets, ne pas cacher les actions permises.
3. **Lot B — diagnostic** : utiliser la projection déjà disponible pour des
   repères de progression non linéaires, et une seule carte
   `AdminSponsorshipNextStep` prioritaire dans Aperçu. Résumer au plus trois
   familles de blocages, navigation vers propriétaires ; pas de nouveau calcul
   d'admissibilité côté présentation.
4. **Lot C — identité/médias** : deux sous-sections internes ; réutiliser les
   composants/commandes existants, corriger le focus et `tab=media` sans changer
   les contrats de revue, d'analyse, de droits et de manifeste.
5. **Lot D — publication/finances** : rendre préparation/Web/social/prestations
   plus lisibles, conserver les composants partagés, distinguer données simulées,
   réelles et preuves ; le corps de Finances reste financier.
6. **Lot E — vérification** : exécuter tests unitaires, de composants et E2E
   pertinents, navigation clavier/manette, viewport 1536×864 CSS/large/étroit,
   focus/escape, rôle lecteur vs opérateur vs propriétaire, états erreur/conflit/
   résultat incertain. Ne pas déclencher d'effets externes réels en test.

## Contraintes d'architecture

- Favoriser réutilisation, modifications minimales et styles locaux cohérents
  avec Angular/Tailwind déjà en place. Refuser les composants jumeaux et les
  implémentations parallèles des transactions.
- Ne pas changer les routes/API, clés d'i18n existantes, IDs `DOS-*` ou
  modèles métier sans nécessité justifiée ; si une nouvelle clé de traduction
  est utile, l'ajouter proprement dans les langues pertinentes.
- Une mutation en cours garde verrouillage, version et idempotence ; un retour
  incertain doit être réconcilié plutôt que rejoué comme une nouvelle action.
- Statuts lisibles par texte + couleur ; contrastes WCAG AA, aria labels,
  tailles de cibles appropriées, échelle 125 %, zoom 200 %, adaptation mobile.
- Si un détail visuel de la maquette contredit le blueprint, privilégier les
  invariants, l'API et le blueprint. Ne pas inventer des données ou états.

## Livrables Codex attendus

- Liste des composants réellement modifiés et pourquoi, avec avant/après UX.
- Implémentation progressive par lots, tests associés et captures à largeur cible.
- Résultat des tests effectivement exécutés, limites restantes et actions reportées.
- Mise à jour du document technique en indiquant clairement ce qui est
  **implémenté**, **partiel**, **proposé**, **non testé**.

## Critères de succès clés

Le dossier « payé mais identité à compléter » garde ces deux faits distincts ;
la correction d'identité admin ne fabrique pas la soumission commanditaire ;
un canal non promis n'apparaît pas bloqué ; une suggestion IA n'approuve aucun
média ni accord ; la fiche approuvée ne publie rien ; les remboursements restent
réservés au propriétaire ; les liens profonds et la navigation à la manette
fonctionnent ; aucune commande d'un onglet n'a été silencieusement supprimée.

**Ne pars pas d'une réécriture complète : améliore les composants déjà présents,
une étape vérifiable à la fois.**
