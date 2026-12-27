# Atelier

Site personnel : veille quotidienne, plan d'entraînement, défis de dessin.

## Démarrer

```
cd site
npm ci
npm run dev        # le site en local, rechargé à chaque modification
npm run verif      # types, essais, construction, compatibilité vieux Safari
```

```
python3 -m pytest -q pipeline/tests
```

## Organisation

- `site/` : le site (Astro, TypeScript, Preact).
- `contenu/veille/AAAA/MM/` : une note Markdown par article.
- `pipeline/` : scripts Python autour du contenu.
- `ancien/fabrication/` : fabrication de l'appli d'origine (accueil, Sport, Veille, Offres), servie à la racine depuis `site/public/index.html`.
- `AGENTS.md` : consignes pour les agents qui travaillent ici.
- `JOURNAL.md` : ce qui change et pourquoi.

## Écrire une note

Un fichier `contenu/veille/2026/12/2026-12-27-titre-court.md` :

```
---
titre: "Le titre"
date: "2026-12-27"
rubrique: "metier"
theme: "batiment"
a_retenir: "Une phrase."
sources: [{"titre": "Nom de la source", "url": "https://…"}]
---

Le texte, en Markdown.
```

Les valeurs permises pour `rubrique` et `theme` sont dans `site/src/lib/listes.ts`.

## Adresse et mise en ligne

Le site est servi par GitHub Pages à l'adresse `/atelier/`, depuis la branche `gh-pages`.

- À chaque changement sur `main`, la tâche « Publication » vérifie, construit et envoie les pages.
- Chaque matin, la tâche « Veille du jour » convertit les articles du jour puis lance la publication.

Le site se construit pour une adresse donnée avec la variable `BASE_PATH` :

```
BASE_PATH=/atelier/ npm run build
```
