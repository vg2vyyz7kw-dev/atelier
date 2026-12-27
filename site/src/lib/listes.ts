// Valeurs permises dans l'en-tête d'une note de veille.
// Rangées ici, hors du schéma, pour que les essais et les scripts puissent les lire sans Astro.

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
