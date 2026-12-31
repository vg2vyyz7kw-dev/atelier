# Appli d'origine : accueil, Sport, Veille, Offres

Ce dossier fabrique l'appli d'origine, un seul fichier HTML servi à la racine du site (`/atelier/`).
Elle rend l'accueil (le fil du jour) et trois des quatre mini-applis ; Dessin est rendu par les pages Astro de `site/`.
Les deux partagent la même coque : `site/src/lib/coque.json` et `site/src/styles/coque.css`.

## Fabrication

```
cd ancien/fabrication
python3 mk_coque.py   # seulement si coque.json ou la coque ont changé : réécrit site/src/styles/coque.css
python3 b9.py         # applique p10.py … p49.py, puis assemble ../../cap/index.html avec esbuild
cp ../../cap/index.html ../../cap/version.txt ../../site/public/
```

- `shell7.html`, `plan7.js`, `draw7.js` : la base.
- `p10.py` à `p36.py` : les retouches successives. `p36.py` pose la coque : mini-applis en pastilles,
  barre du bas par mini-appli, accueil « fil du jour », lecture de la veille dans `/training/veille/`.
- `p37.py` : références « pour aller plus loin » (champ `rf`), listes (livres, films, séries), notes personnelles,
  parcours de leçons lus dans `/training/veille/parcours.json`. Essai : `t39.py` (listes en mosaïque, fiche, ajout par recherche, parcours en séries).
- `t*.py`, `sw9.py`, `monkey.py` : essais dans un navigateur piloté. `t36.py` couvre la navigation,
  `t37.py` le site entier (liens croisés avec Dessin, mesures identiques de la coque).

La construction suppose `npx esbuild` et un dossier `../../cap/` pour le résultat.
Les données de veille (`veille/*.json`) restent écrites chaque matin dans le dépôt `training`.
