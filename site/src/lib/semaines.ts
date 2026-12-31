// Calendrier des défis de dessin : deux défis par semaine, rangés par lundi.

/** Date au format AAAA-MM-JJ, en heure locale. */
export function jour(d: Date): string {
  const deux = (n: number) => String(n).padStart(2, '0');
  return `${d.getFullYear()}-${deux(d.getMonth() + 1)}-${deux(d.getDate())}`;
}

/** Le lundi de la semaine qui contient `d`, au format AAAA-MM-JJ. */
export function lundiDe(d: Date): string {
  const l = new Date(d.getFullYear(), d.getMonth(), d.getDate());
  l.setDate(l.getDate() - ((l.getDay() + 6) % 7));
  return jour(l);
}

/** Identifiant stable d'un défi : le lundi de sa semaine et sa clé. */
export function idDefi(lundi: string, cle: string): string {
  return `${lundi}-${cle}`;
}

/** Libellé court d'une semaine : « Cette semaine », « Semaine prochaine » ou « Semaine du 18 janvier ». */
export function libelleSemaine(lundi: string, lundiCourant: string): string {
  if (lundi === lundiCourant) return 'Cette semaine';
  const ecart = Math.round((Date.parse(lundi) - Date.parse(lundiCourant)) / 864e5);
  if (ecart === 7) return 'Semaine prochaine';
  const mois = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'];
  const [, m, j] = lundi.split('-').map(Number);
  return `Semaine du ${j === 1 ? '1er' : j} ${mois[(m ?? 1) - 1]}`;
}

/** Les semaines à venir (la courante comprise), dans l'ordre, au plus `n`. */
export function aVenir<T extends { lundi: string }>(liste: readonly T[], lundiCourant: string, n = 4): T[] {
  return liste
    .filter((s) => s.lundi >= lundiCourant)
    .sort((a, b) => (a.lundi < b.lundi ? -1 : 1))
    .slice(0, n);
}
