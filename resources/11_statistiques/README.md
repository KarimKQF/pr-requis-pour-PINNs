# Statistiques et reproductibilité

11 ressources sélectionnées depuis le catalogue canonique.

### Accounting for Variance in Machine Learning Benchmarks

- **Auteur/institution :** Xavier Bouthillier; Pierre Delaunay; Mirko Bronzi; Assya Trofimov; Brennan Nichyporuk; Justin Szeto; Naz Sepah; Edward Raff; Kanika Madan; Vikram Voleti; Samira Ebrahimi Kahou; Vincent Michalski; Dmitriy Serdyuk; Tal Arbel; Chris Pal; Gaël Varoquaux; Pascal Vincent / MLSys; Mila; Université de Montréal; McGill University; Inria
- **Année :** 2021
- **Type :** article
- **Niveau :** research
- **Thème :** statistiques — multi-seed evaluation; data sampling; initialization variance; hyperparameter variance; benchmark design; compute-efficient comparison
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (PDF states copyright 2021 by the authors without an explicit public licence) (unclear)
- **Pourquoi cette ressource est utile :** Référence primaire pour justifier plusieurs essais et séparer les sources de variance: échantillonnage, augmentation, initialisation et recherche d'hyperparamètres. Utile pour définir l'unité expérimentale et éviter de traiter les epochs ou folds comme des réplications indépendantes. PDF officiel accessible, mais licence de redistribution non explicite. Aucun dépôt de code maintenu n'a été retrouvé: l'ancien lien GitHub répond 404 et le bouton Code de la page de l'auteur est vide.
- **Sections prioritaires :** multi-seed evaluation; data sampling; initialization variance; hyperparameter variance; benchmark design; compute-efficient comparison
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://proceedings.mlsys.org/paper/2021/hash/0184b0cd3cfb185989f858a1d9f5c1eb-Abstract.html](https://proceedings.mlsys.org/paper/2021/hash/0184b0cd3cfb185989f858a1d9f5c1eb-Abstract.html)
- **Chemin local :** —

### Improving Reproducibility in Machine Learning Research: A Report from the NeurIPS 2019 Reproducibility Program

- **Auteur/institution :** Joelle Pineau; Philippe Vincent-Lamarre; Koustuv Sinha; Vincent Larivière; Alina Beygelzimer; Florence d'Alché-Buc; Emily Fox; Hugo Larochelle / Journal of Machine Learning Research; NeurIPS
- **Année :** 2021
- **Type :** article
- **Niveau :** M1
- **Thème :** statistiques — ML reproducibility; experimental reporting; code submission; checklists; uncertainty; compute budgets
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** CC-BY-4.0 (verified)
- **Pourquoi cette ressource est utile :** Base institutionnelle pour un protocole reproductible: checklist, soumission du code, description des données, budget de calcul, hyperparamètres et résultats avec variabilité. À convertir en checklist locale pour seeds, versions, matériel et scripts. JMLR exige CC-BY-4.0 dans son accord de publication depuis 2017; cet article de 2021 est couvert.
- **Sections prioritaires :** ML reproducibility; experimental reporting; code submission; checklists; uncertainty; compute budgets
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://www.jmlr.org/papers/v22/20-303.html](https://www.jmlr.org/papers/v22/20-303.html)
- **Chemin local :** —

### Statistical Comparisons of Classifiers over Multiple Data Sets

- **Auteur/institution :** Janez Demšar / Journal of Machine Learning Research; University of Ljubljana
- **Année :** 2006
- **Type :** article
- **Niveau :** M1
- **Thème :** statistiques — paired tests; Wilcoxon signed-rank; Friedman test; post-hoc tests; multiple comparisons; critical-difference diagrams
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (2006 JMLR copyright notice; current CC-BY-4.0 agreement not assumed retroactive) (unclear)
- **Pourquoi cette ressource est utile :** Explique pourquoi les comparaisons doivent être appariées sur les mêmes jeux/cas, recommande Wilcoxon pour deux méthodes et Friedman avec post-hoc pour plusieurs méthodes. À ne pas transposer mécaniquement aux folds dépendants d'un seul dataset; la vraie unité de réplication doit être explicitée. Licence historique non confirmée, donc lien seulement.
- **Sections prioritaires :** paired tests; Wilcoxon signed-rank; Friedman test; post-hoc tests; multiple comparisons; critical-difference diagrams
- **Démonstrations importantes :** preuves/démonstrations présentes
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://www.jmlr.org/papers/v7/demsar06a.html](https://www.jmlr.org/papers/v7/demsar06a.html)
- **Chemin local :** —

### Calculating and Reporting Effect Sizes to Facilitate Cumulative Science: A Practical Primer for t-Tests and ANOVAs

- **Auteur/institution :** Daniël Lakens / Eindhoven University of Technology; Frontiers in Psychology
- **Année :** 2013
- **Type :** article
- **Niveau :** M1
- **Thème :** statistiques — effect sizes; paired designs; Cohen's d; eta squared; confidence intervals; practical significance
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** CC-BY-3.0 (verified)
- **Pourquoi cette ressource est utile :** Primer calculatoire pour compléter les p-values par une amplitude interprétable. Les sections sur plans intra-sujets sont pertinentes lorsque chaque seed/scénario fournit une paire de résultats. Ne couvre pas à lui seul les tailles d'effet non paramétriques ni les structures hiérarchiques; l'utiliser avec Demšar et les modèles mixtes.
- **Sections prioritaires :** effect sizes; paired designs; Cohen's d; eta squared; confidence intervals; practical significance
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2013.00863/full](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2013.00863/full)
- **Chemin local :** —

### The Problem of Pseudoreplication in Neuroscientific Studies: Is It Affecting Your Analysis?

- **Auteur/institution :** Stanley E. Lazic / BMC Neuroscience
- **Année :** 2010
- **Type :** article
- **Niveau :** M1
- **Thème :** statistiques — experimental unit; pseudoreplication; nested observations; repeated measures; temporal and spatial correlation
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** CC-BY-2.0 (verified)
- **Pourquoi cette ressource est utile :** Définit clairement la pseudo-réplication: observations corrélées traitées comme indépendantes. Transposition directe au projet: pixels, epochs, batches et checkpoints d'un même run ne sont pas des réplications; les seeds ou événements indépendants sont les unités candidates, avec scénarios/temps modélisés comme niveaux répétés ou hiérarchiques.
- **Sections prioritaires :** experimental unit; pseudoreplication; nested observations; repeated measures; temporal and spatial correlation
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://pmc.ncbi.nlm.nih.gov/articles/PMC2817684/](https://pmc.ncbi.nlm.nih.gov/articles/PMC2817684/)
- **Chemin local :** —

### An Introduction to the Bootstrap

- **Auteur/institution :** Bradley Efron; Robert J. Tibshirani / Chapman & Hall/CRC; Routledge
- **Année :** 1994
- **Type :** book
- **Niveau :** M1
- **Thème :** statistiques — bootstrap; bias; standard errors; percentile and BCa confidence intervals; permutation tests; cross-validation
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** Chapman & Hall copyright; all rights reserved (verified)
- **Pourquoi cette ressource est utile :** Référence complète pour comprendre erreurs standard bootstrap, biais, intervalles percentile et BCa, tests de permutation et validation croisée. Elle complète la documentation computationnelle SciPy mais ne doit pas être téléchargée ou copiée depuis une source non autorisée.
- **Sections prioritaires :** bootstrap; bias; standard errors; percentile and BCa confidence intervals; permutation tests; cross-validation
- **Démonstrations importantes :** preuves/démonstrations présentes
- **Exercices disponibles :** oui
- **Code disponible :** oui
- **Lien officiel :** [https://www.routledge.com/An-Introductionto-the-Bootstrap/Efron-Tibshirani/p/book/9780412042317](https://www.routledge.com/An-Introductionto-the-Bootstrap/Efron-Tibshirani/p/book/9780412042317)
- **Chemin local :** —

### Data Analysis Using Regression and Multilevel/Hierarchical Models

- **Auteur/institution :** Andrew Gelman; Jennifer Hill / Cambridge University Press
- **Année :** 2006
- **Type :** book
- **Niveau :** M1
- **Thème :** statistiques — regression; hierarchical designs; varying effects; multilevel models; repeated measures; model checking
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** Cambridge University Press copyright; all rights reserved (verified)
- **Pourquoi cette ressource est utile :** Référence appliquée pour modéliser seeds, événements, sites et horizons comme niveaux hiérarchiques plutôt que comme réplications indépendantes. La page officielle contient seulement le front matter et l'accès commercial; elle ne rend pas l'ouvrage redistribuable.
- **Sections prioritaires :** regression; hierarchical designs; varying effects; multilevel models; repeated measures; model checking
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** oui
- **Code disponible :** oui
- **Lien officiel :** [https://www.cambridge.org/highereducation/books/data-analysis-using-regression-and-multilevel-hierarchical-models/32A29531C7FD730C3A68951A17C9D983/frontmatter/91D6AE88FD5D636816711AF15F8F2B09](https://www.cambridge.org/highereducation/books/data-analysis-using-regression-and-multilevel-hierarchical-models/32A29531C7FD730C3A68951A17C9D983/frontmatter/91D6AE88FD5D636816711AF15F8F2B09)
- **Chemin local :** —

### Fitting Linear Mixed-Effects Models Using lme4

- **Auteur/institution :** Douglas Bates; Martin Mächler; Ben Bolker; Steve Walker / Journal of Statistical Software; Foundation for Open Access Statistics
- **Année :** 2015
- **Type :** article
- **Niveau :** M2
- **Thème :** statistiques — linear mixed models; fixed effects; random effects; nested data; repeated measures; REML; model comparison
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** CC-BY-3.0 (article); GPL-2.0-or-later / GPL-compatible (software) (verified)
- **Pourquoi cette ressource est utile :** Référence mathématique et computationnelle des modèles mixtes. Pour les résultats PINN/flood: effet fixe de la méthode, intercepts/pentes aléatoires par seed, événement ou site, et mesures répétées par horizon. La page JSS relie le PDF, le paquet R et le code de réplication et indique CC-BY-3.0 pour l'article.
- **Sections prioritaires :** linear mixed models; fixed effects; random effects; nested data; repeated measures; REML
- **Démonstrations importantes :** preuves/démonstrations présentes
- **Exercices disponibles :** non
- **Code disponible :** https://cran.r-project.org/package=lme4
- **Lien officiel :** [https://www.jstatsoft.org/article/view/v067i01](https://www.jstatsoft.org/article/view/v067i01)
- **Chemin local :** —

### Forecasting: Principles and Practice, Third Edition

- **Auteur/institution :** Rob J. Hyndman; George Athanasopoulos / OTexts; Monash University
- **Année :** 2021
- **Type :** book
- **Niveau :** M1
- **Thème :** statistiques — time series; rolling-origin evaluation; forecast horizons; residual diagnostics; accuracy; forecasting
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear; no explicit redistribution licence identified for the online book (unclear)
- **Pourquoi cette ressource est utile :** Livre web officiel gratuit, version consultée mise à jour le 9 mars 2026. Guide accessible pour organiser une évaluation temporelle par origine et horizon, avec exemples R et exercices; les solutions sont réservées aux enseignants. Gratuit à consulter ne signifie pas redistribuable, donc lien seulement.
- **Sections prioritaires :** time series; rolling-origin evaluation; forecast horizons; residual diagnostics; accuracy; forecasting
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** oui
- **Code disponible :** oui
- **Lien officiel :** [https://otexts.com/fpp3/](https://otexts.com/fpp3/)
- **Chemin local :** —

### Position: Embracing Negative Results in Machine Learning

- **Auteur/institution :** Florian Karl; Malte Kemeter; Gabriel Dax; Paulina Sierak / ICML; Proceedings of Machine Learning Research; Fraunhofer IIS
- **Année :** 2024
- **Type :** article
- **Niveau :** M1
- **Thème :** statistiques — negative results; publication bias; null results; failure modes; reproducibility; reporting incentives
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** CC-BY-4.0 (verified)
- **Pourquoi cette ressource est utile :** Distingue résultats négatifs d'une nouvelle méthode et résultats négatifs de réplication/failure modes, analyse le biais de publication et propose des mesures concrètes de reporting. À utiliser comme justification méthodologique, pas comme guide de test statistique. PMLR publie sous CC-BY-4.0.
- **Sections prioritaires :** negative results; publication bias; null results; failure modes; reproducibility; reporting incentives
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://proceedings.mlr.press/v235/karl24a.html](https://proceedings.mlr.press/v235/karl24a.html)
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
