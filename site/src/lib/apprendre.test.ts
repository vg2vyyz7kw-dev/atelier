import { describe, expect, it } from 'vitest';
import { etiquette, parSection, articlesDe, etatVide, gouts, idArticle, lisEtat, ordonne, pile, resumeDe, rubrique } from './apprendre';

const F = {
  items: [
    { c: 'fond', g: 'Techniques', h: 'sciences', t: 'Pourquoi un vélo tient debout', x: 'mot '.repeat(2000), r: 'Il braque vers sa chute.' },
    { c: 'actu', g: 'France', h: 'politique', t: 'Budget 2027 validé', x: 'Court.', u: 'https://exemple.fr', l: [['Autre', 'https://a.fr'], ['Mauvais', 'http://b.fr']] },
    { c: 'offres', t: 'Une offre', x: '' },
    { c: 'energie', g: 'Note complète', h: 'batiment', t: 'Réseaux de chaleur', x: 'Texte' },
  ],
};

describe('articlesDe', () => {
  it('lit les articles, écarte les offres et les liens non https', () => {
    const L = articlesDe('2026-12-31', 'fond', F);
    expect(L.map((a) => a.t)).toEqual(['Pourquoi un vélo tient debout', 'Budget 2027 validé', 'Réseaux de chaleur']);
    expect(L[1]!.l).toEqual([['Autre', 'https://a.fr']]);
    expect(L[0]!.minutes).toBe(10);
    expect(L[0]!.id).toBe('2026-12-31-pourquoi-un-velo-tient-debout');
  });
  it('résiste à un fichier vide ou cassé', () => {
    expect(articlesDe('2026-12-31', 'actu', null)).toEqual([]);
    expect(articlesDe('2026-12-31', 'actu', { items: [null, 3, {}] })).toEqual([]);
  });
});

describe('ordonne et rubrique', () => {
  it('met les actualités d’abord, puis le métier, puis le grand format', () => {
    const L = ordonne(articlesDe('2026-12-31', 'x', F));
    expect(L.map((a) => a.c)).toEqual(['actu', 'energie', 'fond']);
    expect(L.map(rubrique)).toEqual(['Actualité · France', 'Métier', 'Grand format · Techniques']);
  });
  it('nomme une leçon de parcours', () => {
    const [a] = articlesDe('2026-12-30', 'fond', { items: [{ c: 'fond', g: 'Parcours · Arbres et forêts · 1/5', t: 'La sève', x: '' }] });
    expect(rubrique(a!)).toBe('Leçon · Arbres et forêts');
  });
});

describe('état et pile', () => {
  it('relit un état en écartant ce qui est invalide', () => {
    const e = lisEtat(JSON.stringify({ tri: { a: 'tard', b: 'peut-être' }, avis: { a: 'oui', c: 'non' }, pos: { a: [2, 'X'] } }));
    expect(e.tri).toEqual({ a: 'tard' });
    expect(e.avis).toEqual({ a: 'oui' });
    expect(e.pos.a).toEqual([1, 'X']);
    expect(lisEtat('pas du json')).toEqual(etatVide());
  });
  it('range la pile : à reprendre puis mis de côté, du plus récent au plus ancien', () => {
    const e = etatVide();
    const L = articlesDe('2026-12-31', 'x', F);
    for (const a of L) e.vus[a.id] = resumeDe(a);
    e.vus['2026-12-29-vieux'] = { t: 'Vieux', r: '', h: '', c: 'actu', w: 'actu', rub: 'Actualité', min: 1 };
    e.tri['2026-12-29-vieux'] = 'tard';
    e.tri[L[1]!.id] = 'tard';
    e.pos[L[0]!.id] = [0.4, 'Comment ça marche'];
    expect(pile(e)).toEqual({ reprendre: [L[0]!.id], tard: [L[1]!.id, '2026-12-29-vieux'] });
  });
  it('résume les goûts de la période', () => {
    const e = etatVide();
    const L = articlesDe('2026-12-31', 'x', F);
    for (const a of L) e.vus[a.id] = resumeDe(a);
    e.avis[L[0]!.id] = 'oui';
    e.tri[L[1]!.id] = 'non';
    const t = gouts(e, '2026-12-28', '2027-01-03');
    expect(t).toContain('Plus de : Grand format, sciences et techniques');
    expect(t).toContain('Moins de : Actualité, politique et économie');
    expect(t).toContain('- Pourquoi un vélo tient debout');
    expect(gouts(etatVide(), '2026-12-28', '2027-01-03')).toBe('');
  });
  it('donne des identifiants sans accents', () => {
    expect(idArticle('2026-12-31', 'Réseaux de chaleur : 682 classés')).toBe('2026-12-31-reseaux-de-chaleur-682-classes');
  });
});

describe('rubriques de Ce matin', () => {
  it('groupe par rubrique dans l’ordre et étiquette chaque article', () => {
    const L = articlesDe('2027-01-01', 'note', { items: [
      { c: 'energie', g: 'Note complète', t: "L'essentiel", x: '' },
      { c: 'energie', g: 'Note complète', t: '1. F-gas : le R32 sort', x: '' },
      { c: 'energie', g: 'Note complète', t: 'Retour terrain : Parly 2', x: '' },
    ] }).concat(articlesDe('2027-01-01', 'fond', { items: [
      { c: 'langue', g: 'Expression', t: 'faire long feu', x: '' },
      { c: 'fond', g: 'Histoire', t: 'Bois, charbon, pétrole', x: '' },
      { c: 'actu', g: 'France', t: 'Vœux', x: '' },
    ] }));
    const S = parSection(L);
    expect(S.map((s) => [s.cle, s.articles.length])).toEqual([['actu', 1], ['metier', 3], ['fond', 1], ['bref', 1]]);
    expect(L.map(etiquette)).toEqual(['L’essentiel', 'Actualité du métier', 'Retour terrain', 'Expression', 'Grand format · Histoire', 'France']);
  });
});
