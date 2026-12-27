import { describe, expect, it } from 'vitest';
import { compteMots, dateEnFrancais, jourEnFrancais, minutesDeLecture } from './lecture';

describe('compteMots', () => {
  it('compte les mots séparés par des espaces et des retours à la ligne', () => {
    expect(compteMots('un deux\ntrois')).toBe(3);
  });
  it('ignore les signes Markdown', () => {
    expect(compteMots('## Un titre\n- un **point**')).toBe(4);
  });
  it('renvoie zéro pour un texte vide', () => {
    expect(compteMots('   ')).toBe(0);
  });
});

describe('minutesDeLecture', () => {
  it('ne descend jamais sous une minute', () => {
    expect(minutesDeLecture('court')).toBe(1);
  });
  it('compte environ 200 mots par minute', () => {
    expect(minutesDeLecture(Array(1000).fill('mot').join(' '))).toBe(5);
  });
});

describe('dateEnFrancais', () => {
  it('écrit le mois en toutes lettres', () => {
    expect(dateEnFrancais(new Date('2026-12-27T00:00:00Z'))).toBe('27 décembre 2026');
  });
});

describe('jourEnFrancais', () => {
  it('donne le jour de la semaine sans l’année', () => {
    expect(jourEnFrancais(new Date('2026-12-27T00:00:00Z'))).toBe('Dimanche 27 décembre');
  });
});
