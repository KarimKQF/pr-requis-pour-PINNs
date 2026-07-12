# Prérequis pour les Physics-Informed Neural Networks

## Objectif

Ce dépôt organise une bibliothèque technique personnelle et reproductible sur les mathématiques appliquées, les EDP, l’analyse numérique, les Physics-Informed Neural Networks (PINNs), la stabilité, la généralisation temporelle et la modélisation des inondations.

Il ne cherche pas à accumuler des liens : chaque entrée du catalogue documente sa provenance officielle, son niveau, son intérêt précis, son statut d’accès, sa licence et les contrôles effectués. Les ressources externes restent soumises à leurs licences et droits d'auteur respectifs. Leur présence dans le catalogue ne transfère aucun droit.

## Structure

- `catalog/` : métadonnées, BibTeX, checksums et audits générés ;
- `curriculum/` : parcours progressif relié aux objectifs du projet ;
- `indexes/` : vues thématiques et sélection prioritaire ;
- `resources/` : fiches et liens redistribuables, sans collection indiscriminée de PDF ;
- `scripts/` : découverte, validation, téléchargement local, génération et audits ;
- `tests/` : contrôles automatisés du schéma, des politiques et des scripts ;
- `external_repositories/` : registre des dépôts externes, sans vendoring ;
- `local_library/` : fichiers téléchargés localement, ignorés par Git.

## Démarrage rapide

```bash
git clone https://github.com/KarimKQF/pr-requis-pour-PINNs.git
cd pr-requis-pour-PINNs
python -m venv .venv
```

Activation sous Windows PowerShell :

```powershell
.\.venv\Scripts\Activate.ps1
```

Activation sous Linux ou macOS :

```bash
source .venv/bin/activate
```

## Installation

```bash
python -m pip install -r requirements.txt
```

## Utilisation

Validation des liens :

```bash
python scripts/validate_urls.py
```

Téléchargement local des ressources essentielles autorisées :

```bash
python scripts/download_resources.py --priority essential
```

Génération du catalogue et des index :

```bash
python scripts/generate_catalog.py
python scripts/generate_indexes.py
```

Audit complet :

```bash
python scripts/verify_repository.py
python -m pytest
```

## Politique de droits d’auteur

La majorité des fichiers restent dans `local_library/`, hors historique Git. Un PDF n’est publiable dans `resources/` que si `redistribution_allowed=true` est établi par une licence ou une autorisation explicite. Une URL directe vers un PDF ne constitue pas, à elle seule, une preuve d’autorisation de redistribution. En cas d’incertitude, le dépôt conserve uniquement la référence, l’URL officielle, les métadonnées et, lorsqu’un téléchargement local est légal, son checksum.

## Qualité et scores

`quality_score` et `relevance_score` utilisent une échelle ordinale de 1 à 5 :

- 1 : faible adéquation ou vérification minimale ;
- 2 : utile en complément ;
- 3 : ressource solide pour le sous-thème ;
- 4 : ressource de haute qualité couvrant plusieurs objectifs ;
- 5 : référence prioritaire, officielle ou faisant autorité.

Ces scores servent au tri pédagogique et ne prétendent pas mesurer une qualité scientifique avec une précision statistique.

## État du catalogue

<!-- CATALOG_STATS_START -->
- Ressources totales : 112
- Vérifiées : 48
- Téléchargées localement : 10
- Liens seulement : 22
- Licences incertaines : 43
- Liens cassés : 0
<!-- CATALOG_STATS_END -->

Cette section est mise à jour par `scripts/generate_catalog.py`.

## Contribution

Lire [CONTRIBUTING.md](CONTRIBUTING.md). Toute nouvelle ressource doit pointer vers une source officielle, inclure un statut de licence conservateur et passer les validations. Aucun credential, fichier personnel ou document non redistribuable ne doit être ajouté.

## Licence

Le code, les métadonnées et les textes originaux de ce dépôt sont placés sous licence MIT, sauf indication contraire. Cette licence ne couvre pas les ressources externes référencées.

