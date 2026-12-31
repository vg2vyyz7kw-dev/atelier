# Atelier : consignes pour les agents

Site personnel : une appli, quatre mini-applis (Sport, Veille, Dessin, Offres) et un accueil, le fil du jour. Ce fichier dit comment
travailler dans ce dépôt. Il est court exprès : le détail est dans le code et dans `JOURNAL.md`.

## Carte du dépôt

| Dossier | Rôle |
|---|---|
| `site/` | Le site (Astro, TypeScript strict, composants Preact) |
| `contenu/veille/` | Les notes de veille, un fichier Markdown par article |
| `contenu/dessin/` | Les semaines de défis de dessin, deux défis par semaine (règles dans `contenu/dessin/LISEZMOI.md`) |
| `pipeline/` | Scripts Python qui produisent et contrôlent le contenu |
| `ancien/fabrication/` | Fabrication de l'appli d'origine : accueil, Sport, Veille, Offres (un seul fichier HTML) |
| `site/public/index.html` | Le résultat de cette fabrication, servi à la racine du site. Ne pas éditer à la main |

## Structure du site (à respecter)

- **Une seule adresse** : `/atelier/`. L'accueil est le fil du jour (à lire, à faire, vingt minutes de dessin, offres).
- **Quatre mini-applis**, toujours dans cet ordre, en pastilles sous le titre : Sport, Apprendre (clé technique « veille »), Dessin, Offres.
- **La barre du bas appartient à la mini-appli ouverte** : « Accueil » à gauche, puis ses écrans (quatre au plus).
  Pas de sous-onglets en haut de page. Pas de barre du bas sur l'accueil.
- **Deux moteurs, une coque** : Sport, Offres et les listes d'Apprendre sont rendus par l'appli d'origine (`site/public/index.html`) ;
  Dessin et Apprendre (Ce matin, À lire, Biblio) par les pages Astro. La coque est commune : `site/src/lib/coque.json` (noms, icônes) et
  `site/src/styles/coque.css` (produite par `ancien/fabrication/mk_coque.py`). `ancien/fabrication/t37.py`
  vérifie que l'en-tête et les barres ont les mêmes mesures des deux côtés.
- **Dessin** a trois écrans : Défis (les quatre semaines à venir), Galerie (le dessin à côté de l'image modèle) et
  Réserve (images mises de côté par thème, sauvegarde). Les images du lecteur restent dans le navigateur (IndexedDB,
  `site/src/lib/photos.ts`) : jamais dans le dépôt.
- **Apprendre** (`site/src/pages/apprendre/`) lit les éditions JSON publiées par le dépôt training (`/training/veille/`) dans
  le navigateur : Ce matin (tri en version courte), À lire (pile, goûts de la semaine à copier), article (l'essentiel puis
  le texte entier, avis). L'état de lecture reste dans le navigateur (`atelier-lecture`). Le quiz a été abandonné.
- Les pages Astro `notes/`, `veille/…` et `bibliotheque/` préparent la reprise de Veille : elles sont construites
  mais aucun lien n'y mène tant que la Veille d'origine n'est pas remplacée. Ne pas les lier ailleurs.
- **Synchronisation** : `site/public/sync.js` (chargé avant tout) copie quelques clés du stockage local dans un dépôt
  GitHub privé du propriétaire. Une nouvelle donnée à synchroniser s'ajoute à la liste `CLES` de ce fichier. Le jeton
  n'est jamais écrit dans ce dépôt.
- Avant d'ajouter un écran : dire dans quelle mini-appli il va et quel écran il remplace si la barre est pleine.

## Commandes

Dans `site/` :

- `npm ci` : installer
- `npm run check` : vérifier les types
- `npm test` : essais unitaires
- `npm run build` : construire le site dans `site/dist/`
- `npm run verif` : tout ce qui précède, plus le contrôle de compatibilité avec le plus ancien Safari visé

À la racine : `python3 -m pytest -q pipeline/tests`

## Règles

1. **Tout doit passer avant de fusionner** : `npm run verif` et les essais Python.
2. **Navigateurs visés** : le téléphone de référence est en iOS 17 (mesuré). On vise Safari 15 au minimum ;
   `site/scripts/verifie-syntaxe.mjs` refuse les écritures plus récentes. Une page doit rester lisible sans JavaScript.
3. **Contenu** : une note = un fichier Markdown dont l'en-tête respecte `site/src/content.config.ts`
   (valeurs permises dans `site/src/lib/listes.ts`).
   Ne jamais affaiblir le schéma pour faire passer une note : corriger la note.
4. **Français** : noms de fichiers de contenu, textes affichés, commentaires et messages de commit sont en français.
5. **Commits** : sous l'identité `vg2vyyz7kw-dev <vg2vyyz7kw-dev@users.noreply.github.com>`. Aucune ligne
   « Co-authored-by », aucune mention d'un assistant ou d'un outil d'IA dans les messages de commit.
6. **Rien de personnel** dans le contenu : ni nom, ni adresse, ni employeur du propriétaire.
7. **Sources** : un lien cité dans une note a été réellement ouvert. Rien d'inventé.
8. **Journal** : chaque changement notable ajoute une entrée en tête de `JOURNAL.md` : ce qui change,
   pourquoi, et quel fichier lire pour comprendre.
9. **Habillage** : celui de l'appli d'origine fait référence (papier clair, cartes arrondies, titres en
   EB Garamond, taches d'aquarelle, barre d'onglets en bas, mode clair et sombre). Tout nouvel écran reprend
   les variables de `site/src/styles/base.css` et les taches de `site/src/lib/aquarelle.ts`. En cas de doute,
   comparer avec l'appli d'origine (`ancien/`) plutôt qu'inventer un style.
10. **Petits fichiers, une idée par fichier.** Toute fonction de `site/src/lib/` a un essai à côté d'elle.

## Ce qu'il ne faut pas faire

- Ajouter une dépendance sans le noter dans le journal avec sa raison.
- Éditer `site/public/index.html` à la main : il se refabrique (`cd ancien/fabrication && python3 b9.py`, puis copier
  `cap/index.html` et `cap/version.txt` dans `site/public/`), essais `t36.py` et `t37.py` à l'appui.
- Ajouter un lien de navigation hors de la coque, ou une cinquième mini-appli sans décision du propriétaire.
- Publier quoi que ce soit ailleurs que par la tâche « Publication » décrite dans `README.md`.
- Écrire à la main sur la branche `gh-pages` : elle est remplacée à chaque publication.
