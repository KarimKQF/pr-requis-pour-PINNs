# Analyse numérique des EDP

## Objectifs

Construire des références discrètes fiables et distinguer consistance, stabilité et convergence.

## Blocs

- Différences finies : troncature, stencils et conditions limites.
- Von Neumann, CFL et Lax–Richtmyer pour les problèmes linéaires.
- Volumes finis : bilans, flux et conservation locale.
- Éléments finis : assemblage, quadrature et erreur énergétique.
- Méthodes spectrales : précision et limites pour les discontinuités.
- Solveurs implicites, systèmes linéaires et conditionnement.

## Expériences obligatoires

1. Convergence FTCS pour la chaleur sous et au-dessus de sa limite de stabilité.
2. Upwind contre centré pour l’advection : diffusion et dispersion.
3. Étude de grille avec au moins quatre résolutions.
4. Comparaison FD/FEM sur Poisson 1D.
5. Bilan de conservation d’un volume fini.

## Validation

Chaque solveur possède des tests de convergence, stabilité, conservation et conditions limites; les courbes log-log indiquent l’ordre observé.

