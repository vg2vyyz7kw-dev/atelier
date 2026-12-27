import { describe, expect, it } from 'vitest';
import { THEMES } from './listes';
import { THEMES_BIBLIOTHEQUE, parTheme, themeDe } from './themes';

describe('THEMES_BIBLIOTHEQUE', () => {
  it('a une étagère pour chaque thème permis par le schéma des notes, et aucune autre', () => {
    expect(THEMES_BIBLIOTHEQUE.map((t) => t.cle).sort()).toEqual([...THEMES].sort());
  });
});

describe('themeDe', () => {
  it('retrouve un thème par sa clé', () => {
    expect(themeDe('nature').nom).toBe('Nature');
  });
  it('retombe sur la culture générale pour une clé inconnue', () => {
    expect(themeDe('inconnu').cle).toBe('culture');
  });
});

describe('parTheme', () => {
  it('regroupe en gardant l’ordre', () => {
    const rayons = parTheme([{ theme: 'a', n: 1 }, { theme: 'b', n: 2 }, { theme: 'a', n: 3 }]);
    expect(rayons.get('a')?.map((e) => e.n)).toEqual([1, 3]);
    expect(rayons.get('b')?.length).toBe(1);
  });
});
