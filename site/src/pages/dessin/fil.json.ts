// Ce que l'accueil (le fil du jour, dans l'appli d'origine) a besoin de savoir de Dessin :
// les défis avec leur photo, et les séances du parcours dans l'ordre.
import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import { dureeAffichee, envieDe, ordreDuMur } from '../../lib/dessin';
import { imageCommons } from '../../lib/images';

export const GET: APIRoute = async () => {
  const defis = ordreDuMur(await getCollection('defis'));
  const lecons = (await getCollection('lecons')).filter((l) => l.data.rang !== undefined).sort((a, b) => (a.data.rang ?? 0) - (b.data.rang ?? 0));
  const corps = {
    defis: defis.map((d) => ({
      id: d.id,
      titre: d.data.titre,
      envie: envieDe(d.data.envie).nom,
      duree: dureeAffichee(d.data.duree),
      image: d.data.image ? imageCommons(d.data.image.fichier, 800) : null,
    })),
    lecons: lecons.map((l) => ({ id: l.id, titre: l.data.titre, rang: l.data.rang })),
  };
  return new Response(JSON.stringify(corps), { headers: { 'Content-Type': 'application/json; charset=utf-8' } });
};
