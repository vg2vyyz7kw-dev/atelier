// Pictogramme d'un thème sur une tache de couleur, en SVG : sert de vignette à l'accueil.
import type { APIRoute } from 'astro';
import { THEMES, themeDe } from '../../../lib/themesDessin';

const COULEURS: Record<string, string> = { sport: '#7ab8c6', veille: '#a9c3a0', dessin: '#d98a72', offres: '#e0b352' };

export function getStaticPaths() {
  return THEMES.map((t) => ({ params: { theme: t.cle } }));
}

export const GET: APIRoute = ({ params }) => {
  const t = themeDe(String(params.theme));
  const c = COULEURS[t.tache] ?? '#d98a72';
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><rect width="120" height="120" fill="#f4f1ea"/><path d="M60 22c18 0 36 9 38 30 2 22-12 44-36 45S20 84 22 60s20-38 38-38z" fill="${c}" opacity=".7"/><g transform="translate(36 36)"><path d="${t.trace}" fill="none" stroke="#1e2422" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" transform="scale(2)"/></g></svg>`;
  return new Response(svg, { headers: { 'Content-Type': 'image/svg+xml' } });
};
