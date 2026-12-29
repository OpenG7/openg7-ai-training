# Prompt Codex — Guide administratif OpenG7, refonte UX/UI V2 progressive

Tu travailles dans `openg7-funding-platform` (Angular 21, Tailwind CSS 4, API TypeScript). Je veux faire évoluer le **panneau Guide administratif non modal** et le mode actuel **Automatique** sans perdre les règles métiers ni réimplémenter les composants partagés.

## Documents de référence

1. `docs/development/platform-functional-visual-blueprint.md` — cartographie générale (à la révision du dépôt réellement checkoutée).
2. `docs/development/admin-guide-blueprint.md` — contrat fonctionnel détaillé du Guide.
3. `openg7-guide-administratif-ux-v2.md` — analyse et proposition V2 à ajouter au dépôt si nécessaire.
4. Blueprint fourni « Blueprint du panneau Guide pour inspection UI UX », révision de référence `30e812a6`, daté du 19 octobre 2026.
5. Captures décrivant le bon 4/6, la préparation 4/7 et le panneau `Actions contextuelles` (références d'inspection, pas spécification métier).

## Objectif

Améliorer la hiérarchie visuelle, la découverte, la lecture des statuts, les actions utiles et le pilotage clavier/manette du Guide, surtout sur les captures du carrousel, tout en respectant ses quatre modes et les droits serveur.

### Étape 0 : AUDIT, sans mutation

- Vérifie le commit courant et si les comportements mentionnés dans les blueprints sont bien présents ; certaines PR du plan directeur peuvent ne pas être fusionnées.
- Dresse un inventaire des composants/contrôleurs et propriétaires métier. Porte une attention particulière à :
  - `admin-guidance.component.{html,ts,css}` et le service d'état/mémorisation ;
  - `admin-payment-journey.component.html` ;
  - `admin-automatic.component.html`, `admin-automatic-portfolio.component.html` ;
  - `admin-workflow-guide.component.html` ;
  - le composant partagé du **bon de préparation**, son pilote, sa projection et son contrôleur d'actions ;
  - le contrôleur Xbox/manette, les confirmations et l'enveloppe admin.
- Compare les droits effectifs API à la présentation de boutons, les versions, les requêtes idempotentes et la gestion du résultat incertain.
- Fais un tableau **constat / preuve code / fichier / modification minimale / test**, sans inventer de dysfonctionnements non prouvés.

### Étape 1 : préserver les garanties avant de changer le style

- Les faits restent distincts : paiement Stripe, offre acceptée, consentement, revue, approbation de préparation, visibilité Web, autorisation sociale, livraison/preuve, email, remboursement.
- Entrer dans le mode Préparation (anciennement Automatique) **ne démarre pas de passage** ; parcourir le carrousel ne déclenche pas le contrôle serveur.
- `J'ai lu, continuer` peut déclencher des contrôles serveur et des préparations privées ; rendre cet effet lisible, sans le confondre avec une approbation ni une autorisation d'envoi.
- Conserver le serveur comme seul arbitre des capacités, versions et préconditions. L'approbation utilise la confirmation existante et le `canApprove` courant ; **ne pas** calculer son admissibilité depuis les compteurs visuels.
- Une requête incertaine doit être réconciliée ; aucune répétition aveugle, aucune nouvelle requête arbitraire après réduction ou retour.
- Une opération déjà envoyée peut continuer après réduction du Guide ; l'expliquer plutôt que promettre son annulation.
- Le Guide est une `section` **non modale** ; ne pas introduire d'overlay bloquant ou de piège de focus. Les confirmations restent prioritaires.

### Étape 2 : refonte en PRs petites et réversibles

**PR A — Sémantique/navigation :**
- Renommer les modes affichés en **Découvrir**, **Suivi d'un paiement**, **Préparation des dossiers**, **Explorer les parcours** en conservant si possible les identifiants techniques et les clés d'état persistées.
- Maintenir un sélecteur cohérent et accessible (libellés stables, responsive ; choix explicite en compact).
- Afficher « Paiement suivi » séparément de « Dossier ouvert », sans basculer silencieusement d'identifiant.
- Ajouter un réessai local si une lecture du contenu de mode échoue ; ne pas recharger toute la page par défaut.

**PR B — Bon de préparation dans le Guide :**
- Au premier écran : bon consulté X/Y, référence/version, montant, fait de paiement, état de préparation ; progression des contrôles indépendante de la progression du lot.
- Afficher au-dessus des détails le **problème prioritaire** fourni par la projection et son **action principale** vers l'écran propriétaire. Exemple de capture : « Documenter l'accord d'origine » ; ne pas coder ce texte en dur pour tous les dossiers.
- Regrouper les contrôles bloquants avant les vérifiés ; les `not_required`, erreurs et inconnus restent représentés selon le serveur. Ne pas figer les « 7 contrôles » de la capture.
- Replier les contrôles vérifiés, les explications et les actions secondaires ; conserver toutes les possibilités (source, relance, Campagnes, historique, contenus et restrictions).
- Éliminer les grands vides de la colonne d'actions ; éviter les doublons de boutons pour un même workflow.
- Conserver le bouton d'approbation propre au bon partagé et ses confirmations ; la navigation Précédent/Suivant ne l'actionne jamais.
- Conserver la gestion des raccourcis A/B/X/Y **selon mapping existant**, ne pas en inventer ou détourner les commandes métier ; documenter la destination et restaurer le focus.

**PR C — Responsive/ergonomie :**
- Revoir les limites du panneau et la superposition avec le contenu admin. Prévoir un affichage compact et un espace de préparation explicitement agrandi, non modal.
- Tester viewport 1536×864 CSS, 390×844, 390×667, zoom 200 %, simulateur Xbox affiché et navigation à la manette physique lorsque disponible.
- Garantir un parcours sans perte de focus entre le Guide, la page et les dialogues prioritaires.
- Tester FR/EN, thèmes Clair/Nuit/Graphite, mouvements réduits ; conserver des contrôles tactiles d'au moins 44 px lorsque pertinents.

### Tests et preuve d'exécution

Exécute les tests existants appropriés et adapte/ajoute des scénarios ciblés notamment dans :

- `tests/playwright/admin-guidance.spec.ts`
- `tests/playwright/admin-workflow-guide.spec.ts`
- `tests/playwright/admin-automatic-portfolio.spec.ts`

Ajoute au minimum les scénarios :
1. Ouvrir Préparation sans lancer de traitement.
2. Voir distinctement Bon consulté, Bons contrôlés (si donnée disponible), Contrôles satisfaits.
3. Ouvrir « Compléter l'accord » depuis le problème, retour sur le même bon.
4. Réduire/rouvrir pendant une opération réseau lente : état vérifiable, zéro double effet.
5. Conflit version/rôle/interdiction : approbation impossible et message correct.
6. Guide accessible au clavier ; déplacement du focus vers zone et retour contrôlé.
7. Avec le simulateur/manette : actions autorisées affichées et refusées côté API si nécessaire.
8. Langue et trois thèmes, zoom et viewports mobiles.

**Ne dis pas que les tests sont passés si tu ne les as pas exécutés.** Dans le compte rendu, sépare tests effectivement exécutés, tests non lancés et limitations (API mock, manette simulée, réseaux sociaux non sollicités).

### Livrables attendus de Codex

- Diff de composants limités au périmètre visuel/coordination et langues ; **ne pas faire de refonte API métier** sans motif justifié et accord.
- Résumé « avant / après » par PR, parcours et captures comparatives (données synthétiques).
- Tableau des invariants conservés et des liens vers écrans propriétaires.
- Liste des tests et résultats réels.
- Notes de retour arrière.

**Critère d'excellence :** en moins d'une lecture du premier écran, l'admin comprend le bon courant, le statut, le prochain obstacle, le bouton utile et l'effet de l'action ; il ne perd aucun outil ou droit et ne confond jamais « vu », « préparé », « approuvé » et « publié ».
