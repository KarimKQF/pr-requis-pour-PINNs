# Saint-Venant et modélisation des inondations

## Fondations

- Dériver les shallow-water equations par intégration verticale.
- Identifier masse, quantité de mouvement, pression hydrostatique et source topographique.
- Étudier nombre de Froude, valeurs propres et régimes sub/supercritiques.
- Relier Manning, pluie, infiltration et échanges avec le sol aux unités physiques.

## Solveur de référence avant PINN

1. Volume fini conservatif avec flux Rusanov ou HLL.
2. Reconstruction hydrostatique ou méthode well-balanced.
3. Préservation exacte de `lake at rest`.
4. Positivité de la hauteur d’eau.
5. Traitement contrôlé des fronts sec/mouillé.
6. Études de grille, conservation et rupture de barrage.

## Étapes d’apprentissage

- Cas 1D horizontal sans pluie.
- Topographie lisse et état au repos.
- Rupture de barrage avec front mouillé/sec.
- Pluie–ruissellement et friction.
- Données partielles, assimilation et inversion de paramètres.
- Extension 2D et comparaison aux observations/télédétection.

## PINNs et contraintes physiques

Évaluer séparément masse, quantité de mouvement, positivité, équilibre, topographie et conditions aux limites. Un bon score de segmentation d’inondation ne prouve pas le respect des équations hydrodynamiques.

## Validation

Le système doit passer les tests lake-at-rest, positivité, conservation et convergence avant toute interprétation scientifique d’un PINN ou d’une contrainte DEM.

