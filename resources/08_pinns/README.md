# Physics-Informed Neural Networks

26 ressources sélectionnées depuis le catalogue canonique.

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

### Conservative_PINNs official implementation

- **Auteur/institution :** Ameya D. Jagtap; Ehsan Kharazmi; George Em Karniadakis / Brown University
- **Année :** 2020
- **Type :** code_repository
- **Niveau :** M2
- **Thème :** pinns — cPINN; conservation du flux; décomposition spatiale; Burgers; Euler compressible
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** MIT License (verified)
- **Pourquoi cette ressource est utile :** Dépôt officiel du cPINN qui impose continuité du flux et moyenne de solution aux interfaces; contient un exemple Burgers à quatre sous-domaines et les références primaires. Licence MIT vérifiée. Scores 5/5: code auteur ciblé sur lois de conservation et parallélisation.
- **Sections prioritaires :** cPINN; conservation du flux; décomposition spatiale; Burgers; Euler compressible
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/AmeyaJagtap/Conservative_PINNs
- **Lien officiel :** [https://github.com/AmeyaJagtap/Conservative_PINNs](https://github.com/AmeyaJagtap/Conservative_PINNs)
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

### DeepXDE official repository

- **Auteur/institution :** Lu Lu and DeepXDE contributors / DeepXDE project; originally Brown University
- **Année :** 2019
- **Type :** code_repository
- **Niveau :** M1
- **Thème :** pinns — PINNs multi-backend; DeepONet; sampling; précision float; conditions dures; exemples
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** GNU Lesser General Public License v2.1 (verified)
- **Pourquoi cette ressource est utile :** Implémentation officielle maintenue avec PyTorch, TensorFlow, JAX et Paddle, exemples directs/inverses et stratégies de sampling. La page GitHub identifie explicitement LGPL-2.1. Scores 5/5: code de référence, documentation et couverture expérimentale exceptionnellement larges.
- **Sections prioritaires :** PINNs multi-backend; DeepONet; sampling; précision float; conditions dures; exemples
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/lululxvi/deepxde
- **Lien officiel :** [https://github.com/lululxvi/deepxde](https://github.com/lululxvi/deepxde)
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

### PINNs: Physics Informed Deep Learning official code

- **Auteur/institution :** Maziar Raissi and contributors / Brown University
- **Année :** 2018
- **Type :** code_repository
- **Niveau :** M1
- **Thème :** pinns — reproduction; Burgers; Allen-Cahn; Navier-Stokes; identification de paramètres
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** MIT License (verified)
- **Pourquoi cette ressource est utile :** Dépôt officiel des auteurs, utile pour relier les équations des articles aux implémentations TensorFlow historiques et aux données de benchmark. Licence MIT explicitement vérifiée dans LICENSE. Scores 5/5: provenance auteur et valeur de reproduction, malgré une pile logicielle ancienne.
- **Sections prioritaires :** reproduction; Burgers; Allen-Cahn; Navier-Stokes; identification de paramètres
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/maziarraissi/PINNs
- **Lien officiel :** [https://github.com/maziarraissi/PINNs](https://github.com/maziarraissi/PINNs)
- **Chemin local :** —

### XPINNs: Extended Physics-Informed Neural Networks official implementation

- **Auteur/institution :** Ameya D. Jagtap; George Em Karniadakis / Brown University
- **Année :** 2020
- **Type :** code_repository
- **Niveau :** M2
- **Thème :** pinns — XPINN; space-time domain decomposition; interfaces; géométries complexes; parallélisation
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** MIT License (verified)
- **Pourquoi cette ressource est utile :** Dépôt officiel de XPINN, généralisation de la décomposition à l'espace-temps et aux PDE non conservatrices, avec réseaux et hyperparamètres locaux. Licence MIT vérifiée. Scores 5/5: implémentation primaire utile pour temps long, domaines complexes et parallélisation.
- **Sections prioritaires :** XPINN; space-time domain decomposition; interfaces; géométries complexes; parallélisation
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** non
- **Code disponible :** https://github.com/AmeyaJagtap/XPINNs
- **Lien officiel :** [https://github.com/AmeyaJagtap/XPINNs](https://github.com/AmeyaJagtap/XPINNs)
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

### Machine Learning for Engineers: Introduction to Physics-Informed, Explainable Learning Methods for AI in Engineering Applications

- **Auteur/institution :** Marcus J. Neuer / innoRIID; Springer Berlin Heidelberg
- **Année :** 2025
- **Type :** book
- **Niveau :** M1
- **Thème :** pinns — physics-informed learning; engineering applications; uncertainty; explainability; Python
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** The Editor(s) (if applicable) and The Author(s), under exclusive license to Springer-Verlag GmbH, DE, part of Springer Nature 2025 (verified)
- **Pourquoi cette ressource est utile :** Le chapitre Physics-Informed Learning couvre les pages 173-208; l'éditeur annonce des programmes Python entièrement exécutés, exercices et solutions. ISBN numérique 978-3-662-69995-9. Accès intégral par achat ou institution uniquement; copyright exclusif Springer explicitement affiché. Qualité 4/5 et pertinence 4/5: ressource pratique d'ingénierie, complémentaire aux articles primaires.
- **Sections prioritaires :** physics-informed learning; engineering applications; uncertainty; explainability; Python
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** oui
- **Code disponible :** oui
- **Lien officiel :** [https://doi.org/10.1007/978-3-662-69995-9](https://doi.org/10.1007/978-3-662-69995-9)
- **Chemin local :** —

### Physics-Informed Machine Learning (Chapter 14 of Data-Driven Science and Engineering, 2nd edition)

- **Auteur/institution :** Steven L. Brunton; J. Nathan Kutz / University of Washington; Cambridge University Press
- **Année :** 2022
- **Type :** book
- **Niveau :** M1
- **Thème :** pinns — physics-informed machine learning; system identification; reduced-order modelling; data-driven dynamics
- **Langue :** en
- **Statut :** lien seulement
- **Licence :** © Steven L. Brunton and J. Nathan Kutz 2019, 2022; publication in copyright, Cambridge University Press & Assessment (verified)
- **Pourquoi cette ressource est utile :** Chapitre pédagogique qui replace les PINNs dans l'identification de systèmes, la réduction de modèles et les méthodes data-driven; pont utile vers DeepONet et FNO. Le livre complet compte 614 pages et annonce exercices ainsi que code Python/MATLAB, mais aucun téléchargement direct de ce chapitre n'est autorisé dans le catalogue. DOI du livre numérique: 10.1017/9781009089517. Qualité 5/5; pertinence 4/5 car il s'agit d'une synthèse pédagogique, non d'une source primaire PINN.
- **Sections prioritaires :** physics-informed machine learning; system identification; reduced-order modelling; data-driven dynamics
- **Démonstrations importantes :** non signalées
- **Exercices disponibles :** oui
- **Code disponible :** oui
- **Lien officiel :** [https://www.cambridge.org/highereducation/books/data-driven-science-and-engineering/6F9A730B7A9A9F43F68CF21A24BEC339/physics-informed-machine-learning/2F54B4BC99066DB8D2EB76126EE3E5D8](https://www.cambridge.org/highereducation/books/data-driven-science-and-engineering/6F9A730B7A9A9F43F68CF21A24BEC339/physics-informed-machine-learning/2F54B4BC99066DB8D2EB76126EE3E5D8)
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
