# Contenu de l'onglet Dessin

Deux dossiers : `defis/` (les épingles du mur) et `lecons/` (les techniques). Un fichier Markdown par élément.
Le schéma est dans `site/src/content.config.ts` ; la construction du site refuse tout fichier qui ne le respecte pas.

## L'esprit

Un mur d'images qui donne envie de dessiner, à la façon d'un tableau d'épingles : l'image d'abord, très peu de texte.
Le lecteur dessine deux ou trois fois par semaine, 20 à 30 minutes, avec un niveau débutant. Il aime les paysages,
l'aquarelle, le portrait, le carnet de voyage et le croquis rapide. Ce qui l'inspire : une belle photo à interpréter,
des sujets liés à sa vie (course à pied, escalade de bloc, vélo, île d'Oléron, voyages), des séries qui se construisent.

## Un défi

Nom du fichier : `defis/<série ou envie>-<titre-court>.md`, en minuscules, sans accent, avec des tirets.

```
---
titre: "Le phare de Chassiron"            # 90 caractères au plus
envie: "paysage"                          # paysage, aquarelle, portrait, carnet ou croquis
duree: 30                                 # minutes : 10, 20 ou 30 de préférence
materiel: "Crayon et aquarelle"
accroche: "Une tour rayée, beaucoup de ciel, presque rien d'autre."   # une phrase qui donne envie
serie: "oleron"                           # facultatif : oleron, arbres ou mouvement
rang: 1                                   # place dans la série
lecon: "02-le-lavis-degrade"              # facultatif : nom de fichier d'une leçon, sans .md
image:
  fichier: "Phare de chassiron (1).jpg"   # nom EXACT du fichier sur Wikimedia Commons
  legende: "Le phare de Chassiron, à la pointe nord de l'île d'Oléron"
  auteur: "Pierre André Leclercq"
  licence: "CC BY-SA 4.0"
ajoute: "2026-12-27"
---

Deux phrases sur ce qui rend le sujet intéressant à dessiner.

## Comment t'y prendre

- Trois ou quatre étapes courtes.

## Le conseil

Une phrase, concrète.
```

Les défis de la série `mouvement` se dessinent de mémoire ou d'après ses propres photos : pas de champ `image`.

## Une leçon

```
---
titre: "Le lavis dégradé"
accroche: "Une couche d'aquarelle posée d'un seul geste, du foncé au presque blanc."
duree: 20
materiel: "Aquarelle"
rang: 2                                   # seulement pour les huit séances du parcours de base
video:                                    # facultatif : un tuto YouTube vérifié
  id: "XXXXXXXXXXX"                       # les 11 caractères de l'adresse de la vidéo
  titre: "Titre exact de la vidéo"
  chaine: "Nom de la chaîne"
lien:                                     # facultatif : une page de cours gratuite
  titre: "Nom du cours"
  url: "https://…"
ajoute: "2026-12-27"
---

## L'idée
## Les étapes
## L'exercice de la séance
```

## Règles pour les images

- Uniquement des fichiers de Wikimedia Commons, sous une des licences listées dans `site/src/lib/listes.ts`.
- La page du fichier a été ouverte : c'est là qu'on lit le nom exact, l'auteur et la licence. Rien de mémoire, rien d'inventé.
- De belles images : lumière franche, composition simple. Les images distinguées par Commons
  (« Featured pictures », « Quality images », « Valued images ») sont un bon vivier.
- Jamais de photo d'une personne identifiable. Pour le portrait : statues, bustes, portraits de maîtres anciens du domaine public.
- Les œuvres anciennes du domaine public sont bienvenues pour les défis « d'après un maître ».
- Dans le doute sur la licence ou le nom du fichier, pas d'image : on choisit un autre sujet.

## Règles pour les vidéos

- Une vidéo n'est citée que si sa page (ou sa fiche oEmbed) a été ouverte et que le titre et la chaîne ont été lus.
- Tutos courts (moins de 20 minutes), en français de préférence, sinon en anglais clair, d'une chaîne qui enseigne le dessin ou l'aquarelle.
- Le texte de la leçon explique la technique avec ses propres mots. Il ne prétend pas résumer la vidéo si elle n'a pas été vue.
- Sans bon tuto vérifié, la leçon reste une fiche écrite : c'est très bien aussi.
