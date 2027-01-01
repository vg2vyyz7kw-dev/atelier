// Apprendre : l'édition du jour lue en version courte, triée, mise de côté, notée.
// Les articles viennent des fichiers JSON de la veille ; l'état de lecture reste sur le téléphone.
import { compteMots, MOTS_PAR_MINUTE } from './lecture';
import { themeDe } from './themes';

export interface Schema {
  type: string;
  title?: string;
  unit?: string;
  data?: unknown[];
  value?: number;
  total?: number;
  label?: string;
  a?: { t: string; l: string[] };
  b?: { t: string; l: string[] };
}

export interface Article {
  id: string;
  date: string;
  /** Fichier d'origine : actu, note, energie, fond. */
  w: string;
  c: string;
  g: string;
  h: string;
  t: string;
  x: string;
  r?: string | undefined;
  n?: string | undefined;
  m?: string | undefined;
  p?: string | undefined;
  q?: string | undefined;
  a?: string | undefined;
  u?: string | undefined;
  s?: string | undefined;
  l?: [string, string][] | undefined;
  v?: Schema | undefined;
  vv?: Schema[] | undefined;
  rf?: { k: string; t: string; a: string; y?: number; w?: string; u?: string }[] | undefined;
  /** Leçon de parcours : clé du parcours et numéro. */
  pc?: string | undefined;
  pn?: number | undefined;
  minutes: number;
}

/** Les fichiers lus, dans l'ordre d'affichage de l'édition. */
export const FICHIERS = ['actu', 'note', 'energie', 'fond'] as const;

/** Ordre des rubriques dans « Ce matin » : d'abord ce qui se lit vite et ce qui compte le plus. */
const ORDRE: Record<string, number> = { actu: 0, energie: 1, fond: 2, zoom: 3, waw: 4, idees: 5, travail: 6, langue: 7, culture: 8, esprit: 9 };

export function lettres(s: string): string {
  return s
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-|-$/g, '')
    .slice(0, 48);
}

export const idArticle = (date: string, titre: string) => `${date}-${lettres(titre)}`;

const txt = (v: unknown, max = 30000) => (typeof v === 'string' ? v.slice(0, max) : undefined);
const https = (v: unknown) => (typeof v === 'string' && /^https:\/\/[^\s"'<>]+$/.test(v) ? v : undefined);

/** Lit un fichier d'édition et renvoie ses articles, sans les offres. Tout champ inattendu est ignoré. */
export function articlesDe(date: string, w: string, brut: unknown): Article[] {
  const items = brut && typeof brut === 'object' && Array.isArray((brut as { items?: unknown }).items) ? (brut as { items: unknown[] }).items : [];
  const o: Article[] = [];
  for (const it of items) {
    if (!it || typeof it !== 'object') continue;
    const x = it as Record<string, unknown>;
    const t = txt(x.t, 200);
    if (!t || x.c === 'offres') continue;
    const corps = txt(x.x) ?? '';
    const l = Array.isArray(x.l) ? (x.l.filter((z) => Array.isArray(z) && typeof z[0] === 'string' && https(z[1])) as [string, string][]).slice(0, 8) : undefined;
    o.push({
      id: idArticle(date, t),
      date,
      w,
      c: txt(x.c, 20) ?? 'actu',
      g: txt(x.g, 60) ?? '',
      h: txt(x.h, 20) ?? '',
      t,
      x: corps,
      r: txt(x.r, 320),
      n: txt(x.n, 80),
      m: txt(x.m, 240),
      p: txt(x.p, 500),
      q: txt(x.q, 240),
      a: txt(x.a, 320),
      u: https(x.u),
      s: txt(x.s, 80),
      l,
      v: x.v && typeof x.v === 'object' ? (x.v as Schema) : undefined,
      vv: Array.isArray(x.vv) ? (x.vv.filter((z) => z && typeof z === 'object') as Schema[]).slice(0, 3) : undefined,
      rf: Array.isArray(x.rf) ? (x.rf as Article['rf']) : undefined,
      pc: txt(x.pc, 30),
      pn: typeof x.pn === 'number' ? x.pn : undefined,
      minutes: Math.max(1, Math.round(compteMots(corps) / MOTS_PAR_MINUTE)),
    });
  }
  return o;
}

/** Range les articles d'une édition : rubrique, puis ordre du fichier. */
export function ordonne(liste: Article[]): Article[] {
  return liste
    .map((a, i) => ({ a, i }))
    .sort((p, q) => (ORDRE[p.a.c] ?? 9) - (ORDRE[q.a.c] ?? 9) || p.i - q.i)
    .map((z) => z.a);
}

/** Nom court de la rubrique affichée sur la carte. */
export function rubrique(a: Article): string {
  if (a.w === 'note' || a.c === 'energie') return a.g === 'Note complète' || !a.g ? 'Métier' : `Métier · ${a.g}`;
  const noms: Record<string, string> = { actu: 'Actualité', fond: 'Grand format', waw: 'Effet waw', langue: 'Langue', idees: 'Idées', travail: 'Data', culture: 'Culture', zoom: 'Zoom métier', esprit: 'Esprit critique' };
  const nom = noms[a.c] ?? 'Article';
  if (a.c === 'fond' && a.g.startsWith('Parcours')) return a.g.replace(/^Parcours · /, 'Leçon · ').replace(/ · \d+\/\d+$/, '');
  return a.g && a.g !== nom ? `${nom} · ${a.g}` : nom;
}

// ---- Les rubriques de « Ce matin » ----

export const SECTIONS = [
  { cle: 'actu', nom: 'Actualités', sous: 'France, monde, sciences et économie' },
  { cle: 'metier', nom: 'Métier', sous: 'La note énergie et bâtiment du jour' },
  { cle: 'fond', nom: 'À lire au calme', sous: 'Le grand format ou la leçon du jour' },
  { cle: 'bref', nom: 'En bref', sous: 'Effet waw, data, langue' },
] as const;

export type CleSection = (typeof SECTIONS)[number]['cle'];

/** La rubrique de « Ce matin » où ranger un article. */
export function sectionDe(a: Article): CleSection {
  if (a.w === 'note' || a.c === 'energie' || a.c === 'zoom') return 'metier';
  if (a.c === 'actu') return 'actu';
  if (a.c === 'fond' || a.g === 'Notion de la leçon') return 'fond';
  return 'bref';
}

/** L'étiquette courte d'un article à l'intérieur de sa rubrique (« France », « Retour terrain », « Expression »…). */
export function etiquette(a: Article): string {
  if (sectionDe(a) === 'metier') {
    if (a.g && a.g !== 'Note complète') return a.g;
    if (/^l.essentiel/i.test(a.t)) return 'L’essentiel';
    const m = /^(Retour terrain|Recherche|Jargon|Débat|Ailleurs)\b/i.exec(a.t);
    return m ? m[1]!.charAt(0).toUpperCase() + m[1]!.slice(1).toLowerCase() : 'Actualité du métier';
  }
  if (a.c === 'fond' && a.g.startsWith('Parcours')) return a.g.replace(/^Parcours · /, 'Leçon · ').replace(/ · (\d+)\/(\d+)$/, ' · $1 sur $2');
  if (a.c === 'fond') return a.g ? `Grand format · ${a.g}` : 'Grand format';
  return a.g || rubrique(a);
}

/** Les articles d'une édition, groupés par rubrique, dans l'ordre d'affichage ; les rubriques vides sont omises. */
export function parSection(liste: Article[]): { cle: CleSection; nom: string; sous: string; articles: Article[]; minutes: number }[] {
  return SECTIONS.map((s) => {
    const articles = liste.filter((a) => sectionDe(a) === s.cle);
    return { ...s, articles, minutes: articles.reduce((n, a) => n + a.minutes, 0) };
  }).filter((s) => s.articles.length);
}

// ---- État de lecture, gardé sur le téléphone ----

export type Tri = 'lu' | 'tard' | 'non';
export type Avis = 'oui' | 'bof';

export interface Resume {
  t: string;
  r: string;
  h: string;
  c: string;
  w: string;
  rub: string;
  min: number;
}

export interface Etat {
  tri: Record<string, Tri>;
  avis: Record<string, Avis>;
  /** Avancement dans un article long : part lue (0 à 1) et dernier intertitre passé. */
  pos: Record<string, [number, string]>;
  /** Ce qu'il faut pour afficher un article dans la pile sans recharger son édition. */
  vus: Record<string, Resume>;
}

export const CLE_ETAT = 'atelier-lecture';

export function etatVide(): Etat {
  return { tri: {}, avis: {}, pos: {}, vus: {} };
}

export function lisEtat(brut: string | null): Etat {
  const e = etatVide();
  if (!brut) return e;
  try {
    const v = JSON.parse(brut) as Partial<Etat>;
    for (const [k, t] of Object.entries(v.tri ?? {})) if (t === 'lu' || t === 'tard' || t === 'non') e.tri[k] = t;
    for (const [k, a] of Object.entries(v.avis ?? {})) if (a === 'oui' || a === 'bof') e.avis[k] = a;
    for (const [k, p] of Object.entries(v.pos ?? {})) if (Array.isArray(p) && typeof p[0] === 'number' && typeof p[1] === 'string') e.pos[k] = [Math.max(0, Math.min(1, p[0])), p[1].slice(0, 80)];
    for (const [k, r] of Object.entries(v.vus ?? {})) if (r && typeof r === 'object' && typeof (r as Resume).t === 'string') e.vus[k] = r as Resume;
  } catch {
    /* état illisible : on repart de zéro */
  }
  return e;
}

export function resumeDe(a: Article): Resume {
  return { t: a.t, r: a.r ?? '', h: a.h, c: a.c, w: a.w, rub: rubrique(a), min: a.minutes };
}

/** Date AAAA-MM-JJ contenue au début d'un identifiant d'article. */
export const dateDe = (id: string) => id.slice(0, 10);

/** Les articles de la pile, rangés : à reprendre, mis de côté (du plus récent au plus ancien). */
export function pile(e: Etat): { reprendre: string[]; tard: string[] } {
  const reprendre = Object.keys(e.pos).filter((id) => e.pos[id]![0] > 0.04 && e.pos[id]![0] < 0.93 && e.tri[id] !== 'non' && e.vus[id]);
  const tard = Object.keys(e.tri).filter((id) => e.tri[id] === 'tard' && !reprendre.includes(id) && e.vus[id]);
  const recent = (a: string, b: string) => (a < b ? 1 : -1);
  return { reprendre: reprendre.sort(recent), tard: tard.sort(recent) };
}

/** Points d'intérêt : un avis compte plus qu'un tri. */
function points(e: Etat, id: string): number {
  const a = e.avis[id], t = e.tri[id];
  return (a === 'oui' ? 2 : a === 'bof' ? -2 : 0) + (t === 'tard' ? 1 : t === 'non' ? -1 : t === 'lu' && !a ? 0.5 : 0);
}

/** Texte des goûts de la période, à coller dans la réponse au menu du dimanche. */
export function gouts(e: Etat, depuis: string, jusqua: string): string {
  const ids = Object.keys(e.vus).filter((id) => dateDe(id) >= depuis && dateDe(id) <= jusqua && (e.avis[id] || e.tri[id]));
  if (!ids.length) return '';
  const parRub: Record<string, number> = {}, parTheme: Record<string, number> = {};
  for (const id of ids) {
    const r = e.vus[id]!, pt = points(e, id);
    parRub[r.rub.split(' · ')[0]!] = (parRub[r.rub.split(' · ')[0]!] ?? 0) + pt;
    if (r.h) parTheme[themeDe(r.h).nom.toLowerCase()] = (parTheme[themeDe(r.h).nom.toLowerCase()] ?? 0) + pt;
  }
  const tri = (o: Record<string, number>, signe: 1 | -1) => Object.entries(o).filter(([, v]) => v * signe > 0).sort((a, b) => (b[1] - a[1]) * signe).map(([k]) => k);
  const aimes = ids.filter((id) => points(e, id) >= 2).map((id) => e.vus[id]!.t);
  const bof = ids.filter((id) => points(e, id) <= -1).map((id) => e.vus[id]!.t);
  const L: string[] = [`Mes goûts du ${depuis} au ${jusqua} (${ids.length} article${ids.length > 1 ? 's' : ''} noté${ids.length > 1 ? 's' : ''} ou trié${ids.length > 1 ? 's' : ''})`];
  const plus = [...tri(parRub, 1), ...tri(parTheme, 1)], moins = [...tri(parRub, -1), ...tri(parTheme, -1)];
  if (plus.length) L.push(`Plus de : ${plus.join(', ')}`);
  if (moins.length) L.push(`Moins de : ${moins.join(', ')}`);
  if (aimes.length) L.push('Aimés :', ...aimes.slice(0, 12).map((t) => `- ${t}`));
  if (bof.length) L.push('Pas pour moi :', ...bof.slice(0, 12).map((t) => `- ${t}`));
  return L.join('\n');
}
