# Bibliothèque de macroéconomie

Site : <https://kebhic.github.io/macro/>

Hicham Kebieche, Université Abderrahmane Mira de Béjaïa.

Le programme compte 39 volumes, de la licence au doctorat, rangés par horizon (court, moyen, long terme). Le site propose déjà huit modèles à manipuler, leurs codes R et Python, une chronologie et une bibliographie contrôlée.

## Organisation

| Dossier | Contenu |
|---|---|
| `donnees/` | ce qui décrit la collection : volumes, modèles, références, nouveautés. **C'est ici que l'on modifie.** |
| `codes/` | un fichier R et un fichier Python par modèle |
| `assets/` | style, scripts, polices et MathJax, tous hébergés ici |
| `outils/construire.py` | fabrique toutes les pages |
| `*.html`, `volumes/`, `modeles/`, `references.bib` | pages **générées** : ne pas les modifier à la main |

## Mettre à jour

1. Modifier un fichier de `donnees/` ou de `codes/`, et ajouter une ligne en tête de `donnees/journal.yml`.
2. Lancer `python outils/construire.py`. Si un code a changé : `python outils/construire.py --codes` (il faut Rscript et NumPy).
3. Envoyer sur `main` : GitHub Pages publie la racine du dépôt.

Un volume change d'état avec `etat: redaction` puis `etat: ligne` dans `donnees/volumes.yml`.

## Règles

- Une référence entre dans `donnees/references.yml` après contrôle de sa notice.
- Les nombres des exemples sont fictifs, sauf mention d'une source.
- Problème, équations et calcul à la main d'abord ; le code vient en dernier.
