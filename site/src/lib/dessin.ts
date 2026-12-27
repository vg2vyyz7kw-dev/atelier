// Vocabulaire de l'onglet Dessin : envies et séries, avec leurs noms et leurs couleurs.

export interface Envie {
  cle: string;
  nom: string;
  couleur: string;
}

export const ENVIES_DESSIN: readonly Envie[] = [
  { cle: 'paysage', nom: 'Paysage', couleur: '#5f93a0' },
  { cle: 'aquarelle', nom: 'Aquarelle', couleur: '#c5553c' },
  { cle: 'portrait', nom: 'Portrait', couleur: '#d99a86' },
  { cle: 'carnet', nom: 'Carnet de voyage', couleur: '#e0b352' },
  { cle: 'croquis', nom: 'Croquis rapide', couleur: '#7f8a5a' },
];

export interface Serie {
  cle: string;
  nom: string;
  resume: string;
  couleur: string;
}

export const SERIES_DESSIN: readonly Serie[] = [
  { cle: 'oleron', nom: 'Oléron en sept dessins', resume: 'Le phare, les cabanes, l’estran : de quoi préparer un carnet pour le printemps.', couleur: '#7ab8c6' },
  { cle: 'arbres', nom: 'Dix arbres', resume: 'Regarder les arbres comme les peintres de Barbizon : des masses, pas des feuilles.', couleur: '#a9c3a0' },
  { cle: 'mouvement', nom: 'Ma semaine en mouvement', resume: 'Dessiner ce que tu vis : la course, la grimpe, le vélo, sans photo de référence.', couleur: '#e0b352' },
];

export function envieDe(cle: string): Envie {
  return ENVIES_DESSIN.find((e) => e.cle === cle) ?? (ENVIES_DESSIN[0] as Envie);
}

export function serieDe(cle: string): Serie | undefined {
  return SERIES_DESSIN.find((s) => s.cle === cle);
}

/** Durée affichée : « 20 min » ou « 1 h ». */
export function dureeAffichee(minutes: number): string {
  return minutes >= 60 ? `${Math.round(minutes / 60)} h` : `${minutes} min`;
}

/** Clé de rangement dans la mémoire du téléphone, partagée par les pages et les composants. */
export const CLE_MEMOIRE = 'atelier-dessin';

/** Ce qui est gardé sur le téléphone : la date à laquelle chaque défi ou leçon a été fait. */
export type Faits = Record<string, string>;

/** Lit les « faits » sans jamais planter, même si la mémoire est vide, pleine ou abîmée. */
export function lisFaits(brut: string | null): Faits {
  if (!brut) return {};
  try {
    const valeur: unknown = JSON.parse(brut);
    if (!valeur || typeof valeur !== 'object' || Array.isArray(valeur)) return {};
    const faits: Faits = {};
    for (const [cle, date] of Object.entries(valeur)) {
      if (typeof date === 'string' && /^\d{4}-\d\d-\d\d$/.test(date) && cle.length <= 120) faits[cle] = date;
    }
    return faits;
  } catch {
    return {};
  }
}
