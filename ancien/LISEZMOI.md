# Ancienne appli (archive)

Ce dossier garde le code qui fabrique l'appli d'origine, celle servie à l'adresse `/training/`.
Il n'est plus modifié : il sert de référence pendant la réécriture, écran par écran.

## Comment elle est fabriquée

L'appli est un seul fichier HTML, construit par une suite de retouches appliquées dans l'ordre :

```
cd ancien/fabrication
python3 b9.py        # applique p10.py … p34.py, puis assemble ../../cap/index.html avec esbuild
```

- `shell7.html`, `plan7.js`, `draw7.js` : la base.
- `p10.py` à `p34.py` : les retouches successives (veille, lecteur de séance, thème, offres, bibliothèque, dessin).
- `player23.js`, `theme23.css`, `plate27.js`, `add14.js`, `dessin34.js` : morceaux insérés par les retouches.
- `t*.py`, `sw9.py`, `monkey.py`, `audit26.py`, `shots5.py` : essais automatiques dans un navigateur piloté.

La construction suppose `npx esbuild` et un dossier `../../cap/` pour le résultat.
