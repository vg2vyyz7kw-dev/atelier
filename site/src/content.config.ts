// Schéma des notes de veille.
// Chaque note est un fichier Markdown dans /contenu/veille. Si une note ne respecte pas
// ce schéma, la construction du site échoue : une note mal formée n'arrive jamais en ligne.
import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';
import { ENVIES, LICENCES, RUBRIQUES, SERIES, THEMES, THEMES_DESSIN } from './lib/listes';

const source = z.object({
  titre: z.string().min(1).max(120),
  url: z.url().startsWith('https://'),
});

const veille = defineCollection({
  loader: glob({ base: '../contenu/veille', pattern: '**/*.md' }),
  schema: z.object({
    titre: z.string().min(1).max(200),
    date: z.coerce.date(),
    rubrique: z.enum(RUBRIQUES),
    theme: z.enum(THEMES),
    genre: z.string().max(40).optional(),
    a_retenir: z.string().max(320).optional(),
    chiffre: z.string().max(80).optional(),
    question: z.string().max(240).optional(),
    reponse: z.string().max(320).optional(),
    sources: z.array(source).max(10).default([]),
  }),
});

// Une image libre de droits hébergée sur Wikimedia Commons, désignée par son nom de fichier exact.
const image = z.object({
  fichier: z.string().regex(/^[^/\\?#]+\.(jpe?g|png|webp)$/i),
  legende: z.string().min(1).max(160),
  auteur: z.string().min(1).max(120),
  licence: z.enum(LICENCES),
});

// Un défi de dessin : une idée à dessiner, si possible à partir d'une photo.
const defis = defineCollection({
  loader: glob({ base: '../contenu/dessin/defis', pattern: '**/*.md' }),
  schema: z.object({
    titre: z.string().min(1).max(90),
    envie: z.enum(ENVIES),
    duree: z.number().int().min(5).max(90),
    materiel: z.string().min(1).max(60),
    accroche: z.string().min(1).max(200),
    serie: z.enum(SERIES).optional(),
    rang: z.number().int().min(1).max(40).optional(),
    lecon: z.string().max(60).optional(),
    image: image.optional(),
    ajoute: z.coerce.date(),
  }),
});

// Une leçon : une technique, un tuto vidéo quand un bon existe, et l'exercice de la séance.
const lecons = defineCollection({
  loader: glob({ base: '../contenu/dessin/lecons', pattern: '**/*.md' }),
  schema: z.object({
    titre: z.string().min(1).max(90),
    accroche: z.string().min(1).max(200),
    duree: z.number().int().min(5).max(90),
    materiel: z.string().min(1).max(60),
    // Rang dans le parcours « Les bases en 8 séances » ; absent pour une leçon hors parcours.
    rang: z.number().int().min(1).max(40).optional(),
    video: z
      .object({
        id: z.string().regex(/^[A-Za-z0-9_-]{11}$/),
        titre: z.string().min(1).max(140),
        chaine: z.string().min(1).max(80),
      })
      .optional(),
    lien: z.object({ titre: z.string().min(1).max(140), url: z.url().startsWith('https://') }).optional(),
    image: image.optional(),
    ajoute: z.coerce.date(),
  }),
});

// Une semaine de dessin : deux défis sans image. Le lecteur ajoute lui-même l'image modèle depuis son téléphone.
const defiSemaine = z.object({
  cle: z.string().regex(/^[a-z0-9-]{3,40}$/),
  theme: z.enum(THEMES_DESSIN),
  titre: z.string().min(1).max(70),
  duree: z.number().int().min(5).max(90),
  consigne: z.string().min(1).max(320),
  astuce: z.string().min(1).max(220),
  chercher: z.string().min(1).max(80),
});

const semaines = defineCollection({
  loader: glob({ base: '../contenu/dessin/semaines', pattern: '**/*.md' }),
  schema: z.object({
    // Le lundi de la semaine.
    semaine: z.coerce.date(),
    defis: z.array(defiSemaine).length(2),
  }),
});

export const collections = { veille, defis, lecons, semaines };
