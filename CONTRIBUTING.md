# Contribuer au catalogue

## Ajouter une ressource

1. Partir de la page officielle de l’auteur, de l’institution, de l’éditeur ou d’une archive reconnue.
2. Vérifier le titre, les auteurs, l’année, le type, la langue et le niveau.
3. Documenter séparément la page de présentation et l’URL de téléchargement.
4. Ne déclarer une licence que si une source officielle l’affiche explicitement.
5. Utiliser `license_status=unclear` et `redistribution_allowed=false` en cas de doute.
6. Ajouter l’entrée à `catalog/resources.json`, puis régénérer les fichiers dérivés.

```bash
python scripts/generate_catalog.py
python scripts/generate_indexes.py
python scripts/audit_licenses.py
python scripts/find_duplicates.py
python scripts/verify_repository.py
python -m pytest
```

## Documents et téléchargements

- Ne jamais ajouter de copie pirate ou contourner une restriction d’accès.
- Conserver par défaut les téléchargements dans `local_library/`, ignoré par Git.
- Ne placer un document dans `resources/` que si sa redistribution est explicitement autorisée.
- Ne pas ajouter de fichier supérieur à 20 Mo sans justification écrite et revue.

## Style des métadonnées

Les notes doivent indiquer ce que la ressource permet précisément d’apprendre ou de reproduire. Éviter les descriptions génériques. Les identifiants restent stables après publication.

