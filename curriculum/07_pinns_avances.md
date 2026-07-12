# PINNs avancés

## Méthodes à étudier

- Formulations faibles, variational PINNs et VPINNs.
- cPINNs/XPINNs et décomposition de domaine.
- Échantillonnage adaptatif et residual adaptive refinement.
- Fourier features, SIREN et représentations hautes fréquences.
- Contraintes fortes par transformation de sortie.
- PINNs inverses et bayésiens.
- DeepONet, FNO et neural operators.
- Couplages solveur–réseau et correction de modèle.

## Protocole de comparaison

1. Garder équation, domaine, données, budget d’évaluations et métriques identiques.
2. Préciser ce qui change réellement : espace test, architecture, sampling ou optimisation.
3. Comparer à un PINN standard réglé honnêtement.
4. Utiliser une grille d’évaluation indépendante et plusieurs seeds.
5. Mesurer coût, mémoire, robustesse et non seulement la meilleure erreur.

## Expériences recommandées

- VPINN contre formulation forte sur Poisson.
- XPINN sur advection à domaines temporels.
- Fourier features sur une solution oscillante.
- Hard constraints contre pénalités IC/BC.
- FNO/DeepONet seulement après clarification du jeu d’opérateurs appris.

## Validation

Une matrice d’ablation doit attribuer l’amélioration à un mécanisme identifiable et rapporter aussi les échecs.

