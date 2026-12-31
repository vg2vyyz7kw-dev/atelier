// Ce que l'accueil (le fil du jour, dans l'appli d'origine) a besoin de savoir de Dessin :
// les défis de la semaine, avec le pictogramme de leur thème en guise d'image.
import type { APIRoute } from 'astro';
import { aVenir, lundiDe } from '../../lib/semaines';
import { semainesDuSite } from '../../lib/semainesSite';
import { themeDe } from '../../lib/themesDessin';

export const GET: APIRoute = async () => {
  const base = import.meta.env.BASE_URL;
  const semaine = aVenir(await semainesDuSite(), lundiDe(new Date()), 1)[0];
  const corps = {
    defis: (semaine?.defis ?? []).map((d) => ({
      id: d.id,
      titre: d.titre,
      envie: themeDe(d.theme).nom,
      duree: `${d.duree} min`,
      image: `${base}dessin/icone/${d.theme}.svg`,
    })),
    lecons: [],
  };
  return new Response(JSON.stringify(corps), { headers: { 'Content-Type': 'application/json; charset=utf-8' } });
};
