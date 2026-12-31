import { describe, expect, it } from 'vitest';
import { cleDessin, cleModele, cleReserve, sauvegardeValide, tailleReduite } from './photos';

describe('photos', () => {
  it('réduit le plus grand côté sans jamais agrandir', () => {
    expect(tailleReduite(4000, 3000, 1400)).toEqual({ l: 1400, h: 1050 });
    expect(tailleReduite(800, 1200, 1400)).toEqual({ l: 800, h: 1200 });
  });
  it('nomme les images de façon stable', () => {
    expect(cleModele('2027-01-04-cote')).toBe('modele:2027-01-04-cote');
    expect(cleDessin('2027-01-04-cote')).toBe('dessin:2027-01-04-cote');
    expect(cleReserve('paysage', 3)).toBe('reserve:paysage:3');
  });
  it('refuse une sauvegarde mal formée', () => {
    expect(sauvegardeValide({ version: 1, images: { 'modele:2027-01-04-cote': 'data:image/jpeg;base64,AA' } })).toBe(true);
    expect(sauvegardeValide({ version: 1, images: { 'x:y': 'data:image/jpeg;base64,AA' } })).toBe(false);
    expect(sauvegardeValide({ version: 1, images: { 'modele:a': 'https://exemple.fr/a.jpg' } })).toBe(false);
    expect(sauvegardeValide(null)).toBe(false);
  });
});
