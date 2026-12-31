// Les six thèmes des défis : nom, couleur de tache (celle d'une mini-appli) et pictogramme au trait.
import type { THEMES_DESSIN } from './listes';

export type CleTheme = (typeof THEMES_DESSIN)[number];

export interface ThemeDessin {
  cle: CleTheme;
  nom: string;
  /** Mini-appli dont on reprend la tache d'aquarelle. */
  tache: 'sport' | 'veille' | 'dessin' | 'offres';
  /** Tracé du pictogramme, dans une grille de 24 sur 24. */
  trace: string;
}

export const THEMES: readonly ThemeDessin[] = [
  { cle: 'paysage', nom: 'Paysage', tache: 'sport', trace: 'M3 18l5-7 4 5 3-3 6 5M16 7.5a2 2 0 1 0 0 .1' },
  { cle: 'aquarelle', nom: 'Aquarelle', tache: 'dessin', trace: 'M14 4l6 6-7 7c-1.5 1.5-4 1.5-5.5 0s-1.5-4 0-5.5zM5 20c1.2 0 2-.9 2-2 0-1.5-2-3-2-3s-2 1.5-2 3c0 1.1.8 2 2 2z' },
  { cle: 'corps', nom: 'Corps', tache: 'offres', trace: 'M13 4.5a1.6 1.6 0 1 0 .1 0M8 21l3-6 3 2v4M11 15l1-5 4 3 3-1M12 10l-4 1-2 3' },
  { cle: 'portrait', nom: 'Portrait', tache: 'veille', trace: 'M9 20c0-3 1-4 1-5-2-1-3-3-3-6a5 5 0 0 1 10 0c0 1-.5 2-1 2.5l1.5 2.5h-1.5v2c0 1-1 1.5-2 1.5h-1v2.5' },
  { cle: 'architecture', nom: 'Architecture', tache: 'sport', trace: 'M4 20V9l8-5 8 5v11zM4 20h16M9 20v-5h6v5M8 11h2M14 11h2' },
  { cle: 'objets', nom: 'Objets', tache: 'veille', trace: 'M5 9h11v5a5 5 0 0 1-5 5h-1a5 5 0 0 1-5-5zM16 10h1.5a2.5 2.5 0 0 1 0 5H15M8 4.5c0 1 1 1.2 1 2.2M11.5 4.5c0 1 1 1.2 1 2.2' },
];

export function themeDe(cle: string): ThemeDessin {
  return THEMES.find((t) => t.cle === cle) ?? THEMES[0]!;
}
