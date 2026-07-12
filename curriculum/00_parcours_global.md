# Parcours global

## Finalité

Le parcours vise une compétence opérationnelle et scientifique : être capable de dériver une EDP, construire un solveur de référence, entraîner un PINN, diagnostiquer l’écart entre résidu et erreur, puis défendre un protocole expérimental reproductible pour les équations de Saint-Venant et les inondations.

Les durées sont indicatives pour 8 à 10 heures de travail hebdomadaire. Une étape n’est validée que lorsque le calcul analytique, l’expérience numérique et l’explication écrite convergent.

## Niveau 1 — Essentiel avant les premières expériences (8 à 10 semaines)

### 1. Taylor, dérivées et calcul vectoriel

- **Objectifs :** développer Taylor à l’ordre 2, manipuler gradient/Jacobienne/Hessienne et intégrer par parties.
- **Prérequis :** calcul différentiel de licence.
- **Ressources principales :** entrées essentielles des index Mathématiques et Cours.
- **Ressources secondaires :** exercices de calcul variationnel et identités de Green.
- **Démonstrations :** reste de Taylor; Cauchy–Schwarz; première identité de Green.
- **Exercices :** dériver les résidus chaleur, advection et Burgers; vérifier les dimensions.
- **Code :** comparer dérivées finies et Autograd sur des fonctions tests.
- **Validation :** erreur observée d’ordre attendu et note expliquant chaque terme.

### 2. EDO et intégration temporelle

- **Objectifs :** problème de Cauchy, Lipschitz, Euler/RK, erreur locale-globale, stabilité et raideur.
- **Prérequis :** étape 1.
- **Démonstrations :** Grönwall discret; convergence d’Euler; région de stabilité d’Euler explicite.
- **Exercices :** équation test et système raide.
- **Code :** Euler explicite/implicite, RK4 et solveur SciPy avec étude de pas.
- **Validation :** graphe log-log de convergence et diagnostic argumenté de stabilité.

### 3. Chaleur et advection par différences finies

- **Objectifs :** classification, conditions initiales/limites, consistance, Von Neumann et CFL.
- **Prérequis :** étapes 1–2.
- **Démonstrations :** facteur d’amplification FTCS; CFL de l’upwind; principe du maximum discret.
- **Exercices :** chaleur 1D et transport d’un créneau.
- **Code :** solveurs de référence avec raffinement en maillage.
- **Validation :** ordre de convergence, bilan diffusion/dispersion et test de stabilité au-delà de CFL.

### 4. PINN standard

- **Objectifs :** Autograd, collocation, pertes PDE/IC/BC, Adam puis L-BFGS, normalisation et précision.
- **Prérequis :** étapes 1–3.
- **Démonstrations :** chaîne de dérivation Autograd; distinction erreur d’optimisation/approximation/discrétisation.
- **Exercices :** PINN ODE puis chaleur 1D.
- **Code :** reproduire avec seeds multiples et float32/float64.
- **Validation :** comparaison au solveur de référence, courbes séparées PDE/IC/BC et configuration archivée.

## Niveau 2 — Comprendre scientifiquement les résultats (10 à 12 semaines)

### 5. Formulations faibles et espaces de Sobolev

- **Objectifs :** dérivées faibles, H¹/H₀¹, trace, Poincaré, Lax–Milgram et Céa.
- **Prérequis :** niveau 1.
- **Démonstrations :** formulation faible de Poisson; coercivité; estimation de Céa.
- **Exercices :** espaces tests pour Dirichlet/Neumann; estimation d’énergie de la chaleur.
- **Code :** mini-éléments finis 1D comparés aux différences finies.
- **Validation :** preuve complète annotée et convergence énergétique observée.

### 6. Burgers et lois de conservation

- **Objectifs :** caractéristiques, Riemann, Rankine–Hugoniot, entropie, flux numériques et TVD.
- **Prérequis :** étapes 2–5.
- **Démonstrations :** vitesse d’un choc; solution de raréfaction; condition d’entropie.
- **Code :** Godunov/Rusanov pour Burgers, comparaison visqueux/inviscide.
- **Validation :** conservation de masse, étude de grille et choc correctement propagé.

### 7. Résidu, erreur et stabilité des PINNs

- **Objectifs :** comprendre pourquoi un faible résidu ponctuel peut coexister avec une grande erreur de solution.
- **Prérequis :** étapes 4–6.
- **Démonstrations :** estimation résiduelle conditionnée par la stabilité de l’opérateur; rôle des erreurs IC/BC.
- **Exercices :** construire un contre-exemple numérique et séparer les sources d’erreur.
- **Code :** cartes résidu/erreur, normes L²/H¹ et corrélations par horizon.
- **Validation :** rapport causal, pas seulement une corrélation globale.

### 8. Gradients multi-objectifs et temps long

- **Objectifs :** imbalance/conflict, pondération adaptative, NTK, biais spectral, causal training et curriculum temporel.
- **Prérequis :** étape 7.
- **Code :** journaliser normes et cosinus des gradients par terme; comparer pondérations fixes/adaptatives.
- **Validation :** protocole multi-seeds montrant où et quand chaque méthode aide ou échoue.

## Niveau 3 — Approfondissement (8 à 12 semaines)

### 9. Weak/variational PINNs et décomposition de domaine

- **Objectifs :** VPINNs, cPINNs, XPINNs, contraintes fortes, sampling adaptatif et Fourier features.
- **Validation :** une comparaison contrôlée à budget de calcul comparable sur advection ou Burgers.

### 10. Semi-groupes, opérateurs et problèmes inverses

- **Objectifs :** générateurs, stabilité continue, DeepONet/FNO, PINNs inverses et incertitude.
- **Validation :** identifier clairement ce qui est appris : solution unique, opérateur ou paramètre.

### 11. Saint-Venant et inondations

- **Objectifs :** hyperbolicité, topographie, well-balanced, positivité, fronts sec/mouillé, pluie/infiltration/Manning et assimilation.
- **Code :** solveur volumes finis avec lake-at-rest puis cas de rupture de barrage.
- **Validation :** conservation, positivité et équilibre hydrostatique testés automatiquement avant tout PINN.

### 12. Étude finale reproductible

- **Objectifs :** protocole préspécifié, multi-seeds, intervalles, tests appariés, tailles d’effet et résultats négatifs.
- **Livrable :** dépôt exécutable, rapport, tableaux, figures, environnements et limites.
- **Validation :** une tierce personne peut reproduire le résultat principal sans information orale.

## Règles de progression

1. Ne pas entraîner un PINN sur une équation sans solveur de référence ou solution analytique vérifiée.
2. Ne pas conclure depuis une seule seed ou le meilleur run.
3. Toujours séparer résidus PDE, IC et BC, puis les relier à des normes d’erreur adaptées.
4. Pour les régimes hyperboliques, tester conservation, entropie, chocs et CFL avant l’apprentissage.
5. Archiver configurations, versions, seeds et métriques brutes.

