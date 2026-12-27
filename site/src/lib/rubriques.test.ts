import { describe, expect, it } from 'vitest';
import { RUBRIQUES } from './listes';
import { RUBRIQUES_VEILLE, rubriqueDe } from './rubriques';

describe('RUBRIQUES_VEILLE', () => {
  it('décrit chaque rubrique permise par le schéma des notes, et aucune autre', () => {
    expect(RUBRIQUES_VEILLE.map((r) => r.cle).sort()).toEqual([...RUBRIQUES].sort());
  });
});

describe('rubriqueDe', () => {
  it('retrouve une rubrique par sa clé', () => {
    expect(rubriqueDe('metier').nom).toBe('Métier');
  });
  it('retombe sur l’actualité pour une clé inconnue', () => {
    expect(rubriqueDe('inconnue').cle).toBe('actualite');
  });
});
