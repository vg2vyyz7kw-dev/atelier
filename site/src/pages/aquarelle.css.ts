// Feuille de style produite à la construction : les taches d'aquarelle des rubriques,
// des étagères, de l'onglet actif et des fonds de page. Une seule fois, puis gardée en cache.
import type { APIRoute } from 'astro';
import { fond, tache } from '../lib/aquarelle';
import { ENVIES_DESSIN } from '../lib/dessin';
import { RUBRIQUES_VEILLE } from '../lib/rubriques';
import { THEMES_BIBLIOTHEQUE } from '../lib/themes';

const SOMBRE = 'html[data-th=dark]';

export const GET: APIRoute = () => {
  const regles: string[] = [
    // Fonds de page, par section, puis le fond commun du mode sombre.
    `body{background-image:${fond('#a9cdd3', '#e2c489', 5)}}`,
    `html[data-section=veille] body{background-image:${fond('#a9cfc4', '#bcd9dc', 17)}}`,
    `html[data-section=bibliotheque] body{background-image:${fond('#bcd3ad', '#e6cf9c', 21)}}`,
    `html[data-section=dessin] body{background-image:${fond('#e6c3a8', '#b9d4cf', 29)}}`,
    `${SOMBRE} body,${SOMBRE}[data-section] body{background-image:${fond('#1f4854', '#2f6472', 5)}}`,
    // Onglet actif de la barre du bas.
    `nav.onglets [aria-current] svg{background-image:${tache('#e9b65c', 4, 0.7)}}`,
    `${SOMBRE} nav.onglets [aria-current] svg{background-image:${tache('#e9b65c', 4, 0.28)}}`,
  ];
  for (const r of RUBRIQUES_VEILLE) {
    regles.push(`.r-${r.cle}{--c:${r.clair}}${SOMBRE} .r-${r.cle}{--c:${r.sombre}}`);
    regles.push(`.r-${r.cle} .pastille{background-image:${tache(r.teinte, r.graine)}}`);
  }
  THEMES_BIBLIOTHEQUE.forEach((t, rang) => {
    regles.push(`.t-${t.cle}{--teinte:${t.couleur}}.t-${t.cle} .pastille{background-image:${tache(t.couleur, 41 + 2 * rang, 0.85)}}`);
  });
  for (const e of ENVIES_DESSIN) regles.push(`.e-${e.cle}{--teinte:${e.couleur};--c:${e.couleur}}`);
  return new Response(regles.join('\n'), { headers: { 'Content-Type': 'text/css; charset=utf-8' } });
};
