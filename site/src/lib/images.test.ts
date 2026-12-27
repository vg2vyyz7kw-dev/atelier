import { describe, expect, it } from 'vitest';
import { imageCommons, pageCommons } from './images';

describe('imageCommons', () => {
  it('remplace les espaces et protège les caractères spéciaux', () => {
    expect(imageCommons('Phare de chassiron (1).jpg', 800)).toBe(
      'https://commons.wikimedia.org/wiki/Special:FilePath/Phare_de_chassiron_(1).jpg?width=800',
    );
  });
  it('protège les accents et les apostrophes', () => {
    expect(imageCommons("Étude d'arbres.jpg", 400)).toContain('%C3%89tude_d\'arbres.jpg?width=400');
  });
});

describe('pageCommons', () => {
  it('donne la page du fichier', () => {
    expect(pageCommons('Cabanes du Breuil 1.jpg')).toBe('https://commons.wikimedia.org/wiki/File:Cabanes_du_Breuil_1.jpg');
  });
});
