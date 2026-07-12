# Chaleur, advection et Burgers

## Progression physique et numérique

### Chaleur

Étudier diffusion, principe du maximum, énergie décroissante et lissage. Comparer solution analytique, Crank–Nicolson et PINN.

### Advection

Étudier caractéristiques, conservation de profils, CFL, diffusion/dispersion numériques et difficulté des hautes fréquences pour les PINNs.

### Burgers visqueuse puis inviscide

Relier non-linéarité, formation de gradients, viscosité, chocs, raréfactions et solutions entropiques. Utiliser un solveur volume fini comme référence en régime discontinu.

## Démonstrations

- Estimation d’énergie de la chaleur.
- Solution par caractéristiques de l’advection.
- Temps de formation d’un choc pour Burgers.
- Rankine–Hugoniot et éventail de raréfaction.

## Code à reproduire

- Chaleur : explicite et implicite.
- Advection : upwind, Lax–Friedrichs et schéma centré contrôlé.
- Burgers : Rusanov/Godunov, viscosité variable et étude de grille.

## Validation

Le diagnostic distingue erreur de phase, amplitude, diffusion, position de choc et violation de conservation.

