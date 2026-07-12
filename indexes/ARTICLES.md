# Articles

37 ressources sélectionnées depuis le catalogue canonique.

### Characterizing possible failure modes in physics-informed neural networks

- **Auteur/institution :** Aditi S. Krishnapriyan; Amir Gholami; Shandian Zhe; Robert M. Kirby; Michael W. Mahoney / Lawrence Berkeley National Laboratory; University of California, Berkeley; University of Utah; ICSI
- **Année :** 2021
- **Type :** article
- **Niveau :** research
- **Thème :** pinns — advection; réaction-diffusion; conditionnement; curriculum; séquence temporelle
- **Langue :** en
- **Statut :** téléchargé localement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Étude NeurIPS primaire montrant l'échec de PINNs sur convection, réaction et diffusion, malgré une expressivité suffisante; compare curriculum de coefficient et décomposition séquentielle du temps. PDF officiel librement accessible, licence de redistribution non affichée. Scores 5/5: diagnostic expérimental incontournable.
- **Sections prioritaires :** advection; réaction-diffusion; conditionnement; curriculum; séquence temporelle
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/a1k12/characterizing-pinns-failure-modes
- **Lien officiel :** [https://proceedings.neurips.cc/paper/2021/hash/df438e5206f31600e6ae4af72f2725f1-Abstract.html](https://proceedings.neurips.cc/paper/2021/hash/df438e5206f31600e6ae4af72f2725f1-Abstract.html)
- **Chemin local :** local_library/papers/2021_Aditi_S_Krishnapriyan_Characterizing_possible_failure_modes_in_physics_informed_article_EN.pdf

### Estimates on the generalization error of Physics Informed Neural Networks (PINNs) for approximating PDEs

- **Auteur/institution :** Siddhartha Mishra; Roberto Molinaro / ETH Zürich
- **Année :** 2020
- **Type :** article
- **Niveau :** research
- **Thème :** pinns — généralisation; stabilité de l'opérateur; erreur d'entraînement; quadrature; résidu-erreur
- **Langue :** en
- **Statut :** téléchargé localement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Cadre abstrait reliant erreur de généralisation, erreur d'entraînement, nombre de points et stabilité de la PDE, illustré sur plusieurs PDE non linéaires. Licence de la version arXiv non confirmée. Scores 5/5: ressource théorique prioritaire pour ne pas confondre faible loss et faible erreur solution.
- **Sections prioritaires :** généralisation; stabilité de l'opérateur; erreur d'entraînement; quadrature; résidu-erreur
- **Démonstrations importantes :** preuves/démonstrations présentes
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://arxiv.org/abs/2006.16144](https://arxiv.org/abs/2006.16144)
- **Chemin local :** local_library/papers/2020_Siddhartha_Mishra_Estimates_on_the_generalization_error_of_Physics_article_EN.pdf

### Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations

- **Auteur/institution :** Maziar Raissi; Paris Perdikaris; George Em Karniadakis / Brown University
- **Année :** 2019
- **Type :** article
- **Niveau :** M2
- **Thème :** pinns — formulation forte; problèmes directs et inverses; collocation; Burgers; Navier-Stokes
- **Langue :** en
- **Statut :** téléchargé localement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Article fondateur à lire pour la construction de la loss PDE/IC/BC, l'autodifférentiation et les problèmes inverses. La version auteur arXiv est légalement accessible; aucune licence de redistribution explicite n'a été confirmée. Scores 5/5: source primaire canonique et correspondance directe avec le projet.
- **Sections prioritaires :** formulation forte; problèmes directs et inverses; collocation; Burgers; Navier-Stokes
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/maziarraissi/PINNs
- **Lien officiel :** [https://doi.org/10.1016/j.jcp.2018.10.045](https://doi.org/10.1016/j.jcp.2018.10.045)
- **Chemin local :** local_library/papers/2019_Maziar_Raissi_Physics_informed_neural_networks_A_deep_learning_article_EN.pdf

### Respecting causality is all you need for training physics-informed neural networks

- **Auteur/institution :** Sifan Wang; Shyam Sankaran; Paris Perdikaris / University of Pennsylvania
- **Année :** 2022
- **Type :** article
- **Niveau :** research
- **Thème :** pinns — causal training; temps long; chaos; turbulence; curriculum temporel
- **Langue :** en
- **Statut :** téléchargé localement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Reformule la loss pour respecter l'ordre causal en temps et démontre les gains sur Lorenz, Kuramoto-Sivashinsky et Navier-Stokes turbulentes. Licence arXiv non confirmée. Scores 5/5: référence primaire pour extrapolation temporelle, temps long et critères de convergence causaux.
- **Sections prioritaires :** causal training; temps long; chaos; turbulence; curriculum temporel
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/PredictiveIntelligenceLab/jaxpi
- **Lien officiel :** [https://arxiv.org/abs/2203.07404](https://arxiv.org/abs/2203.07404)
- **Chemin local :** local_library/papers/2022_Sifan_Wang_Respecting_causality_is_all_you_need_for_article_EN.pdf

### Understanding and mitigating gradient pathologies in physics-informed neural networks

- **Auteur/institution :** Sifan Wang; Yujun Teng; Paris Perdikaris / University of Pennsylvania
- **Année :** 2020
- **Type :** article
- **Niveau :** research
- **Thème :** pinns — gradient imbalance; raideur numérique; pondération adaptative; architecture
- **Langue :** en
- **Statut :** téléchargé localement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Analyse la raideur et le déséquilibre des gradients entre termes de loss, puis propose un annealing fondé sur les statistiques de gradient. Licence arXiv non confirmée. Scores 5/5: explique directement pourquoi une loss composite peut être dominée par un objectif.
- **Sections prioritaires :** gradient imbalance; raideur numérique; pondération adaptative; architecture
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/PredictiveIntelligenceLab/GradientPathologiesPINNs
- **Lien officiel :** [https://arxiv.org/abs/2001.04536](https://arxiv.org/abs/2001.04536)
- **Chemin local :** local_library/papers/2020_Sifan_Wang_Understanding_and_mitigating_gradient_pathologies_in_physics_article_EN.pdf

### A Fast and Stable Well-Balanced Scheme with Hydrostatic Reconstruction for Shallow Water Flows

- **Auteur/institution :** Emmanuel Audusse; François Bouchut; Marie-Odile Bristeau; Rupert Klein; Benoît Perthame / SIAM; Freie Universität Berlin institutional repository
- **Année :** 2004
- **Type :** article
- **Niveau :** M2
- **Thème :** saint_venant_flood — well-balanced schemes; lake at rest; hydrostatic reconstruction; positivity; entropy inequality; topography
- **Langue :** en
- **Statut :** téléchargé localement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Article primaire de la reconstruction hydrostatique. Il établit la préservation de l'état lac au repos, la non-négativité de la hauteur et une inégalité d'entropie semi-discrète. Le PDF est légalement exposé par un dépôt institutionnel, mais aucune licence de redistribution explicite n'est affichée: usage local seulement.
- **Sections prioritaires :** well-balanced schemes; lake at rest; hydrostatic reconstruction; positivity; entropy inequality; topography
- **Démonstrations importantes :** preuves/démonstrations présentes
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://publications.imp.fu-berlin.de/478/](https://publications.imp.fu-berlin.de/478/)
- **Chemin local :** local_library/papers/2004_Emmanuel_Audusse_A_Fast_and_Stable_Well_Balanced_Scheme_article_EN.pdf

### Finite volume schemes and Lax-Wendroff consistency

- **Auteur/institution :** Robert Eymard; Thierry Gallouët; Raphaèle Herbin; Jean-Claude Latché / Académie des sciences; Université Gustave Eiffel; Aix-Marseille Université
- **Année :** 2022
- **Type :** article
- **Niveau :** M2
- **Thème :** lois_conservation — Lax-Richtmyer; Lax-Wendroff; consistance; stabilité; compacité; CFL; transport; chaleur; Burgers; volumes finis décalés
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** CC BY 4.0 (verified)
- **Pourquoi cette ressource est utile :** Article de synthèse et d'analyse publié en ligne en 2022 (volume daté 2024). Relie les cadres Lax-Richtmyer et Lax-Wendroff, stabilité, compacité et CFL, avec exemples transport, chaleur et Burgers. Licence CC BY 4.0 affichée par la revue; redistribution avec attribution permise. Scores 5/5 : complément moderne, bref et rigoureux aux textes de cours.
- **Sections prioritaires :** Lax-Richtmyer; Lax-Wendroff; consistance; stabilité; compacité; CFL
- **Démonstrations importantes :** preuves/démonstrations présentes
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://comptes-rendus.academie-sciences.fr/mecanique/articles/10.5802/crmeca.132/](https://comptes-rendus.academie-sciences.fr/mecanique/articles/10.5802/crmeca.132/)
- **Chemin local :** —

### A comprehensive study of non-adaptive and residual-based adaptive sampling for physics-informed neural networks

- **Auteur/institution :** Chenxi Wu; Min Zhu; Qinyang Tan; Yadhu Kartha; Lu Lu / Yale University
- **Année :** 2022
- **Type :** article
- **Niveau :** M2
- **Thème :** pinns — collocation; Latin hypercube; low-discrepancy; resampling; RAD; RAR-D
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Compare dix stratégies sur plus de 6000 entraînements et introduit RAD/RAR-D; guide expérimental solide pour choisir et rapporter les points de collocation. Licence arXiv non confirmée. Scores 5/5: étude primaire exhaustive et code auteur disponible.
- **Sections prioritaires :** collocation; Latin hypercube; low-discrepancy; resampling; RAD; RAR-D
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/lu-group/pinn-sampling
- **Lien officiel :** [https://arxiv.org/abs/2207.10289](https://arxiv.org/abs/2207.10289)
- **Chemin local :** —

### An Expert's Guide to Training Physics-informed Neural Networks

- **Auteur/institution :** Sifan Wang; Shyam Sankaran; Hanwen Wang; Paris Perdikaris / University of Pennsylvania
- **Année :** 2023
- **Type :** article
- **Niveau :** M2
- **Thème :** pinns — bonnes pratiques; benchmarks; architecture; précision numérique; ablations; reproductibilité
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Synthèse pratique primaire avec problèmes difficiles, ablations reproductibles, architectures et stratégies d'entraînement modernes; le dépôt JAX-PI documente aussi l'effet de la précision numérique. Licence arXiv non confirmée et licence du dépôt non cataloguée ici. Scores 5/5: guide d'exécution à utiliser après les articles théoriques.
- **Sections prioritaires :** bonnes pratiques; benchmarks; architecture; précision numérique; ablations; reproductibilité
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/PredictiveIntelligenceLab/jaxpi
- **Lien officiel :** [https://arxiv.org/abs/2308.08468](https://arxiv.org/abs/2308.08468)
- **Chemin local :** —

### Inverse-Dirichlet Weighting Enables Reliable Training of Physics Informed Neural Networks

- **Auteur/institution :** Suryanarayana Maddu; Dominik Sturm; Christian L. Müller; Ivo F. Sbalzarini / TU Dresden; Max Planck Institute of Molecular Cell Biology and Genetics
- **Année :** 2021
- **Type :** article
- **Niveau :** research
- **Thème :** pinns — gradient conflict; multi-objective; scale imbalance; catastrophic forgetting; adaptive weighting
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Formalise les conflits entre objectifs causés par échelles, hétéroscédasticité, raideur et interférence; compare une pondération inverse-Dirichlet à Sobolev training. Licence arXiv non confirmée. Scores 5/5 pour la compréhension et le traitement des conflits de gradients.
- **Sections prioritaires :** gradient conflict; multi-objective; scale imbalance; catastrophic forgetting; adaptive weighting
- **Démonstrations importantes :** preuves/démonstrations présentes
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://arxiv.org/abs/2107.00940](https://arxiv.org/abs/2107.00940)
- **Chemin local :** —

### Variational Physics-Informed Neural Networks For Solving Partial Differential Equations

- **Auteur/institution :** Ehsan Kharazmi; Zhongqiang Zhang; George Em Karniadakis / Brown University
- **Année :** 2019
- **Type :** article
- **Niveau :** research
- **Thème :** pinns — formulation faible; Petrov-Galerkin; fonctions test de Legendre; intégration par parties
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Article fondateur des VPINNs: espace d'essai neuronal, espace test polynomial et intégration par parties pour abaisser l'ordre différentiel. Licence arXiv non confirmée. Scores 5/5: pont direct entre Sobolev/formulation faible et PINNs.
- **Sections prioritaires :** formulation faible; Petrov-Galerkin; fonctions test de Legendre; intégration par parties
- **Démonstrations importantes :** preuves/démonstrations présentes
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://arxiv.org/abs/1912.00873](https://arxiv.org/abs/1912.00873)
- **Chemin local :** —

### When and why PINNs fail to train: A neural tangent kernel perspective

- **Auteur/institution :** Sifan Wang; Xinling Yu; Paris Perdikaris / University of Pennsylvania
- **Année :** 2020
- **Type :** article
- **Niveau :** research
- **Thème :** pinns — NTK; dynamique d'entraînement; taux de convergence; pondération des pertes
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Dérive le NTK des PINNs et relie ses spectres aux vitesses de convergence incompatibles des composantes de loss; propose une calibration par valeurs propres. Licence arXiv non confirmée. Scores 5/5: lien théorique central entre optimisation et échec pratique.
- **Sections prioritaires :** NTK; dynamique d'entraînement; taux de convergence; pondération des pertes
- **Démonstrations importantes :** preuves/démonstrations présentes
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/PredictiveIntelligenceLab/PINNsNTK
- **Lien officiel :** [https://arxiv.org/abs/2007.14527](https://arxiv.org/abs/2007.14527)
- **Chemin local :** —

### wPINNs: Weak Physics informed neural networks for approximating entropy solutions of hyperbolic conservation laws

- **Auteur/institution :** Tim De Ryck; Siddhartha Mishra; Roberto Molinaro / ETH Zürich
- **Année :** 2022
- **Type :** article
- **Niveau :** research
- **Thème :** pinns — weak PINN; chocs; lois de conservation hyperboliques; entropie de Kruzhkov; min-max
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Remplace le résidu fort, inadapté aux discontinuités, par un problème min-max faible fondé sur les entropies de Kruzhkov et donne des bornes d'erreur. Version auteur arXiv ouverte, licence non confirmée. Scores 5/5: ressource prioritaire pour Burgers inviscide, chocs et solutions entropiques.
- **Sections prioritaires :** weak PINN; chocs; lois de conservation hyperboliques; entropie de Kruzhkov; min-max
- **Démonstrations importantes :** preuves/démonstrations présentes
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://arxiv.org/abs/2207.08483](https://arxiv.org/abs/2207.08483)
- **Chemin local :** —

### Fourier Neural Operator for Parametric Partial Differential Equations

- **Auteur/institution :** Zongyi Li; Nikola Kovachki; Kamyar Azizzadenesheli; Burigede Liu; Kaushik Bhattacharya; Andrew Stuart; Anima Anandkumar / California Institute of Technology and collaborators
- **Année :** 2021
- **Type :** article
- **Niveau :** research
- **Thème :** scientific_machine_learning — FNO; opérateur intégral spectral; PDE paramétriques; super-résolution; turbulence
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Article ICLR fondateur de FNO, évalué sur Burgers, Darcy et Navier-Stokes et centré sur apprentissage de familles de PDE et transfert de résolution. Texte arXiv accessible, licence non confirmée. Scores 5/5: opérateur neuronal de référence et alternative structurante aux PINNs pointwise.
- **Sections prioritaires :** FNO; opérateur intégral spectral; PDE paramétriques; super-résolution; turbulence
- **Démonstrations importantes :** preuves/démonstrations présentes
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/neuraloperator/neuraloperator
- **Lien officiel :** [https://iclr.cc/virtual/2021/poster/3281](https://iclr.cc/virtual/2021/poster/3281)
- **Chemin local :** —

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

### Data vs. Physics: The Apparent Pareto Front of Physics-Informed Neural Networks

- **Auteur/institution :** Franz M. Rohrhofer; Stefan Posch; Clemens Gößnitzer; Bernhard C. Geiger / Graz University of Technology
- **Année :** 2021
- **Type :** article
- **Niveau :** research
- **Thème :** pinns — multi-objective; Pareto front; nondimensionnalisation; pondération data-physics
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Montre comment les paramètres physiques et le domaine mettent à l'échelle les résidus et déplacent le front de Pareto apparent; utile pour justifier nondimensionnalisation et choix de poids. Licence arXiv non confirmée. Qualité 4/5, pertinence 5/5: étude ciblée et directement actionnable.
- **Sections prioritaires :** multi-objective; Pareto front; nondimensionnalisation; pondération data-physics
- **Démonstrations importantes :** preuves/démonstrations présentes
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://arxiv.org/abs/2105.00862](https://arxiv.org/abs/2105.00862)
- **Chemin local :** —

### DeepXDE: A deep learning library for solving differential equations

- **Auteur/institution :** Lu Lu; Xuhui Meng; Zhiping Mao; George Em Karniadakis / Massachusetts Institute of Technology; Brown University; Xiamen University
- **Année :** 2021
- **Type :** article
- **Niveau :** M1
- **Thème :** pinns — collocation; conditions aux limites; géométries; residual adaptive refinement; benchmarks
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Présentation pédagogique complète du pipeline PINN et source originale de residual-based adaptive refinement. La version arXiv est accessible, mais sa licence de redistribution n'a pas été confirmée; le code possède sa propre licence LGPL. Scores 5/5: référence de mise en œuvre et nombreux exemples PDE.
- **Sections prioritaires :** collocation; conditions aux limites; géométries; residual adaptive refinement; benchmarks
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/lululxvi/deepxde
- **Lien officiel :** [https://epubs.siam.org/doi/abs/10.1137/19M1274067](https://epubs.siam.org/doi/abs/10.1137/19M1274067)
- **Chemin local :** —

### On the convergence of physics informed neural networks for linear second-order elliptic and parabolic type PDEs

- **Auteur/institution :** Yeonjong Shin; Jerome Darbon; George Em Karniadakis / Brown University
- **Année :** 2020
- **Type :** article
- **Niveau :** research
- **Thème :** pinns — convergence; elliptique; parabolique; principe du maximum; normes C0 et H1
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Première justification de consistance forte pour des PINNs sur classes elliptique et parabolique; distingue clairement les hypothèses qui permettent de passer de petits résidus à la convergence. Licence arXiv non confirmée. Scores 5/5: preuve centrale pour le volet résidu-erreur.
- **Sections prioritaires :** convergence; elliptique; parabolique; principe du maximum; normes C0 et H1
- **Démonstrations importantes :** preuves/démonstrations présentes
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://arxiv.org/abs/2004.01806](https://arxiv.org/abs/2004.01806)
- **Chemin local :** —

### Learning Free-Surface Flow with Physics-Informed Neural Networks

- **Auteur/institution :** Raphael Leiteritz; Marcel Hurler; Dirk Pflüger / Technical University of Munich; arXiv
- **Année :** 2021
- **Type :** article
- **Niveau :** research
- **Thème :** saint_venant_flood — PINNs for shallow water; conservative residuals; 1D and 2D experiments; bathymetry; finite-volume baseline
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Étude ciblée PINN-SWE comparant trois formulations du résidu, dont une conservation de masse imposée par construction, sur cas 1D/2D et bathymétrie variable, avec un solveur Godunov en référence. La page arXiv consultée n'affiche pas une licence ouverte permettant la redistribution du PDF: lien/téléchargement local seulement.
- **Sections prioritaires :** PINNs for shallow water; conservative residuals; 1D and 2D experiments; bathymetry; finite-volume baseline
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://arxiv.org/abs/2111.09705](https://arxiv.org/abs/2111.09705)
- **Chemin local :** —

### Sen1Floods11: A Georeferenced Dataset to Train and Test Deep Learning Flood Algorithms for Sentinel-1

- **Auteur/institution :** Derrick Bonafilia; Beth Tellman; Tyler Anderson; Erica Issenberg / Cloud to Street; IEEE/CVF CVPR Workshops
- **Année :** 2020
- **Type :** article
- **Niveau :** M2
- **Thème :** saint_venant_flood — remote sensing; Sentinel-1 SAR; flood segmentation; georeferenced dataset; evaluation splits
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (paper and dataset repository do not state a reusable content/data license) (unclear)
- **Pourquoi cette ressource est utile :** Jeu mondial de 4 831 tuiles sur 11 crues, avec labels eau permanente/eau de crue et code FCNN. Très pertinent pour la segmentation SAR, mais le dépôt public ne contient pas de fichier LICENSE et l'accès public n'implique pas un droit de redistribution. Ne pas recopier les 14 Go ni le papier dans Git; conserver les liens et vérifier manuellement les conditions du bucket avant usage.
- **Sections prioritaires :** remote sensing; Sentinel-1 SAR; flood segmentation; georeferenced dataset; evaluation splits
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/cloudtostreet/Sen1Floods11
- **Lien officiel :** [https://openaccess.thecvf.com/content_CVPRW_2020/html/w11/Bonafilia_Sen1Floods11_A_Georeferenced_Dataset_to_Train_and_Test_Deep_Learning_CVPRW_2020_paper.html](https://openaccess.thecvf.com/content_CVPRW_2020/html/w11/Bonafilia_Sen1Floods11_A_Georeferenced_Dataset_to_Train_and_Test_Deep_Learning_CVPRW_2020_paper.html)
- **Chemin local :** —

### Simultaneous Assimilation of Water Levels from River Gauges and Satellite Flood Maps for Near-Real-Time Flood Mapping

- **Auteur/institution :** Antonio Annis; Fernando Nardi; Fabio Castelli / Hydrology and Earth System Sciences; European Geosciences Union
- **Année :** 2022
- **Type :** article
- **Niveau :** research
- **Thème :** saint_venant_flood — data assimilation; ensemble Kalman filter; gauge levels; satellite flood extent; near-real-time mapping; uncertainty
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** CC-BY-4.0 (verified)
- **Pourquoi cette ressource est utile :** Cas d'étude primaire d'assimilation multi-source dans un modèle hydraulique quasi-2D. Montre le caractère spatial et temporaire des corrections après une image satellite et discute les limites liées à la résolution, au biais du modèle et au temps de revisite. Licence CC-BY-4.0 explicitement affichée par HESS.
- **Sections prioritaires :** data assimilation; ensemble Kalman filter; gauge levels; satellite flood extent; near-real-time mapping; uncertainty
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://hess.copernicus.org/articles/26/1019/2022/](https://hess.copernicus.org/articles/26/1019/2022/)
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

### B-PINNs: Bayesian Physics-Informed Neural Networks for Forward and Inverse PDE Problems with Noisy Data

- **Auteur/institution :** Liu Yang; Xuhui Meng; George Em Karniadakis / Brown University
- **Année :** 2020
- **Type :** article
- **Niveau :** research
- **Thème :** pinns — Bayesian PINNs; HMC; variational inference; bruit; incertitude; problèmes inverses
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Cadre bayésien primaire combinant prior physics-informed et postérieur HMC ou VI; compare aussi dropout et expansion de Karhunen-Loève sur données bruitées. Aucun dépôt de code spécifique n'a été vérifié. Licence arXiv non confirmée. Qualité 5/5; pertinence 4/5 pour la branche incertitude/inverse.
- **Sections prioritaires :** Bayesian PINNs; HMC; variational inference; bruit; incertitude; problèmes inverses
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://arxiv.org/abs/2003.06097](https://arxiv.org/abs/2003.06097)
- **Chemin local :** —

### DGM: A deep learning algorithm for solving partial differential equations

- **Auteur/institution :** Justin Sirignano; Konstantinos Spiliopoulos / University of Illinois at Urbana-Champaign; Boston University
- **Année :** 2018
- **Type :** article
- **Niveau :** research
- **Thème :** pinns — collocation aléatoire; PDE haute dimension; Deep Galerkin Method; Burgers
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Précurseur essentiel de la minimisation de résidu sur points aléatoires, avec théorème d'approximation pour une classe de PDE paraboliques quasi-linéaires. Licence arXiv non confirmée, donc lien seulement. Qualité 5/5; pertinence 4/5 car l'architecture DGM diffère du PINN standard.
- **Sections prioritaires :** collocation aléatoire; PDE haute dimension; Deep Galerkin Method; Burgers
- **Démonstrations importantes :** preuves/démonstrations présentes
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://arxiv.org/abs/1708.07469](https://arxiv.org/abs/1708.07469)
- **Chemin local :** —

### Exact imposition of boundary conditions with distance functions in physics-informed deep neural networks

- **Auteur/institution :** N. Sukumar; Ankit Srivastava / University of California, Davis
- **Année :** 2021
- **Type :** article
- **Niveau :** research
- **Thème :** pinns — hard constraints; distance functions; R-functions; transfinite interpolation; complex geometry
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Construit des fonctions d'essai qui satisfont exactement Dirichlet, Neumann ou Robin, y compris sur géométries complexes, et supprime l'erreur de modélisation des pénalités BC. Licence arXiv non confirmée. Scores 5/5: référence primaire des contraintes dures géométriques.
- **Sections prioritaires :** hard constraints; distance functions; R-functions; transfinite interpolation; complex geometry
- **Démonstrations importantes :** preuves/démonstrations présentes
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://arxiv.org/abs/2104.08426](https://arxiv.org/abs/2104.08426)
- **Chemin local :** —

### Fourier Features Let Networks Learn High Frequency Functions in Low Dimensional Domains

- **Auteur/institution :** Matthew Tancik; Pratul P. Srinivasan; Ben Mildenhall; Sara Fridovich-Keil; Nithin Raghavan; Utkarsh Singhal; Ravi Ramamoorthi; Jonathan T. Barron; Ren Ng / University of California, Berkeley; Google Research; University of California, San Diego
- **Année :** 2020
- **Type :** article
- **Niveau :** research
- **Thème :** pinns — Fourier features; spectral bias; hautes fréquences; NTK; coordinate networks
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Source primaire reliant lente convergence des hautes fréquences, spectre du NTK et encodage Fourier à bande réglable. PDF officiel NeurIPS accessible, licence de redistribution non confirmée. Scores 5/5: fondement direct des architectures multi-échelles utilisées en PINNs.
- **Sections prioritaires :** Fourier features; spectral bias; hautes fréquences; NTK; coordinate networks
- **Démonstrations importantes :** preuves/démonstrations présentes
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/tancik/fourier-feature-networks
- **Lien officiel :** [https://proceedings.neurips.cc/paper/2020/hash/55053683268957697aa39fba6f231c68-Abstract.html](https://proceedings.neurips.cc/paper/2020/hash/55053683268957697aa39fba6f231c68-Abstract.html)
- **Chemin local :** —

### Implicit Neural Representations with Periodic Activation Functions

- **Auteur/institution :** Vincent Sitzmann; Julien N. P. Martel; Alexander W. Bergman; David B. Lindell; Gordon Wetzstein / Stanford University
- **Année :** 2020
- **Type :** article
- **Niveau :** M2
- **Thème :** pinns — SIREN; activations sinusoïdales; initialisation; dérivées; Poisson; Helmholtz; ondes
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Introduit SIREN et son initialisation; évalue explicitement la représentation de dérivées et des problèmes Poisson, Helmholtz et onde. PDF officiel NeurIPS accessible, licence non confirmée. Qualité 5/5; pertinence PINN 4/5 car le cadre est plus large que les PINNs.
- **Sections prioritaires :** SIREN; activations sinusoïdales; initialisation; dérivées; Poisson; Helmholtz
- **Démonstrations importantes :** preuves/démonstrations présentes
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/vsitzmann/siren
- **Lien officiel :** [https://proceedings.neurips.cc/paper/2020/hash/53c04118df112c13a8c34b38343b9c10-Abstract.html](https://proceedings.neurips.cc/paper/2020/hash/53c04118df112c13a8c34b38343b9c10-Abstract.html)
- **Chemin local :** —

### PPINN: Parareal Physics-Informed Neural Network for time-dependent PDEs

- **Auteur/institution :** Xuhui Meng; Zhen Li; Dongkun Zhang; George Em Karniadakis / Brown University; Clemson University
- **Année :** 2020
- **Type :** article
- **Niveau :** research
- **Thème :** pinns — hybride solveur-réseau; Parareal; temps long; coarse solver; parallélisation temporelle
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Méthode hybride solveur-réseau: un intégrateur grossier sériel initialise et supervise des PINNs fins parallèles sur des sous-intervalles; évaluée sur Burgers et réaction-diffusion en temps long. Preprint auteur arXiv accessible, licence non confirmée. Scores 5/5: source primaire pour Parareal, temps long et couplage solveur-PINN.
- **Sections prioritaires :** hybride solveur-réseau; Parareal; temps long; coarse solver; parallélisation temporelle
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://doi.org/10.1016/j.cma.2020.113250](https://doi.org/10.1016/j.cma.2020.113250)
- **Chemin local :** —

### What Every Computer Scientist Should Know About Floating-Point Arithmetic

- **Auteur/institution :** David Goldberg / ACM Computing Surveys; Oracle
- **Année :** 1991
- **Type :** article
- **Niveau :** M1
- **Thème :** programmation — IEEE 754; rounding; relative error; exceptions; cancellation; numerical reproducibility
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** ACM/Oracle copyright; no explicit open redistribution licence identified (unclear)
- **Pourquoi cette ressource est utile :** La notice ACM est la référence bibliographique officielle; le second lien est une réédition HTML légalement consultable chez Oracle. Cette disponibilité en lecture ne prouve pas une licence de redistribution. Introduction conceptuelle aux arrondis IEEE 754, NaN, cancellation et comparaisons flottantes.
- **Sections prioritaires :** IEEE 754; rounding; relative error; exceptions; cancellation; numerical reproducibility
- **Démonstrations importantes :** preuves/démonstrations présentes
- **Exercices disponibles :** non
- **Code disponible :** non
- **Lien officiel :** [https://dl.acm.org/doi/10.1145/103162.103163](https://dl.acm.org/doi/10.1145/103162.103163)
- **Chemin local :** —

### Learning nonlinear operators via DeepONet based on the universal approximation theorem of operators

- **Auteur/institution :** Lu Lu; Pengzhan Jin; Guofei Pang; Zhongqiang Zhang; George Em Karniadakis / Massachusetts Institute of Technology; Brown University; Xiamen University
- **Année :** 2021
- **Type :** article
- **Niveau :** research
- **Thème :** scientific_machine_learning — DeepONet; operator learning; branch net; trunk net; universal approximation; généralisation
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Article fondateur de DeepONet, avec architecture branch/trunk, extension du théorème d'approximation des opérateurs et seize applications. Preprint auteur arXiv accessible, licence de redistribution non confirmée. Scores 5/5: comparaison indispensable entre résolution d'une instance PINN et apprentissage d'un opérateur.
- **Sections prioritaires :** DeepONet; operator learning; branch net; trunk net; universal approximation; généralisation
- **Démonstrations importantes :** preuves/démonstrations présentes
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/lululxvi/deepxde
- **Lien officiel :** [https://doi.org/10.1038/s42256-021-00302-5](https://doi.org/10.1038/s42256-021-00302-5)
- **Chemin local :** —

### Neural Operator: Learning Maps Between Function Spaces With Applications to PDEs

- **Auteur/institution :** Nikola Kovachki; Zongyi Li; Burigede Liu; Kamyar Azizzadenesheli; Kaushik Bhattacharya; Andrew Stuart; Anima Anandkumar / California Institute of Technology and collaborators
- **Année :** 2023
- **Type :** article
- **Niveau :** research
- **Thème :** scientific_machine_learning — neural operators; espaces de fonctions; invariance de discrétisation; approximation universelle; FNO
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** Creative Commons Attribution 4.0 International (verified)
- **Pourquoi cette ressource est utile :** Traitement approfondi des opérateurs entre espaces de Banach, théorème d'approximation, invariance de discrétisation et paramétrisations GNO/LNO/FNO. JMLR applique CC BY 4.0 via son accord de publication, licence vérifiée. Scores 5/5: référence théorique et computationnelle complète.
- **Sections prioritaires :** neural operators; espaces de fonctions; invariance de discrétisation; approximation universelle; FNO
- **Démonstrations importantes :** preuves/démonstrations présentes
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/neuraloperator/neuraloperator
- **Lien officiel :** [https://www.jmlr.org/papers/v24/21-1524.html](https://www.jmlr.org/papers/v24/21-1524.html)
- **Chemin local :** —

### Physics-Informed Neural Operator for Learning Partial Differential Equations

- **Auteur/institution :** Zongyi Li; Hongkai Zheng; Nikola Kovachki; David Jin; Haoxuan Chen; Burigede Liu; Kamyar Azizzadenesheli; Anima Anandkumar / California Institute of Technology and collaborators
- **Année :** 2021
- **Type :** article
- **Niveau :** research
- **Thème :** scientific_machine_learning — PINO; hybride données-physique; FNO; contraintes multi-résolution; zero-shot super-resolution
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** unclear (unclear)
- **Pourquoi cette ressource est utile :** Méthode hybride qui combine données grossières et contraintes PDE à résolution plus fine dans FNO; compare explicitement aux difficultés d'optimisation des PINNs sur systèmes multi-échelles. Licence arXiv non confirmée; le dépôt officiel a une licence séparée Apache-2.0. Scores 5/5: pont principal entre PINNs et opérateurs neuronaux.
- **Sections prioritaires :** PINO; hybride données-physique; FNO; contraintes multi-résolution; zero-shot super-resolution
- **Démonstrations importantes :** preuves/démonstrations présentes
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/neuraloperator/physics_informed
- **Lien officiel :** [https://arxiv.org/abs/2111.03794](https://arxiv.org/abs/2111.03794)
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
