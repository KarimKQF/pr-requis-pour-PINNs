# EDO et méthodes temporelles

## Objectifs

Relier existence/unicité, stabilité continue et stabilité numérique. Savoir choisir un intégrateur temporel de référence avant de juger une prédiction PINN.

## Notions

- Problème de Cauchy, condition de Lipschitz et Picard–Lindelöf.
- Euler explicite/implicite, RK2/RK4, méthodes adaptatives.
- Consistance, erreur locale et globale.
- Stabilité absolue via y′=λy et A-stabilité.
- Raideur et coût des solveurs implicites.

## Exercices et code

1. Prouver l’unicité avec Grönwall.
2. Établir l’ordre global d’Euler explicite.
3. Tracer les régions de stabilité d’Euler et RK4.
4. Comparer Euler, RK4 et `scipy.integrate.solve_ivp` sur un problème non raide puis raide.
5. Mesurer erreur, appels de fonction et temps de calcul.

## Validation

Un rapport de convergence avec solution analytique et un diagnostic justifié du caractère raide.

