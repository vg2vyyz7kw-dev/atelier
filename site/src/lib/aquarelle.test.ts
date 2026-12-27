import { describe, expect, it } from 'vitest';
import { fond, tache } from './aquarelle';

describe('tache', () => {
  it('produit une image intégrable dans du CSS', () => {
    expect(tache('#e0b352', 8)).toMatch(/^url\("data:image\/svg\+xml,%3Csvg/);
  });
  it('dépend de la couleur et de la graine', () => {
    expect(tache('#e0b352', 8)).not.toBe(tache('#e0b352', 9));
    expect(decodeURIComponent(tache('#e0b352', 8))).toContain("fill='#e0b352'");
    expect(decodeURIComponent(tache('#e0b352', 8))).toContain("seed='8'");
  });
  it('donne toujours le même résultat pour les mêmes réglages', () => {
    expect(tache('#7ab8c6', 3, 0.7)).toBe(tache('#7ab8c6', 3, 0.7));
  });
});

describe('fond', () => {
  it('contient les deux couleurs', () => {
    const image = decodeURIComponent(fond('#a9cfc4', '#bcd9dc', 17));
    expect(image).toContain('#a9cfc4');
    expect(image).toContain('#bcd9dc');
  });
});
