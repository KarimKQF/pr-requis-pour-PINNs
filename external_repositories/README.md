# Dépôts externes

Le fichier `repositories.json` référence les dépôts officiels utiles sans copier leur contenu dans ce dépôt. Pour GitHub, la branche par défaut, la licence déclarée et le commit consulté sont récupérés avec l'API authentifiée. Les clones facultatifs doivent être placés dans `local_library/code_archives/` avec `git clone --depth 1`, puis leur commit exact doit être enregistré.

Les pages de projet non GitHub (CRAN ou forge institutionnelle) sont conservées comme liens sans commande de clonage inventée. Leur méthode d'installation ou de récupération doit être vérifiée sur la page officielle.
