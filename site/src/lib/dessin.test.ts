import { describe, expect, it } from 'vitest';
import { ENVIES_DESSIN, SERIES_DESSIN, dureeAffichee, lisFaits } from './dessin';
import { ENVIES, SERIES } from './listes';

describe('vocabulaire', () => {
  it('décrit chaque envie et chaque série permises par le schéma', () => {
    expect(ENVIES_DESSIN.map((e) => e.cle).sort()).toEqual([...ENVIES].sort());
    expect(SERIES_DESSIN.map((s) => s.cle).sort()).toEqual([...SERIES].sort());
  });
});

describe('dureeAffichee', () => {
  it('écrit les minutes puis l’heure', () => {
    expect(dureeAffichee(20)).toBe('20 min');
    expect(dureeAffichee(60)).toBe('1 h');
  });
});

describe('lisFaits', () => {
  it('renvoie un objet vide pour une mémoire vide ou abîmée', () => {
    expect(lisFaits(null)).toEqual({});
    expect(lisFaits('{pas du json')).toEqual({});
    expect(lisFaits('[1,2]')).toEqual({});
  });
  it('ne garde que les dates bien formées', () => {
    expect(lisFaits('{"defi/a":"2026-12-27","defi/b":"hier","defi/c":3}')).toEqual({ 'defi/a': '2026-12-27' });
  });
});
