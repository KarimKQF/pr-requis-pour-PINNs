# Statistiques et reproductibilité

## Plan expérimental

- Définir l’unité expérimentale : run, seed, événement, tuile, horizon ou station.
- Éviter la pseudo-réplication des pixels ou pas de temps corrélés.
- Préspécifier métrique principale, splits, seuils, exclusions et comparaisons.
- Conserver toutes les seeds, pas uniquement le meilleur checkpoint global.

## Analyses

- Moyenne, médiane, dispersion et intervalles bootstrap.
- Tests appariés lorsque les mêmes cas sont évalués par deux méthodes.
- Taille d’effet et intervalle avant p-value.
- Correction des comparaisons multiples.
- Pearson pour relations linéaires; Spearman pour monotonie/robustesse.
- Modèles mixtes lorsque événements, sites ou horizons créent une hiérarchie.
- Analyse temporelle et horizon critique avec intervalles.

## Reproductibilité informatique

Archiver commit, environnement, seeds, configuration YAML, matériel, logs, métriques par cas et commande exacte. Vérifier une reproduction depuis un clone neuf.

## Résultats négatifs

Rapporter les effondrements, sensibilités et régimes sans amélioration. Ne pas transformer une analyse exploratoire en hypothèse confirmatoire a posteriori.

## Validation

Un tableau final contient effet, incertitude, unité d’analyse, taille d’échantillon et correction éventuelle; les données brutes permettent de le régénérer.

