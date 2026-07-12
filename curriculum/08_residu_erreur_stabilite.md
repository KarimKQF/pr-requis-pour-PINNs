# Résidu, erreur et stabilité

## Question centrale

Un résidu faible est-il suffisant pour garantir une solution précise ? La réponse dépend de la norme, des conditions initiales/limites, de la stabilité de l’opérateur, de la régularité et de la qualité d’intégration du résidu.

## Cadre d’analyse

Décomposer l’erreur finale en contributions : approximation, optimisation, sampling/quadrature, dérivation numérique, données IC/BC et stabilité du problème. Ne pas interpréter une corrélation résidu–erreur comme une borne.

## Expériences

1. Calculer résidu sur une grille indépendante plus dense que la collocation.
2. Rapporter normes L¹, L², L∞ et, lorsque pertinent, H¹ ou une norme duale.
3. Séparer PDE, IC et BC.
4. Produire des cartes spatio-temporelles résidu/erreur.
5. Estimer un horizon critique où l’erreur dépasse un seuil préspécifié.
6. Tester des perturbations ayant un faible résidu mais une erreur amplifiée.

## Gradients

Journaliser norme, variance et cosinus entre gradients des différentes pertes. Comparer pondération fixe, normalisation par norme, méthodes multi-objectifs et curriculum temporel.

## Démonstrations

- Estimation d’énergie reliant forcing/résidu à l’erreur pour une EDP stable.
- Exemple mal conditionné où une petite perturbation produit une grande erreur.
- Influence d’une erreur initiale sur une extrapolation temporelle.

## Validation

Le rapport énonce précisément les hypothèses nécessaires à chaque conclusion et distingue constat empirique, borne théorique et conjecture.

