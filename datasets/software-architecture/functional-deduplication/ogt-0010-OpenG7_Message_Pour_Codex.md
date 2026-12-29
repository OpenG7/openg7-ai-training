# Message à transmettre à Codex

**Révision 1.1 — 24 octobre 2026 — Publication allégée et moteur d’horaire autonome.**

Tu travailles sur OpenG7 Funding Platform. Mets à jour l’espace **Prestations de services** sans recréer ses moteurs ni ses propriétaires métier. Le cas principal reste concret : une commandite payée prévoit une présentation Web et une publication Facebook. Je dois comprendre ce qui est promis, ce qui manque, la prochaine intervention et la preuve du résultat.

## Références à lire en priorité

Ouvre `OpenG7_Dossier_Codex_Illustre.html`. Lis **« Publication · v1.1 »**, puis **« Parcours principal »**, **« Arborescence »**, les vues **S05, S18, S19, S20** et leurs commandes dans le registre. Consulte **IMG10**, la dernière maquette, intégrée au HTML avec les neuf images antérieures. La galerie ouvre chaque PNG original sans le modifier.

Cette révision met à jour **ces deux fichiers uniquement** : le HTML autonome et ce message. Le ZIP `OpenG7_Dossier_Complet_Codex_Prestations_v1.zip`, son `INDEX.html`, ses Markdown, ses JSON et son manifeste restent en version 1.0. Si ce ZIP est déjà dans le dépôt, ne reprends pas ses instructions de planification manuelle : les sections Publication de la présente révision les remplacent. Les autres références du ZIP restent utiles pour comparer l’existant. Ne présente pas les fichiers anciens comme une archive v1.1 synchronisée.

## Décision explicite à appliquer

Samantha précise que **l’application possède déjà une fonctionnalité Angular autonome qui déduit le prochain horaire disponible**. Son existence est donnée par Samantha; son nom de composant/service, ses entrées, ses sorties, sa politique d’actualisation et son raccordement réel sont à retrouver dans le dépôt. Ne les invente pas.

**L’onglet Publication consomme le résultat de ce moteur; il ne le réimplémente pas.** Aucun second algorithme, calendrier, sélecteur d’heure, règle de disponibilité ou calcul de réservation ne doit être ajouté dans cet onglet. Préserve l’autonomie de la fonctionnalité existante et ses mécanismes réels. La déduction d’un horaire ne prouve pas à elle seule une réservation, une autorisation ou une publication.

## Parcours de Publication retenu

```text
S05 Publication — étape 3
├── Contexte : prestation, référence, destination exacte, mode réel/simulation
├── Un seul aperçu du contenu autorisé, en lecture seule
├── S18 Programmation automatique — résumé intégré, pas un nouvel écran
│   ├── État réel du calcul
│   ├── Prochain créneau fourni par le moteur, avec fuseau
│   └── Créneau proposé ≠ planification confirmée
├── Statut réel de l’opération / de la livraison
└── Pied compact
    ├── Autres actions
    │   ├── Consulter l’autorisation → S03
    │   ├── Voir l’historique → S08
    │   └── Revenir au contenu → S06, éditeur existant
    └── Autoriser et planifier → S19 → S20, seulement si décision encore requise
```

**« Autoriser et planifier »** est le libellé proposé lorsque la commande existante autorise effectivement l’envoi et confirme sa programmation. Si son effet réel est seulement d’autoriser, conserve le libellé exact **« Autoriser l’envoi »** et l’état d’attente approprié. Ne modifie pas le métier pour justifier le texte d’un bouton. Si une autorisation suffisante et une planification existent déjà, affiche le suivi : ne demande pas une seconde approbation et ne recrée pas une réservation.

S19 réutilise la confirmation propriétaire existante; n’ajoute pas une confirmation identique. S20 suit la même opération : planifiée, en cours, publiée, échouée ou incertaine selon les faits reçus. Fermer la vue ne retire pas un envoi accepté. Une issue incertaine se réconcilie, sans nouvel envoi sous un autre identifiant.

## Ce qui disparaît de cet onglet

Pas de sous-onglets Contenu / Destination / Planification / Révision finale. Pas de choix « maintenant ou plus tard », de date/heure à remplir, de bouton « Planifier plutôt » ou « Enregistrer le créneau ». Pas d’éditeur de texte, de remplacement/cadrage/suppression d’image, d’assistance rédactionnelle IA ni d’« Enregistrer comme brouillon » dans Publication. Ces outils restent dans leurs propriétaires existants.

Les identifiants `PUB-PLANIFIER`, `CAL-MODE`, `CAL-DATE`, `CAL-HEURE` et `CAL-ENREGISTRER` restent dans le registre avec le statut **retiré du parcours Publication**, pour éviter leur réintroduction. Cela **n’autorise pas à supprimer** une capacité utilisée légitimement ailleurs dans l’application. `CAL-FUSEAU` devient une information en lecture seule; `PUB-PARAMETRES` désigne le résumé non interactif du moteur. S18 n’est plus un formulaire en cascade.

## Ce que la vue doit montrer sans ajouter de réglages

En calcul : une activité sobre, sans date inventée. Créneau proposé : date, heure et fuseau fournis par la fonctionnalité, sans l’appeler « réservé ». Planification confirmée : instant et statut issus du propriétaire de la réservation/livraison. Aucun créneau, moteur indisponible, compte bloqué, donnée périmée ou erreur : motif connu, sans calendrier de secours ni nouveau calcul dans la vue.

Avant une décision, préserver les vérifications de fraîcheur, de version, de disponibilité et les protections de concurrence réellement prévues. Ne pas inventer de bail, de durée d’expiration ou de nouveaux champs d’API. Un changement de créneau n’est ni silencieusement accepté au nom de l’utilisateur ni gelé contre les règles du moteur : appliquer le contrat existant et signaler toute lacune. Double clic, rafraîchissement, retour de sous-vue ou remontage ne doivent pas créer deux réservations ou deux envois.

## Direction artistique

Conserve le style clair, les titres bleu nuit, les cartes sobres, le bouton principal bleu et la présence visuelle OpenG7 des références. **IMG10 est la référence récente de Publication, pas une spécification pixel par pixel.** Elle contient encore un double aperçu, des statistiques fictives et plusieurs boutons secondaires : retirer ces doublons, afficher un seul aperçu non publié et regrouper les accès secondaires dans « Autres actions ».

Le paysage, la princesse et le lion guident l’ambiance éventuelle de l’enveloppe existante; ils ne justifient pas de remplacer le layout global ni le contenu des dossiers. Les dates, identités et chiffres des images ne sont pas des données métier. Adapter le vrai viewport, notamment 1920 × 1080 à 125 %, sans écraser la typographie. Ne génère aucune image et ne modifie aucun PNG de référence.

## Avant toute modification

Lis les instructions du dépôt; vérifie `git status --short`; préserve les changements locaux. Retrouve la fonctionnalité d’horaire, ses consommateurs, ses capacités, ses tests, le tiroir de livraison, les confirmations, les versions, les mécanismes de reprise et les retours Guide/contrôleur. Rends le tableau **Conserver / Adapter / Retirer / Manquant**, avec fichiers, actions concernées, effets et tests. N’affirme pas « absent » sans avoir recherché les implémentations existantes.

Priorité : raccordement en lecture au moteur existant, allègement de S05, retrait du formulaire S18, regroupement des actions secondaires, puis tests de non-régression. Les autres lots restent ceux du dossier, dans la mesure des capacités réellement présentes. Aucun nouveau module, endpoint, table, calcul parallèle ou dépendance majeure pour reproduire une maquette.

## Garde-fous et recette

Paiement ≠ accord/consentement client ≠ revue/modération ≠ préparation approuvée ≠ autorisation d’envoi ≠ créneau proposé ≠ planification confirmée ≠ publication réalisée ≠ preuve qualifiée. Enregistrer une correction ne publie rien. Le moteur déduit un horaire; il ne donne pas l’accord du client. La correction revient à S06 et réévalue les décisions affectées selon les règles existantes.

Préserve droits, versions, confirmations, audit, idempotence et contexte du dossier, y compris Bon/Passage/Autre. Vérifie R24 et R55 révisés ainsi que **R57 à R68** : autonomie du moteur, lecture seule, transitions, concurrence, reprise, absence de créneau, absence de double décision, correction, simulation, accessibilité et densité. Les scénarios sont à exécuter sur l’implémentation, pas des tests déjà réussis.

Ne déclenche aucun courriel réel, publication réelle, remboursement, traitement massif ou déploiement. Utilise des données fictives et des environnements de test isolés. La livraison doit distinguer fichiers réellement modifiés, capacités raccordées, écarts résolus, limites, tests exécutés et captures du rendu réel. Ne revendique pas une qualification Xbox non effectuée.

**Résultat attendu : préparer dans Contenu, vérifier l’accord dans Autorisation, puis autoriser et suivre l’exécution dans Publication. Le moteur existant s’occupe de l’horaire.**
