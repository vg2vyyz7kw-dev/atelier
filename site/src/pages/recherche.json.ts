// Fichier de recherche, produit à la construction : une fiche courte par note.
// Le composant Recherche le télécharge au premier usage, pas au chargement de la page.
import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import type { Fiche } from '../lib/recherche';

export const GET: APIRoute = async () => {
  const notes = await getCollection('veille');
  const fiches: Fiche[] = notes
    .sort((a, b) => b.data.date.getTime() - a.data.date.getTime())
    .map((n) => ({
      titre: n.data.titre,
      resume: n.data.a_retenir ?? '',
      theme: n.data.theme,
      date: n.data.date.toISOString().slice(0, 10),
      url: `${import.meta.env.BASE_URL}veille/${n.id}/`,
    }));
  return new Response(JSON.stringify(fiches), { headers: { 'Content-Type': 'application/json' } });
};
