// Lit les semaines de dessin du contenu et les met à plat pour les pages.
import { getCollection } from 'astro:content';
import { idDefi } from './semaines';

export interface DefiPlat {
  id: string;
  lundi: string;
  cle: string;
  theme: string;
  titre: string;
  duree: number;
  consigne: string;
  astuce: string;
  chercher: string;
}

export async function semainesDuSite(): Promise<{ lundi: string; defis: DefiPlat[] }[]> {
  const s = await getCollection('semaines');
  return s
    .map((x) => {
      const lundi = x.data.semaine.toISOString().slice(0, 10);
      return { lundi, defis: x.data.defis.map((d) => ({ ...d, lundi, id: idDefi(lundi, d.cle) })) };
    })
    .sort((a, b) => (a.lundi < b.lundi ? -1 : 1));
}
