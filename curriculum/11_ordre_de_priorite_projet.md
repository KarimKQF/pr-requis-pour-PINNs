# Ordre de priorité pour le projet

## Phase A — Socle immédiat

1. Formulation faible de Poisson et chaleur.
2. H¹/H₀¹, Poincaré, Lax–Milgram et Céa.
3. Von Neumann, CFL et études de grille.
4. Solveurs chaleur et advection testés.
5. PINN standard reproductible avec pertes séparées.

**Sortie attendue :** benchmark chaleur/advection où solveur, PINN et solution analytique sont comparés sur la même grille.

## Phase B — Régimes difficiles

6. Burgers, caractéristiques, chocs et volumes finis.
7. Relation résidu–erreur et stabilité de l’opérateur.
8. Diagnostics de gradients et pondération multi-objectifs.
9. Extrapolation en temps long et causal training.

**Sortie attendue :** matrice d’expériences multi-seeds avec horizon critique, cartes résidu/erreur et analyse des gradients.

## Phase C — Inondations

10. Saint-Venant hyperbolique et topographie.
11. Well-balanced, positivité et fronts sec/mouillé.
12. Pluie, infiltration, Manning et données partielles.
13. PINN/weak PINN ou méthode hybride seulement après validation du solveur.

**Sortie attendue :** cas lake-at-rest, rupture de barrage et pluie–ruissellement avec tests automatiques.

## Phase D — Généralisation scientifique

14. Comparer PINN standard, formulation faible et décomposition de domaine.
15. Évaluer problèmes inverses ou neural operators si le besoin porte sur une famille de solutions.
16. Finaliser plan statistique, ablations et reproduction externe.

## Règle d’arrêt

Ne pas ajouter une méthode avancée tant que le diagnostic de la méthode précédente ne permet pas d’identifier si l’échec vient du problème, de la discrétisation, du sampling, de l’optimisation ou de l’évaluation.

