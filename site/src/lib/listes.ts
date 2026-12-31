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

/** Envies de dessin : sert à filtrer le mur d'images. */
export const ENVIES = ['paysage', 'aquarelle', 'portrait', 'carnet', 'croquis'] as const;

/** Thèmes des défis de dessin (deux défis par semaine). */
export const THEMES_DESSIN = ['paysage', 'aquarelle', 'corps', 'portrait', 'architecture', 'objets'] as const;

/** Séries de défis : des projets qui se construisent dessin après dessin. */
export const SERIES = ['oleron', 'arbres', 'mouvement'] as const;

/** Licences acceptées pour une image montrée sur le site. */
export const LICENCES = [
  'Domaine public',
  'CC0',
  'CC BY 2.0',
  'CC BY 2.5',
  'CC BY 3.0',
  'CC BY 4.0',
  'CC BY-SA 2.0',
  'CC BY-SA 2.5',
  'CC BY-SA 3.0',
  'CC BY-SA 4.0',
] as const;
