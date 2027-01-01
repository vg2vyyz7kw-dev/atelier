// Chargement des éditions de la veille dans le navigateur (fichiers JSON publiés avec le dépôt training).
import { articlesDe, CLE_ETAT, FICHIERS, lisEtat, ordonne, type Article, type Etat } from './apprendre';
import { jour } from './semaines';

export const BASE_VEILLE = '/training/veille/';

const cache: Record<string, Promise<Article[]>> = {};

/** Tous les articles d'un jour, rangés ; une liste vide si l'édition n'existe pas. */
export function chargeJour(date: string): Promise<Article[]> {
  const bust = Math.floor(Date.now() / 3e5);
  cache[date] ??= Promise.all(
    FICHIERS.map((w) =>
      fetch(`${BASE_VEILLE}${date}.${w}.json?${bust}`, { cache: 'no-store' })
        .then((r) => (r.ok ? r.json() : null))
        .then((d) => articlesDe(date, w, d))
        .catch(() => [] as Article[]),
    ),
  ).then((L) => ordonne(L.flat()));
  return cache[date]!;
}

/** Les dates des `n` derniers jours, aujourd'hui compris, de la plus récente à la plus ancienne. */
export function derniersJours(n: number, depuis = new Date()): string[] {
  return [...Array(n)].map((_, i) => jour(new Date(depuis.getFullYear(), depuis.getMonth(), depuis.getDate() - i)));
}

/** La plus récente édition non vide parmi les 7 derniers jours. */
export async function derniereEdition(): Promise<{ date: string; articles: Article[] } | null> {
  for (const d of derniersJours(7)) {
    const a = await chargeJour(d);
    if (a.length) return { date: d, articles: a };
  }
  return null;
}

export function lisEtatLocal(): Etat {
  try {
    return lisEtat(localStorage.getItem(CLE_ETAT));
  } catch {
    return lisEtat(null);
  }
}

export function ecrisEtat(e: Etat): void {
  try {
    localStorage.setItem(CLE_ETAT, JSON.stringify(e));
  } catch {
    /* mémoire pleine ou interdite : l'état n'est pas gardé pour cette fois */
  }
}

const JOURS = ['Dimanche', 'Lundi', 'Mardi', 'Mercredi', 'Jeudi', 'Vendredi', 'Samedi'];
const MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'];

/** « Jeudi 31 décembre » à partir de « 2026-12-31 ». */
export function jourLong(d: string): string {
  const [a, m, j] = d.split('-').map(Number);
  const x = new Date(a!, m! - 1, j!);
  return `${JOURS[x.getDay()]} ${j === 1 ? '1er' : j} ${MOIS[m! - 1]}`;
}

/** « aujourd'hui », « hier » ou le jour de la semaine, pour la pile. */
export function quand(d: string): string {
  const [auj, hier] = derniersJours(2);
  if (d === auj) return 'aujourd’hui';
  if (d === hier) return 'hier';
  return jourLong(d).split(' ')[0]!.toLowerCase();
}

export interface Lecon { n: number; date: string; titre: string }
export interface Parcours { cle: string; piste: string; nom: string; lecons: Lecon[] }
export interface Programme { pistes: Record<string, { nom: string; jour: string; resume: string }>; parcours: Parcours[] }

/** Le programme des parcours de leçons (fichier tenu dans le dépôt de la veille). */
export function chargeParcours(): Promise<Programme | null> {
  return fetch(`${BASE_VEILLE}parcours.json?${Math.floor(Date.now() / 36e5)}`)
    .then((r) => (r.ok ? r.json() : null))
    .then((d) => (d && Array.isArray(d.parcours) && d.pistes ? (d as Programme) : null))
    .catch(() => null);
}
