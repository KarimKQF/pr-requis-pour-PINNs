# Documentations

16 ressources sélectionnées depuis le catalogue canonique.

### Automatic differentiation package — torch.autograd

- **Auteur/institution :** PyTorch contributors / PyTorch Foundation
- **Année :** 2026
- **Type :** documentation
- **Niveau :** M1
- **Thème :** programmation — Autograd; dérivées d'ordre supérieur; Jacobiennes; Hessiennes; gradcheck
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** BSD 3-Clause License (verified)
- **Pourquoi cette ressource est utile :** Référence officielle pour requires_grad, torch.autograd.grad, create_graph, Jacobiennes/Hessiennes et contrôle numérique des gradients. La licence BSD-3-Clause du dépôt de documentation a été vérifiée. Scores 5/5: autorité primaire et prérequis immédiat pour coder un résidu PINN.
- **Sections prioritaires :** Autograd; dérivées d'ordre supérieur; Jacobiennes; Hessiennes; gradcheck
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/pytorch/docs
- **Lien officiel :** [https://docs.pytorch.org/docs/stable/autograd](https://docs.pytorch.org/docs/stable/autograd)
- **Chemin local :** —

### PyTorch Reproducibility Notes

- **Auteur/institution :** PyTorch Contributors / PyTorch Foundation; Linux Foundation
- **Année :** 2025
- **Type :** documentation
- **Niveau :** M1
- **Thème :** programmation — random seeds; deterministic algorithms; CUDA nondeterminism; DataLoader workers; cuDNN benchmarking; reproducibility
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** BSD-3-Clause (verified)
- **Pourquoi cette ressource est utile :** Checklist opérationnelle indispensable: seed Python/NumPy/PyTorch, Generator et worker_init_fn du DataLoader, désactivation de cudnn.benchmark, torch.use_deterministic_algorithms et métadonnées de plateforme/version. La page avertit explicitement que la reproductibilité n'est pas garantie entre versions, commits, plateformes, CPU et GPU.
- **Sections prioritaires :** random seeds; deterministic algorithms; CUDA nondeterminism; DataLoader workers; cuDNN benchmarking; reproducibility
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/pytorch/pytorch
- **Lien officiel :** [https://docs.pytorch.org/docs/stable/notes/randomness.html](https://docs.pytorch.org/docs/stable/notes/randomness.html)
- **Chemin local :** —

### SWASHES: Shallow Water Analytic Solutions for Hydraulic and Environmental Studies

- **Auteur/institution :** Olivier Delestre; Carine Lucas; Pierre-Antoine Ksinant Garcia; Frédéric Darboux; Christian Laguerre; Noémie Gaveau; Maxime Rougier; Anne-Céline Boulanger; Marco Mancini; Stéphane Cordier; François James / Institut Denis Poisson; Université d'Orléans; INRAE; CNRS
- **Année :** 2024
- **Type :** documentation
- **Niveau :** M1
- **Thème :** saint_venant_flood — analytic benchmarks; subcritical and supercritical flow; shocks; wet/dry; rainfall; infiltration; Manning friction; topography
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** CeCILL-2.0 (verified)
- **Pourquoi cette ressource est utile :** Bibliothèque de solutions analytiques 1D/2D pour valider un solveur ou un PINN. Couvre écoulements stationnaires/transitoires, chocs, domaines secs, pluie et frottement du sol. La page officielle indique explicitement CeCILL-V2; redistribuer seulement l'archive logicielle obtenue via le bouton Download officiel, avec la licence et les obligations d'attribution correspondantes. Aucun lien direct stable vers l'archive source n'est exposé dans la page vérifiée.
- **Sections prioritaires :** analytic benchmarks; subcritical and supercritical flow; shocks; wet/dry; rainfall; infiltration
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://sourcesup.renater.fr/projects/swashes/
- **Lien officiel :** [https://www.idpoisson.fr/en/swashes/](https://www.idpoisson.fr/en/swashes/)
- **Chemin local :** —

### NumPy User Guide and API Reference

- **Auteur/institution :** NumPy Developers / NumPy project; NumFOCUS
- **Année :** 2026
- **Type :** documentation
- **Niveau :** prerequisite
- **Thème :** programmation — arrays; broadcasting; vectorization; random generators; linear algebra; floating-point error handling; testing
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** BSD-3-Clause (verified)
- **Pourquoi cette ressource est utile :** Documentation primaire pour les tableaux de champs, masques sec/mouillé, broadcasting et I/O numérique. Sections prioritaires: dtypes, indexing, broadcasting, Generator/default_rng, linalg, numpy.errstate, numpy.testing et limites de précision. La page de licence couvre explicitement le logiciel et sa documentation sous BSD-3-Clause.
- **Sections prioritaires :** arrays; broadcasting; vectorization; random generators; linear algebra; floating-point error handling
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/numpy/numpy
- **Lien officiel :** [https://numpy.org/doc/stable/](https://numpy.org/doc/stable/)
- **Chemin local :** —

### pytest Documentation

- **Auteur/institution :** pytest Development Team / pytest-dev
- **Année :** 2026
- **Type :** documentation
- **Niveau :** prerequisite
- **Thème :** programmation — unit tests; fixtures; parametrization; approximate numerical equality; temporary paths; test discovery; profiling test duration
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** MIT (verified)
- **Pourquoi cette ressource est utile :** Couvrir au minimum tests de schéma du catalogue, URL mockées, politiques de licence, checksum et CLI dry-run. Pour le code scientifique: pytest.approx avec tolérances justifiées, parametrization sur cas sec/mouillé et fixtures temporaires; éviter des snapshots numériques trop stricts entre plateformes.
- **Sections prioritaires :** unit tests; fixtures; parametrization; approximate numerical equality; temporary paths; test discovery
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/pytest-dev/pytest
- **Lien officiel :** [https://docs.pytest.org/en/stable/contents.html](https://docs.pytest.org/en/stable/contents.html)
- **Chemin local :** —

### SciPy Statistical Functions: Bootstrap, Correlation and Hypothesis Tests

- **Auteur/institution :** SciPy Developers / SciPy project; NumFOCUS
- **Année :** 2026
- **Type :** documentation
- **Niveau :** M1
- **Thème :** programmation — bootstrap confidence intervals; paired resampling; Pearson correlation; Spearman correlation; permutation tests; scientific computing
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** BSD-3-Clause (verified)
- **Pourquoi cette ressource est utile :** Point d'entrée officiel pour scipy.stats. Lire surtout scipy.stats.bootstrap (percentile/basic/BCa, paired=True et rng), pearsonr, spearmanr/spearmanrho, permutation_test et false_discovery_control. Les exemples bootstrap montrent explicitement un intervalle pour une statistique appariée; le choix de l'unité resamplée reste à la charge de l'expérimentateur.
- **Sections prioritaires :** bootstrap confidence intervals; paired resampling; Pearson correlation; Spearman correlation; permutation tests; scientific computing
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/scipy/scipy
- **Lien officiel :** [https://docs.scipy.org/doc/scipy/reference/stats.html](https://docs.scipy.org/doc/scipy/reference/stats.html)
- **Chemin local :** —

### torch.optim — optimization algorithms including Adam and L-BFGS

- **Auteur/institution :** PyTorch contributors / PyTorch Foundation
- **Année :** 2026
- **Type :** documentation
- **Niveau :** M1
- **Thème :** programmation — Adam; L-BFGS; closures; optimisation de losses composites
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** BSD 3-Clause License (verified)
- **Pourquoi cette ressource est utile :** Documentation primaire des optimisateurs employés dans la pratique PINN; les closures de L-BFGS et la gestion des gradients doivent être maîtrisées avant les expériences. Licence BSD-style vérifiée pour PyTorch et BSD-3-Clause pour le dépôt docs. Scores 5/5 pour l'usage pratique direct.
- **Sections prioritaires :** Adam; L-BFGS; closures; optimisation de losses composites
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/pytorch/pytorch
- **Lien officiel :** [https://docs.pytorch.org/docs/stable/optim.html](https://docs.pytorch.org/docs/stable/optim.html)
- **Chemin local :** —

### Copernicus DEM GLO-30: Product Handbook, Data Access and Licence

- **Auteur/institution :** European Space Agency; European Commission; Airbus Defence and Space GmbH; DLR / Copernicus Data Space Ecosystem; European Space Agency
- **Année :** 2022
- **Type :** documentation
- **Niveau :** M1
- **Thème :** saint_venant_flood — digital elevation model; digital surface model; GLO-30; topographic constraints; vertical accuracy; flood terrain preprocessing
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** Licence for the use of the Copernicus WorldDEM-30 (COP-DEM-GLO-30-F), Articles 3-6 (verified)
- **Pourquoi cette ressource est utile :** Le GLO-30 est un DSM mondial à pas de 1 arc-seconde, pas un DTM nu: bâtiments et végétation peuvent biaiser l'hydraulique. La licence spécifique autorise reproduction, distribution, communication et adaptation, mais impose la mention de source exacte et un avertissement de non-responsabilité aux utilisateurs ultérieurs. Le Product Handbook v5.0 est relié depuis la page officielle mais porte une notice de copyright; il ne doit pas servir de téléchargement redistribuable. Les tuiles nécessitent un compte CDSE, d'où l'absence de lien direct stable.
- **Sections prioritaires :** digital elevation model; digital surface model; GLO-30; topographic constraints; vertical accuracy; flood terrain preprocessing
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM)
- **Chemin local :** —

### HEC-RAS 6.0 Hydraulic Reference Manual

- **Auteur/institution :** Hydrologic Engineering Center / U.S. Army Corps of Engineers
- **Année :** 2021
- **Type :** documentation
- **Niveau :** M1
- **Thème :** saint_venant_flood — 1D and 2D flood modelling; shallow water equations; finite volumes; wetting and drying; Manning roughness; precipitation; Green-Ampt infiltration; terrain
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Référence officielle orientée pratique: hypothèses et dérivations hydrauliques, solveur 2D implicite en volumes finis, cellules partiellement mouillées, frottement de Manning, précipitation et trois modèles d'infiltration. Bien qu'il s'agisse d'un site fédéral, le PDF ne fournit pas une licence de redistribution explicite; conserver en lien ou bibliothèque locale.
- **Sections prioritaires :** 1D and 2D flood modelling; shallow water equations; finite volumes; wetting and drying; Manning roughness; precipitation
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://www.hec.usace.army.mil/confluence/rasdocs?category=Hydraulics+Documentation](https://www.hec.usace.army.mil/confluence/rasdocs?category=Hydraulics+Documentation)
- **Chemin local :** —

### GitHub Docs

- **Auteur/institution :** GitHub Documentation Team and contributors / GitHub, Inc.
- **Année :** 2026
- **Type :** documentation
- **Niveau :** prerequisite
- **Thème :** programmation — GitHub repositories; pull requests; issues; Actions; security; releases; licensing; collaboration
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** CC-BY-4.0 (documentation/content/assets/data); MIT (site code) (verified)
- **Pourquoi cette ressource est utile :** Sections prioritaires: création/configuration du dépôt, pull requests, GitHub Actions, releases, règles de branche, recherche de secrets et licence d'un dépôt. Le dépôt officiel distingue clairement CC-BY-4.0 pour le contenu et MIT pour le code; préserver cette séparation lors d'une éventuelle réutilisation.
- **Sections prioritaires :** GitHub repositories; pull requests; issues; Actions; security; releases
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/github/docs
- **Lien officiel :** [https://docs.github.com/](https://docs.github.com/)
- **Chemin local :** —

### JAX: The Sharp Bits

- **Auteur/institution :** JAX Authors / JAX project; Google
- **Année :** 2026
- **Type :** documentation
- **Niveau :** M2
- **Thème :** programmation — JAX secondary resource; functional purity; JIT; tracing; random keys; array updates; default precision; x64 mode
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** Apache-2.0 (verified)
- **Pourquoi cette ressource est utile :** Ressource secondaire, conformément au périmètre. Elle évite des erreurs silencieuses lors d'un port PyTorch→JAX: fonctions pures, effets de bord sous jit, immutabilité, clés PRNG explicites, promotion de types et activation de jax_enable_x64. Ne pas introduire JAX dans le parcours essentiel tant que le pipeline PyTorch n'est pas stable.
- **Sections prioritaires :** JAX secondary resource; functional purity; JIT; tracing; random keys; array updates
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/jax-ml/jax
- **Lien officiel :** [https://docs.jax.dev/en/latest/notebooks/Common_Gotchas_in_JAX.html](https://docs.jax.dev/en/latest/notebooks/Common_Gotchas_in_JAX.html)
- **Chemin local :** —

### Matplotlib User Guide, Tutorials and Examples

- **Auteur/institution :** Matplotlib Development Team / Matplotlib project; NumFOCUS
- **Année :** 2026
- **Type :** documentation
- **Niveau :** prerequisite
- **Thème :** programmation — scientific visualization; figures and axes; uncertainty bands; colormaps; normalization; publication output; performance
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** Matplotlib License (PSF-based, BSD-compatible) (verified)
- **Pourquoi cette ressource est utile :** Pour cartes de profondeur, courbes par horizon, bandes bootstrap et figures multi-seeds. Sections prioritaires: Figure/Axes, imshow/pcolormesh, Normalize, colorbars, styles, constrained layout, export vectoriel et performance des Artists. Toujours choisir des colormaps perceptuelles et afficher les unités/masques secs.
- **Sections prioritaires :** scientific visualization; figures and axes; uncertainty bands; colormaps; normalization; publication output
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/matplotlib/matplotlib
- **Lien officiel :** [https://matplotlib.org/stable/users/index.html](https://matplotlib.org/stable/users/index.html)
- **Chemin local :** —

### pandas User Guide

- **Auteur/institution :** pandas Development Team / pandas project; NumFOCUS
- **Année :** 2026
- **Type :** documentation
- **Niveau :** prerequisite
- **Thème :** programmation — tabular data; joins; groupby; missing values; time series; window operations; reproducible result tables; I/O
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** BSD-3-Clause (verified)
- **Pourquoi cette ressource est utile :** À utiliser pour une table longue avec colonnes method, seed, event, epoch/horizon et metric, puis groupby/aggregate sans perdre l'unité expérimentale. Lire missing data, merge validation, categorical data, groupby, windowing, time series et Parquet. Ne pas moyenner précocement les seeds ou horizons.
- **Sections prioritaires :** tabular data; joins; groupby; missing values; time series; window operations
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/pandas-dev/pandas
- **Lien officiel :** [https://pandas.pydata.org/docs/user_guide/](https://pandas.pydata.org/docs/user_guide/)
- **Chemin local :** —

### Python Documentation: Logging, Profiling, Virtual Environments and Floating-Point Arithmetic

- **Auteur/institution :** Python Software Foundation; Python Documentation Contributors / Python Software Foundation
- **Année :** 2026
- **Type :** documentation
- **Niveau :** prerequisite
- **Thème :** programmation — logging; cProfile; timeit; venv; floating-point representation; environment metadata
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** PSF-License-2.0; 0BSD for examples, recipes and documentation code (verified)
- **Pourquoi cette ressource est utile :** Sous-pages prioritaires: /3/howto/logging.html, /3/library/profile.html, /3/library/timeit.html, /3/library/venv.html et /3/tutorial/floatingpoint.html. Le logging doit capturer config, seed, commit, versions et matériel; profiler avant d'optimiser; comparer les flottants avec tolérances, pas par égalité exacte. La documentation est PSF-2.0 et son code d'exemple est aussi 0BSD.
- **Sections prioritaires :** logging; cProfile; timeit; venv; floating-point representation; environment metadata
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/python/cpython
- **Lien officiel :** [https://docs.python.org/3/](https://docs.python.org/3/)
- **Chemin local :** —

### PyYAML Documentation

- **Auteur/institution :** Kirill Simonov; Ingy döt Net; YAML community / PyYAML project; YAML community
- **Année :** 2026
- **Type :** documentation
- **Niveau :** prerequisite
- **Thème :** programmation — YAML configuration; safe loading; serialization; Unicode; reproducible experiment configs
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** MIT (verified)
- **Pourquoi cette ressource est utile :** Pour configurer datasets, seeds, losses et chemins sans les coder en dur. Employer yaml.safe_load/safe_dump; ne jamais yaml.load sur un fichier non fiable. Valider ensuite le schéma et enregistrer la configuration résolue avec le run, car YAML seul ne garantit ni types stricts ni reproductibilité.
- **Sections prioritaires :** YAML configuration; safe loading; serialization; Unicode; reproducible experiment configs
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/yaml/pyyaml
- **Lien officiel :** [https://pyyaml.org/wiki/PyYAMLDocumentation](https://pyyaml.org/wiki/PyYAMLDocumentation)
- **Chemin local :** —

### TimeSeriesSplit: Time-Aware Cross-Validation

- **Auteur/institution :** scikit-learn developers / scikit-learn
- **Année :** 2026
- **Type :** documentation
- **Niveau :** prerequisite
- **Thème :** statistiques — temporal evaluation; expanding-window validation; leakage prevention; forecast horizon; gap between train and test
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** BSD-3-Clause (verified)
- **Pourquoi cette ressource est utile :** Documentation officielle minimale mais précise: les ensembles d'entraînement croissent chronologiquement et chaque test vient après le train; gap et test_size permettent de matérialiser l'horizon. Pour des crues, ajouter un groupement par événement/bassin afin d'éviter qu'un même événement apparaisse dans train et test; TimeSeriesSplit seul ne garantit pas cette séparation.
- **Sections prioritaires :** temporal evaluation; expanding-window validation; leakage prevention; forecast horizon; gap between train and test
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/scikit-learn/scikit-learn
- **Lien officiel :** [https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html)
- **Chemin local :** —
