# Journal

Les changements, du plus récent au plus ancien. Chaque entrée dit ce qui change, pourquoi,
et quel fichier lire pour comprendre.

## 1er janvier, parcours
- Les parcours de leçons reviennent dans le nouvel Apprendre : une carte « Tes parcours » en haut de Ce matin (parcours en cours, prochaine leçon) et une page `/apprendre/parcours/` (tous les parcours, avancement, leçons parues ouvrables, leçons à venir datées). Fichiers : `site/src/components/apprendre/Parcours.tsx`, `chargeParcours` dans `site/src/lib/editions.ts`.

## 1er janvier, Ce matin par rubriques
- Ce matin range l'édition en quatre rubriques titrées (Actualités, Métier, À lire au calme, En bref), avec pour chacune son avancement et sa durée, une couleur de liseré, et des pastilles pour n'afficher qu'une rubrique. Chaque carte porte une étiquette précise (France, Retour terrain, Expression…). Fichiers : `sectionDe`, `etiquette`, `parSection` dans `site/src/lib/apprendre.ts`, `site/src/components/apprendre/CeMatin.tsx`.

## 1er janvier
- Correctif : la bibliothèque s'affichait en colonnes écrasées. La classe `.bt` des nouveaux boutons (Dessin, Apprendre) écrasait celle des étagères ; les boutons s'appellent maintenant `.bo`. Dans l'ancienne appli, la barre d'Apprendre (écran Listes) utilisait des liens sans style : ce sont de nouveau de vrais boutons (`ancien/fabrication/p48.py`).

## 31 décembre, synchronisation
- Synchronisation automatique entre appareils (`site/public/sync.js`, réglage sur la page `/atelier/synchro/`). Le suivi sportif et les listes (`cap-oleron-1`), la lecture (`atelier-lecture`) et les défis faits (`atelier-dessin`) sont copiés dans un fichier `etat.json` d'un dépôt GitHub privé, avec un jeton à portée limitée que le propriétaire crée et saisit lui-même sur chaque appareil. Au chargement et au retour sur l'appli, la copie la plus récente gagne ; chaque modification est envoyée 1,5 s après. Les images de Dessin ne sont pas encore synchronisées. Le script est chargé avant l'appli d'origine (`ancien/fabrication/p49.py`) et dans la coque Astro.

## 31 décembre, après-midi
- Apprendre passe dans Astro (étape 1) : Ce matin (chaque article en version courte, tri « Lire », « Plus tard », « Pas pour moi »), À lire (à reprendre, mis de côté, pas encore trié, goûts de la semaine à copier pour le menu du dimanche) et la page article (l'essentiel en 30 secondes, le texte entier avec ses schémas, l'avis « Intéressant » ou « Bof », la reprise là où on s'était arrêté). Fichiers : `site/src/lib/apprendre.ts`, `site/src/lib/editions.ts`, `site/src/components/apprendre/`.
- La pastille Apprendre et la barre de l'ancienne appli mènent aux nouvelles pages ; l'ancienne édition et le quiz redirigent vers Ce matin. Les listes et les parcours restent dans l'ancienne appli pour l'instant (`ancien/fabrication/p48.py`). Les anciens essais de l'édition (t18, t20, t30) ne s'appliquent plus.

## 31 décembre, début d'après-midi
- Sport : quand une séance est déplacée, ce qui l'accompagne part avec elle (étirements jambes et renfo jambes avec une course ; étirements et force dévers avec un bloc), s'il ne reste pas de séance de même nature le jour de départ. Après un déplacement, une séance hors plan ou une journée « pas fait », le type du jour est recalculé d'après ce qui reste : le menu, les recettes du jour et le conseil de sommeil suivent. Fichier : `ancien/fabrication/p47.py`.

## 31 décembre, midi
- Dessin refait : deux défis par semaine sans image, les quatre semaines à venir (`contenu/dessin/semaines/`, collection `semaines`). Le lecteur ajoute son image modèle depuis sa photothèque (trouvée sur Pinterest), le jour même ou à l'avance, ainsi que la photo de son dessin. Les images restent sur le téléphone (IndexedDB, `site/src/lib/photos.ts`), avec une sauvegarde exportable.
- Trois écrans : Défis, Galerie, Réserve (`site/src/pages/dessin/`, composants `site/src/components/dessin/`). Icônes de thème sur tache d'aquarelle (`site/src/lib/themesDessin.ts`). Anciennes pages Mur, Parcours, Séries, leçons retirées ; page d'essai des images retirée.
- L'accueil reçoit les défis de la semaine par `dessin/fil.json`, avec le pictogramme du thème en vignette (`dessin/icone/<thème>.svg`).
- Veille allégée : actualités 3 + notion data, fond sans zoom ni concept, une seule note métier ; menu du dimanche étendu à toutes les rubriques.

## 31 décembre, fin de matinée
- Dessin : page d'essai `site/public/essai-dessin/` (refaite à 11 h : six thèmes, paysages, aquarelle, corps, portraits, architecture, objets, avec des photos d'Openverse et de Commons) (adresse /atelier/essai-dessin/, aucun lien depuis l'appli). Même mise en page « galerie » avec six familles d'images libres : aquarelles de maîtres, carnets et croquis, estampes japonaises, planches naturalistes, photos de lieux, photographies anciennes. Les images arrivent en direct des API de l'Art Institute of Chicago, du Metropolitan Museum et de Wikimedia Commons, filtrées sur le domaine public ou les licences libres. Sert à choisir le type d'images avant de refaire Dessin ; à supprimer ensuite.

## 27 décembre 2026, 21 h : listes en mosaïque, parcours en séries

**Ce qui change**

- Listes : un mur de couvertures sur trois colonnes, l'œuvre en cours en grande tuile, deux lignes de filtres
  (type, puis envies / en cours / finis), tri et regroupement par année. Toucher une couverture ouvre un aperçu ;
  la fiche porte le statut, « recommandé par » et les notes.
- Ajout par recherche : livres sur Open Library, films et séries sur Wikipédia (image seulement si le fichier est
  sur Wikimedia Commons). Sans image, la couverture est dessinée : couleur, titre, auteur.
- Parcours : une page par parcours (bandeau, avancement, leçons), ouverte depuis l'accueil et la Biblio.

**Pourquoi**

- La liste en cartes saccadait : chaque couverture reçue redessinait toute la page. Désormais une image se pose
  seule dans sa tuile, en fondu, et la couverture dessinée tient la place en attendant.

**À lire** : `ancien/fabrication/p45.py`, essai `t39.py` (réponses réseau simulées).

## 27 décembre 2026, soir : exos, cuisine, piste Argent

**Ce qui change**

- Exos : deux familles d'enchaînements guidés. « Mobilité en mouvement » (réveil, hanches, épaules du grimpeur,
  le soir) et « Séances toutes prêtes » (gainage express, dos tranquille, pieds et genoux du coureur, haut du corps
  à l'élastique, sans matériel). Elles réutilisent les exercices dessinés existants.
- Cuisine : écran dans la barre de Sport (à la place de Guide, qui passe dans les onglets du Plan), carte
  « À table » sur l'accueil, 23 recettes.
- Veille : piste « Argent » dans les parcours, un mardi sur deux à partir du 5 janvier (10 leçons).

**Après ça : gel des nouveautés**, sauf le suivi de consommation électrique, prévu avec le Raspberry Pi.

## 27 décembre 2026, nuit : apprendre dans l'ordre, noter, garder des références

**Ce qui change**

- Veille : l'écran « Gardés » devient « Listes » (livres, films, séries, podcasts, articles gardés, notes).
- Chaque grand format, zoom ou leçon peut porter des références « pour aller plus loin » (champ `rf`),
  qu'un bouton ajoute aux listes. Chaque article a une zone « Ma note ».
- Parcours de leçons : deux pistes, « Dehors » le mercredi et « Corps » le samedi, une leçon par semaine.
  Le programme est dans le dépôt `training` (`veille/parcours.json`) ; la Biblio l'affiche en tête avec l'avancement.
- L'édition du jour est allégée (métier : 3 textes ; langue : 2 expressions et 1 mot ; 1 concept ; effet waw court).

**Pourquoi**

- Le but de l'appli est de comprendre, de structurer ce qu'on apprend, de le retenir et de se tester.
  Un savoir stable (le corps, l'océan, la montagne) s'apprend en leçons ordonnées, pas au fil de l'actualité.

**À lire pour comprendre**

- `ancien/fabrication/p37.py` : listes, notes, références, parcours.
- Les consignes des tâches du matin décrivent le format d'une leçon (intertitres, champs `pc`, `pn`, `pt`, `rf`).

**Limites connues**

- Listes et notes restent dans la mémoire du téléphone : rien de personnel ne va dans le dépôt public.
- Une leçon plus ancienne que les éditions gardées sur le téléphone s'affiche dans le parcours sans lien direct.

## 27 décembre 2026, soir : une appli, quatre mini-applis, un fil du jour

**Ce qui change**

- Une seule adresse, `/atelier/`. L'ancienne (`/training/`) y renvoie.
- L'accueil devient le fil du jour : l'édition à lire, la séance à faire, une idée de dessin, les offres.
- Quatre mini-applis en pastilles sous le titre : Sport, Veille, Dessin, Offres. La barre du bas change avec
  la mini-appli (Sport : Séance, Plan, Exos, Guide ; Veille : Édition, Biblio, Quiz, Gardés ; Dessin : Mur,
  Parcours, Séries ; Offres : À voir, Retenues, Postulé, Entretien), avec « Accueil » toujours à gauche.
- Dessin est découpé en trois écrans au lieu d'une longue page ; le mur d'images vient en premier.
- Les doublons disparaissent : plus d'onglet Dessin dans l'appli d'origine, plus de sous-onglets en haut de la
  Veille, plus de tuiles de filtre en haut des Offres, plus de lien vers les notes Astro tant qu'elles ne
  remplacent pas la Veille.

**Pourquoi**

- Deux adresses, deux barres d'onglets différentes et des écrans en double : on ne savait plus où on était.
- La structure retenue est la proposition « B » : mini-applis en haut, barre du bas propre à chacune.

**À lire pour comprendre**

- `AGENTS.md`, section « Structure du site » : la règle de navigation.
- `site/src/lib/coque.json` et `site/src/layouts/Base.astro` : la coque côté Astro.
- `ancien/fabrication/p36.py` : la même coque dans l'appli d'origine, et le fil du jour.
- `site/src/pages/dessin/fil.json.ts` : ce que l'accueil lit de Dessin.

**Limites connues**

- Deux moteurs derrière une même coque : passer de Sport à Dessin recharge une page.
- La Veille lit toujours ses fichiers dans le dépôt `training`.
- Le mur de dessin n'a encore que quelques photos ; la tâche hebdomadaire en ajoute.

## 27 décembre 2026 : onglet Dessin, façon mur d'images

**Ce qui change**

- Nouvel onglet Dessin (`/dessin/`) : la prochaine séance d'un parcours de huit leçons, des séries, et un mur d'épingles
  filtrable par envie. Chaque épingle ouvre un défi avec sa photo en grand, ses étapes et la leçon qui va avec.
- Les défis et les leçons sont des notes Markdown dans `contenu/dessin/`. Les photos viennent de Wikimedia Commons,
  désignées par leur nom de fichier, avec auteur et licence obligatoires.
- Les tutos YouTube s'affichent par leur vignette : le lecteur n'est chargé qu'au toucher.
- Ce qui est « fait » reste sur le téléphone.

**Pourquoi**

- La première version de l'onglet (dans l'ancienne appli) avait des schémas faits main, pas de vraies images et des défis trop scolaires.
- Attentes recueillies : un parcours pour progresser et des idées libres, deux ou trois séances de 20 à 30 minutes par semaine,
  une belle photo à interpréter, des sujets liés à la vie du lecteur, des séries.

**À lire pour comprendre**

- `contenu/dessin/LISEZMOI.md` : le format et les règles pour les images et les vidéos.
- `site/src/lib/dessin.ts` et son essai : lire une mémoire de téléphone sans jamais planter (`lisFaits`).
- `site/src/components/Parcours.tsx` et `Fait.tsx` : deux composants qui partagent un état gardé sur le téléphone.
- `site/src/components/Video.astro` : charger un lecteur vidéo seulement quand on le demande.
- `site/src/pages/dessin/index.astro` : un mur en deux colonnes avec la seule propriété CSS `column-count`.

**Limites connues**

- Seulement huit défis au départ, dont quatre avec photo. Une tâche hebdomadaire doit en ajouter.
- Aucune leçon n'a encore de vidéo : aucune n'a pu être vérifiée à la main.
- Les images n'ont pas pu être affichées pendant les essais (réseau fermé) : la mise en page a été vérifiée avec des images de remplacement.

## 27 décembre 2026 : mise en ligne automatique

**Ce qui change**

- Le dépôt est public. Le site est servi à l'adresse `/atelier/`.
- Une tâche « Publication » reconstruit et envoie les pages à chaque changement, et chaque matin après la conversion de la veille.
- L'aperçu qui vivait sous `/training/nouveau/` renvoie désormais vers `/atelier/`.

**Pourquoi**

- Le site fabrique une page par article à l'avance : il faut donc le reconstruire quand de nouveaux articles arrivent.
  Sans publication automatique, il fallait le faire à la main.

**À lire pour comprendre**

- `.github/workflows/publie.yml` : construire, vérifier, envoyer. Le site n'est envoyé que si les vérifications passent.
- `.github/workflows/veille.yml` : comment une tâche en appelle une autre (`uses:`), et pourquoi c'est nécessaire.

## 27 décembre 2026 : l'habillage d'origine est repris

**Ce qui change**

- Le nouveau site reprend l'habillage de l'appli d'origine : mêmes couleurs, mêmes cartes, titres en EB Garamond,
  fonds et pastilles à l'aquarelle, en-tête « Cap sur Oléron » avec le compte à rebours, barre d'onglets en bas.
- Le mode clair ou sombre utilise le même réglage que l'appli d'origine : le choix fait d'un côté vaut de l'autre.
- La police est livrée avec le site (paquet `@fontsource/eb-garamond`) : plus de dépendance à un service extérieur.
- La page Veille montre la dernière édition rubrique par rubrique, comme avant.

**Pourquoi**

- Le style d'origine est une exigence : la réécriture change la techno, pas l'apparence.
- Une police livrée avec le site marchera aussi sur le Raspberry Pi sans connexion extérieure.

**À lire pour comprendre**

- `site/src/lib/aquarelle.ts` et son essai : comment une tache d'aquarelle est fabriquée avec un filtre SVG.
- `site/src/pages/aquarelle.css.ts` : une feuille de style calculée à la construction.
- `site/src/lib/rubriques.ts` : la palette des rubriques, avec un essai qui la compare au schéma des notes.
- `site/src/layouts/Base.astro` : l'en-tête, la barre d'onglets et le choix clair ou sombre appliqué avant l'affichage.

**Limites connues**

- La barre du bas n'a que trois onglets : Carnet (qui renvoie à l'appli d'origine), Veille, Bibliothèque.
  Les autres arriveront avec leurs écrans.
- Pas encore de navigation d'une édition à la précédente, ni de suivi « lu », quiz et sujets gardés.

## 27 décembre 2026 : bibliothèque, recherche, veille convertie chaque matin

**Ce qui change**

- Bibliothèque par thème (`/bibliotheque/`) : une étagère par thème, puis la liste des notes de l'étagère.
- Recherche dans toute la veille, sans serveur : un fichier de fiches produit à la construction, filtré sur le téléphone.
- Chaque matin, une tâche GitHub convertit les articles écrits dans l'ancien dépôt en notes Markdown et vérifie que le site se construit.
- La page d'essai a répondu : le téléphone est en iOS 17.6, tout fonctionne. La cible passe de Safari 11 à Safari 15.

**Pourquoi**

- Les tâches de veille continuent d'écrire pour l'ancienne appli, encore utilisée tous les jours. La conversion
  automatique évite de les modifier avant la bascule.
- Viser Safari 15 plutôt que 11 donne un code livré plus court, sans risque pour le téléphone mesuré.

**À lire pour comprendre**

- `site/src/lib/recherche.ts` et son essai : une recherche en vingt lignes, et comment on la teste.
- `site/src/components/Recherche.tsx` : un composant Preact avec un état et un chargement différé.
- `site/src/pages/recherche.json.ts` : une page Astro qui produit des données plutôt que du HTML.
- `site/src/pages/bibliotheque/[theme].astro` : une page par valeur d'une liste (`getStaticPaths`).
- `.github/workflows/veille.yml` : une chaîne de traitement planifiée, avec contrôle avant enregistrement.

**Limites connues**

- La recherche porte sur les titres et les phrases « à retenir », pas encore sur le texte entier.
- Les schémas dessinés par l'ancienne appli (barres, courbes) ne sont pas encore repris dans les notes.
- La tâche du matin n'a pas encore tourné une première fois.

## 27 décembre 2026 : premier squelette

**Ce qui change**

- Nouveau dépôt. Le site est un projet Astro en TypeScript strict, avec Preact pour les parties interactives.
- La veille devient un ensemble de notes Markdown dans `contenu/veille/`. Les 45 articles existants ont été convertis.
- Une page d'essai (`/essai/`) dit ce que le téléphone accepte : JavaScript de base, mémoire, modules, composant interactif.
- L'ancienne appli est archivée telle quelle dans `ancien/`.

**Pourquoi**

- L'ancienne appli était un seul fichier de 450 Ko fabriqué par une trentaine de retouches empilées, sans sources dans un dépôt.
- Astro livre les articles en HTML simple, lisible sans JavaScript : un bon choix pour un téléphone ancien.
- Un schéma vérifie chaque note à la construction : une note mal formée ne peut pas arriver en ligne.
- Preact s'écrit comme React et pèse dix fois moins.

**À lire pour comprendre**

- `site/src/content.config.ts` : le schéma des notes. C'est le contrat entre ceux qui écrivent la veille et le site.
- `site/src/pages/veille/[...id].astro` : comment un fichier Markdown devient une page.
- `site/src/components/Compteur.tsx` : le plus petit composant Preact possible.
- `site/src/pages/essai.astro` : trois façons d'exécuter du JavaScript dans une page Astro, de la plus ancienne à la plus moderne.
- `site/scripts/verifie-syntaxe.mjs` : comment on contrôle que le code livré reste lisible par un vieux Safari.
- `pipeline/convertit_ancien.py` et son essai : la conversion des anciens fichiers en Markdown.

**Limites connues**

- Rien n'avait encore été vérifié sur un vrai iPhone à ce stade (fait dans l'entrée suivante).
- Le contrôle de compatibilité regarde la syntaxe. Deux fonctions récentes sont utilisées par les outils
  (`Object.fromEntries`, `queueMicrotask`) : elles demandent iOS 12.2 au minimum.
- Le dépôt est privé, donc pas encore de mise en ligne automatique depuis ce dépôt.

## 31 décembre, matin
- Métier : l'appli lit aussi un cinquième fichier du jour, veille/AAAA-MM-JJ.note.json (note complète venue du projet), affiché dans la rubrique Métier sous « Note complète ».
- La tâche énergie reprend le format de la note complète : l'essentiel, 3 à 5 actualités, retour terrain avec lecture critique, recherche, jargon.
