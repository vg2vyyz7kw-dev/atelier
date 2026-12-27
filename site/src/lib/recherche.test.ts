import { describe, expect, it } from 'vitest';
import { type Fiche, filtre, normalise } from './recherche';

const fiches: Fiche[] = [
  { titre: 'Énergie : les heures creuses changent', resume: 'Neuf millions de clients', theme: 'batiment', date: '2026-12-27', url: '/a/' },
  { titre: 'Le Beagle part pour deux ans', resume: 'Darwin', theme: 'culture', date: '2026-12-27', url: '/b/' },
];

describe('normalise', () => {
  it('retire les accents et les majuscules', () => {
    expect(normalise('Énergie À Vélo')).toBe('energie a velo');
  });
});

describe('filtre', () => {
  it('ne renvoie rien pour une demande vide ou d’une seule lettre', () => {
    expect(filtre(fiches, '')).toEqual([]);
    expect(filtre(fiches, 'e')).toEqual([]);
  });
  it('trouve sans tenir compte des accents', () => {
    expect(filtre(fiches, 'energie').map((f) => f.url)).toEqual(['/a/']);
  });
  it('cherche aussi dans le résumé', () => {
    expect(filtre(fiches, 'darwin').map((f) => f.url)).toEqual(['/b/']);
  });
  it('exige tous les mots', () => {
    expect(filtre(fiches, 'heures darwin')).toEqual([]);
    expect(filtre(fiches, 'heures clients').length).toBe(1);
  });
  it('respecte le maximum', () => {
    expect(filtre([...fiches, ...fiches], 'le', 1).length).toBe(1);
  });
});
