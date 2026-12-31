# Contenu de l'onglet Dessin

Depuis le 31 décembre 2026, Dessin propose **deux défis par semaine**, sans image : le lecteur trouve lui-même son
image modèle (sur Pinterest ou dans ses photos) et l'ajoute depuis son téléphone. Ses images restent sur le téléphone,
jamais dans ce dépôt public.

Un fichier par semaine dans `semaines/`, nommé d'après le lundi : `semaines/AAAA-MM-JJ.md`. Le site affiche la semaine
en cours et les trois suivantes ; il faut donc toujours quatre semaines d'avance. Le schéma est dans
`site/src/content.config.ts` (collection `semaines`) ; la construction refuse tout fichier qui ne le respecte pas.

Les anciens dossiers `defis/` et `lecons/` ne sont plus affichés ; ils restent pour mémoire.

## Le lecteur

Il dessine deux ou trois fois par semaine, 20 à 30 minutes, niveau débutant. Il aime des thèmes variés, à la façon d'un
atelier : paysages, aquarelle, corps, portraits, architecture, objets. Ce qui l'inspire : des sujets liés à sa vie
(course et trail, escalade de bloc, vélo, île d'Oléron et côte atlantique, forêt, montagne, voyages).

## Une semaine

```
---
semaine: 2027-01-04            # le lundi
defis:
  - cle: cote-trois-plans      # minuscules, chiffres et tirets, unique dans la semaine
    theme: paysage             # paysage, aquarelle, corps, portrait, architecture ou objets
    titre: "La côte en trois plans"          # 70 caractères au plus
    duree: 20                                # minutes : 10, 20 ou 30
    consigne: "Choisis une photo de côte atlantique. Sépare-la en trois bandes…"   # 320 caractères au plus
    astuce: "Place l'horizon au tiers de la feuille, jamais au milieu."            # 220 caractères au plus
    chercher: "côte atlantique plage dunes"  # mots à taper sur Pinterest pour trouver une image, 80 caractères au plus
  - cle: visage-profil
    theme: portrait
    …
---
```

## Les règles

- Exactement deux défis par semaine, de deux thèmes différents ; sur quatre semaines, tous les thèmes reviennent.
- La consigne dit quoi dessiner et comment s'y prendre, en deux ou trois phrases, au tutoiement, sans jargon.
- L'astuce est un seul conseil concret de technique, vrai et utile tout de suite.
- `chercher` donne des mots simples qui trouvent de bonnes images sur Pinterest (en français ou en anglais).
- Pas de nom de fichier d'image, pas de lien vers une image : le lecteur choisit la sienne.
- Rien de personnel sur le lecteur : le dépôt est public.
