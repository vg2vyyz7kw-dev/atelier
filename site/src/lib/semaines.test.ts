import { describe, expect, it } from 'vitest';
import { aVenir, idDefi, libelleSemaine, lundiDe } from './semaines';

describe('lundiDe', () => {
  it('ramène chaque jour au lundi de sa semaine', () => {
    expect(lundiDe(new Date(2027, 0, 4))).toBe('2027-01-04');
    expect(lundiDe(new Date(2027, 0, 10))).toBe('2027-01-04');
    expect(lundiDe(new Date(2026, 11, 31))).toBe('2026-12-28');
  });
});

describe('libelleSemaine', () => {
  it('nomme la semaine courante, la suivante, puis par date', () => {
    expect(libelleSemaine('2027-01-04', '2027-01-04')).toBe('Cette semaine');
    expect(libelleSemaine('2027-01-11', '2027-01-04')).toBe('Semaine prochaine');
    expect(libelleSemaine('2027-01-18', '2027-01-04')).toBe('Semaine du 18 janvier');
    expect(libelleSemaine('2027-02-01', '2027-01-04')).toBe('Semaine du 1er février');
  });
});

describe('aVenir', () => {
  it('garde la semaine courante et les suivantes, dans l’ordre, au plus n', () => {
    const l = ['2027-01-18', '2026-12-28', '2027-01-04', '2027-01-11', '2027-01-25', '2027-02-01'].map((lundi) => ({ lundi }));
    expect(aVenir(l, '2027-01-04').map((s) => s.lundi)).toEqual(['2027-01-04', '2027-01-11', '2027-01-18', '2027-01-25']);
  });
  it('donne des identifiants stables', () => {
    expect(idDefi('2027-01-04', 'cote-trois-plans')).toBe('2027-01-04-cote-trois-plans');
  });
});
