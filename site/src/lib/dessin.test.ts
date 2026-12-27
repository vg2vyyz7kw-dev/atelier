import { describe, expect, it } from 'vitest';
import { ENVIES_DESSIN, SERIES_DESSIN, dureeAffichee, lisFaits, ordreDuMur } from './dessin';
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

describe('ordreDuMur', () => {
  const defi = (id: string, jour: string, photo: boolean) => ({ id, data: { ajoute: new Date(jour), ...(photo ? { image: {} } : {}) } });

  it('met les plus récents en premier', () => {
    const mur = ordreDuMur([defi('ancien', '2026-12-01', true), defi('recent', '2026-12-20', true)]);
    expect(mur.map((d) => d.id)).toEqual(['recent', 'ancien']);
  });

  it('glisse une carte sans photo toutes les trois photos, et garde tout le monde', () => {
    const defis = [
      defi('c1', '2026-12-27', false),
      defi('c2', '2026-12-27', false),
      defi('p1', '2026-12-26', true),
      defi('p2', '2026-12-25', true),
      defi('p3', '2026-12-24', true),
      defi('p4', '2026-12-23', true),
    ];
    const mur = ordreDuMur(defis).map((d) => d.id);
    expect(mur).toEqual(['p1', 'p2', 'p3', 'c1', 'p4', 'c2']);
    expect(mur).toHaveLength(defis.length);
  });

  it('accepte un mur vide ou sans photo', () => {
    expect(ordreDuMur([])).toEqual([]);
    expect(ordreDuMur([defi('c', '2026-12-27', false)]).map((d) => d.id)).toEqual(['c']);
  });
});
