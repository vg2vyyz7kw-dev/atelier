/** Mots lus par minute pour un texte d'information lu sur téléphone. */
export const MOTS_PAR_MINUTE = 200;

/** Compte les mots d'un texte, sans tenir compte de la ponctuation Markdown. */
export function compteMots(texte: string): number {
  const propre = texte.replace(/[#*_>`\[\]()-]/g, ' ').trim();
  if (propre === '') return 0;
  return propre.split(/\s+/).length;
}

/** Temps de lecture en minutes entières, jamais moins d'une minute. */
export function minutesDeLecture(texte: string): number {
  return Math.max(1, Math.round(compteMots(texte) / MOTS_PAR_MINUTE));
}

const MOIS = [
  'janvier', 'février', 'mars', 'avril', 'mai', 'juin',
  'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre',
] as const;

/** Date en français, par exemple « 27 décembre 2026 ». */
export function dateEnFrancais(date: Date): string {
  const mois = MOIS[date.getUTCMonth()] ?? '';
  return `${date.getUTCDate()} ${mois} ${date.getUTCFullYear()}`;
}

const JOURS = ['Dimanche', 'Lundi', 'Mardi', 'Mercredi', 'Jeudi', 'Vendredi', 'Samedi'] as const;

/** Jour et date sans l'année, comme en tête d'une édition : « Dimanche 27 décembre ». */
export function jourEnFrancais(date: Date): string {
  const jour = JOURS[date.getUTCDay()] ?? '';
  const mois = MOIS[date.getUTCMonth()] ?? '';
  return `${jour} ${date.getUTCDate()} ${mois}`;
}
