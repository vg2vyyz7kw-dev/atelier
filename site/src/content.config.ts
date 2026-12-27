// Schéma des notes de veille.
// Chaque note est un fichier Markdown dans /contenu/veille. Si une note ne respecte pas
// ce schéma, la construction du site échoue : une note mal formée n'arrive jamais en ligne.
import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

export const RUBRIQUES = [
  'actualite',
  'grand-format',
  'metier',
  'zoom-metier',
  'effet-waw',
  'culture',
  'esprit-critique',
  'data',
  'langue',
  'idees',
] as const;

export const THEMES = [
  'energie',
  'batiment',
  'nature',
  'histoire',
  'politique',
  'monde',
  'sciences',
  'corps',
  'data',
  'esprit',
  'langue',
  'culture',
] as const;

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

export const collections = { veille };
