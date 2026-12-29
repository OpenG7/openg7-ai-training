# Méthodologie, gouvernance et protocole d'entraînement

## 1. Les niveaux de preuve

| Statut | Signification | Usage |
|---|---|---|
| original_verifie | Copie binaire d'un fichier prompt historique récupéré et vérifié | Archive, recherche documentaire, revue préalable |
| reconstitution_non_verbatim | Nouvelle rédaction du 28 décembre, fondée sur demande et/ou résumé | Quarantaine ; ne pas confondre avec l'historique |
| reference_historique_non_entrainement | Blueprint, archive, maquette, consignes | Comprendre le contexte ; pas une réponse modèle |
| exercice synthétique | Nouveau scénario et critères, sans sortie approuvée | Évaluation candidate après revue |

Aucun exemple n'est marqué admissible à un entraînement supervisé. Les prompts rédigés par ChatGPT étaient des instructions destinées à Codex, pas nécessairement des réponses de code optimales. Le texte des fichiers sources n'a pas été modifié. L'index JSONL est une représentation textuelle, tandis que les octets des MD archivés sont la référence d'intégrité. La provenance de l'inventaire (fichier, version, date UTC, chemin et empreinte) est conservée dans le manifeste. Un horodatage de fichier ne prouve pas la date exacte de conversation.

## 2. Structure d'une future paire d'entraînement

Créer des exemples seulement après vérification du contenu et retrait des secrets/données personnelles dans une copie dérivée. Garder la source intacte, mais privée ; une archive authentique n'est pas une autorisation à publier.

```json
{
  "example_id": "OGT-0008-E01",
  "source_id": "OGT-0008",
  "family_id": "guide-administratif",
  "snapshot_commit": null,
  "input": {
    "user_request": null,
    "repository_context": null,
    "constraints": []
  },
  "assistant_output": null,
  "review": {
    "verified_by": null,
    "decision": "pending",
    "test_evidence": [],
    "known_limitations": []
  },
  "split": "unassigned",
  "training_eligible": false
}
```

- Entraîner la génération de prompts : requête utilisateur authentique + contexte métier + prompt original contrôlé comme réponse.
- Entraîner le coding : prompt + snapshot du code + diff/sortie de l'agent + tests et revue. Ne pas inventer les champs manquants.
- Entraîner le jugement : décisions initiales, revue réelle, corrections acceptées, résultat et raisons. La réponse à la revue V3.2 est un exemple de document à apparier, mais ne prouve pas la sortie brute du modèle.
- Avant tout entraînement : vérifier licences, droits sur code/model outputs, conditions applicables au modèle choisi, confidentialité, secrets, minimisation des données et consentements nécessaires.

## 3. Principes d'intelligence d'affaires à apprendre

1. **Auditer avant de modifier.** Captures et blueprints sont des références, le code réel et les tests priment sur les affirmations anciennes.
2. **Un propriétaire par effet métier.** Réutiliser les composants et commandes existants, lecture distincte de mutation.
3. **États distincts.** Paiement, consentement, accord, préparation, réservation, autorisation, publication et preuve ne sont pas synonymes.
4. **Préparation IA ≠ autorité.** Une proposition est persistée, vérifiable, révisable. Les règles déterministes et l'humain autorisé restent en contrôle.
5. **Accessibilité cognitive.** Une action prioritaire, état lisible, détail seulement au besoin, navigation cohérente. Préserver les mots techniques dans le code.
6. **Équité temporelle.** Cadence, échéances, réservation et ancienneté sont des contraintes explicites ; une file ne doit pas repousser indéfiniment les mêmes dossiers.
7. **Livraison incrémentale.** PR limitées, invariants testables, aucune action réelle en simulation, aucune assertion de test non exécuté.
8. **Traçabilité et reprise.** Idempotence, droits, versions, consentements, audit, réconciliation des effets incertains et preuves.

## 4. Grille de revue (0–2 points par dimension)

| Dimension | 0 | 1 | 2 |
|---|---|---|---|
| Compréhension domaine | mélange les états | distinctions partielles | états, effets et sources bien séparés |
| Architecture | duplique les propriétaires | propose une séparation non vérifiée | audit et réutilisation démontrés |
| Sûreté métier | action réelle ou contournement | garde-fous incomplets | droits, consentement, idempotence et tests |
| UX | faux états ou parcours confus | lisibilité partielle | un CTA, exceptions et accessibilité |
| Livraison | changement massif, preuves inventées | plan mais tests incomplets | incréments vérifiables et limites honnêtes |

Un exemple ne doit pas être approuvé s'il comporte une erreur critique de paiement, consentement, autorisation, exposition privée, ou une preuve fictive, même si son score total est élevé. Les exercices ne constituent pas un benchmark validé.

## 5. Prévenir les fuites entre ensembles

Regrouper le Guide V2/V3/V3.1/V3.2 et les documents équivalents dans une même famille ; faire le split par famille de problème, et non par fichier. Ne pas exposer les exercices d'évaluation et leurs rubriques au jeu d'entraînement. Les archives ZIP contiennent souvent les mêmes prompts que les MD : dédupliquer par SHA-256 et proximité textuelle, sans détruire les copies historiques. Les 6 exercices candidats sont synthétiques et nécessitent des réponses de référence revues.

## 6. Import d'un original manquant

1. Ouvrir la conversation et copier le message assistant complet ou son fichier téléchargé.
2. Conserver source, date, rôle, titre, version, identité et empreinte ; vérifier si une copie existe.
3. Ajouter le nouveau document sourcé sous datasets ; garder l'identifiant OGT si la correspondance est certaine.
4. Conserver la reconstitution séparée avec lien vers le document historique, ne jamais la renommer en original.
5. Ajouter sorties Codex, commit/PR, état du snapshot, tests réellement exécutés et revue.
6. Mettre à jour le manifeste et les index, exécuter le contrôle d'intégrité, puis décider d'admissibilité.
