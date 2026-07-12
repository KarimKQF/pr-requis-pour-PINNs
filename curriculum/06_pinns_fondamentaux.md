# PINNs fondamentaux

## Objectifs

Implémenter un PINN transparent, sans abstraction prématurée, puis vérifier chaque composant contre un solveur ou une solution analytique.

## Étapes

1. Réseau MLP, initialisation, activation et normalisation des coordonnées.
2. Autograd d’ordre 1 et 2; contrôle par différences finies.
3. Échantillonnage collocation/intérieur/frontière/initial.
4. Pertes séparées PDE, IC, BC et données.
5. Adam puis L-BFGS; critères d’arrêt et courbes de gradient.
6. Float32 contre float64; déterminisme et seeds.
7. Problème direct puis identification d’un paramètre inverse simple.

## Benchmarks

- EDO scalaire avec solution fermée.
- Poisson 1D.
- Chaleur 1D.
- Advection lisse avant extension aux régimes difficiles.

## Vérifications minimales

- Test unitaire des dérivées Autograd.
- Données IC/BC réellement incluses et correctement pondérées.
- Erreur sur une grille indépendante des points de collocation.
- Comparaison de trois seeds minimum; conservation des configurations.

## Critère de validation

Reproduire un benchmark depuis un environnement neuf et expliquer toute différence entre loss d’entraînement, résidu indépendant et erreur de solution.

