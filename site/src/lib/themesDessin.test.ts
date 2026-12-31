import { describe, expect, it } from 'vitest';
import { THEMES_DESSIN } from './listes';
import { THEMES, themeDe } from './themesDessin';

describe('thèmes de dessin', () => {
  it('décrit chaque thème permis par le schéma, une seule fois', () => {
    expect(THEMES.map((t) => t.cle).sort()).toEqual([...THEMES_DESSIN].sort());
  });
  it('retombe sur le premier thème pour une clé inconnue', () => {
    expect(themeDe('portrait').nom).toBe('Portrait');
    expect(themeDe('inconnu').cle).toBe('paysage');
  });
});
