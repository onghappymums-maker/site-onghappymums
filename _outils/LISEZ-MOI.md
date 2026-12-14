# Outils du site onghappymums.org

Ce dossier n'est pas publié (voir netlify.toml). Il sert à fabriquer et vérifier le site.

- `build.py` : génère toutes les pages HTML, le sitemap et robots.txt à partir des textes qu'il contient. Lancer depuis la racine du dépôt : `python3 _outils/build.py`
- `verifier.py` : vérifie les liens internes et les formulaires (Playwright). `python3 _outils/verifier.py .`
- `standalone.py` : crée des pages autonomes (images intégrées) pour prévisualiser sur téléphone. `python3 _outils/standalone.py . ../pages-autonomes`

Ajouter un article : écrire sa page dans build.py (sur le modèle des articles ART19 à ART40), ajouter sa carte dans la liste `news`, relancer build.py, vérifier, puis publier sur la branche main. Netlify met le site à jour tout seul.

Dépôt relié à Netlify (projet onghappymums) le 14 décembre 2026 : chaque envoi sur main publie le site.
