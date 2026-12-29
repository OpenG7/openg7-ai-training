# OpenG7 AI Training — Archives des prompts Codex

**Corpus v0.1.0 | 28 décembre 2026 | Funding Platform**

Objectif : conserver le raisonnement de conception OpenG7 dans des documents exploitables par un futur agent de coding, sans fabriquer de faux historique.

## Démarrer

1. Lire [INVENTAIRE.md](INVENTAIRE.md) : chronologie, provenance, statut de chaque entrée et lacunes.
2. Lire [METHODOLOGIE.md](METHODOLOGIE.md) avant tout entraînement.
3. Explorer les prompts originaux dans `datasets/` (le texte source a été copié octet pour octet).
4. Examiner les nouvelles propositions dans `quarantaine/reconstitutions/`, jamais en tant que verbatim.
5. Consulter les archives et blueprints correspondants dans `archive/sources/`.
6. Exécuter `python3 tools/verify.py` à la racine pour vérifier empreintes, chemins, tailles, JSONL et présence des sources.

## Contenu

| Dossier | Rôle |
|---|---|
| `datasets/software-architecture/` | Déduplication fonctionnelle, domaine |
| `datasets/ux-ui/` | Simplification, accessibilité cognitive |
| `datasets/intelligent-automation/` | Turbines, convoyeurs |
| `datasets/quality-assurance/` | Livraison progressive |
| `quarantaine/reconstitutions/` | 17 reconstitutions documentées, non authentiques, à valider |
| `archive/sources/` | 12 pièces historiques et leurs métadonnées |
| `indexes/originaux.jsonl` | Index machine de 11 textes historiques complets (non approuvés pour le fine-tuning) |
| `indexes/reconstitutions.jsonl` | Index des entrées manquantes et reconstituées |
| `evaluation/exercices-candidats.jsonl` | 6 exercices synthétiques, rubriques d’évaluation ; pas de réponse certifiée |
| `manifest.json` | Inventaire stable : source, statut, dates, empreinte, chemin |
| `tools/verify.py` | Contrôle d'intégrité local |

## Import recommandé

Extraire le ZIP dans un dossier temporaire. Examiner les fichiers puis copier ou utiliser les catégories dans le dépôt `openg7-ai-training`. Ne pas écraser un corpus existant, ni publier les archives de référence sans vérifier les droits, secrets éventuels et pièces internes. Aucun commit n'a été réalisé.

Les identifiants OGT sont stables au sein de cette livraison ; seul OGT-0001 est repris de la convention discutée le 27 décembre. Le reste des IDs a été attribué lors de l'archivage. Les références peuvent rester utiles même si le dépôt source évolue entre révisions.

Un prompt historique n'est ni un jugement automatique sur la qualité du code, ni une preuve de réussite. La prochaine étape est d'apparier chaque prompt avec la sortie et la validation réelles de Codex.
