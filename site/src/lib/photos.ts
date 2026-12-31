// Les images personnelles de Dessin (image modèle, photo du dessin, réserve par thème).
// Elles restent sur le téléphone, dans la base IndexedDB du navigateur : rien ne part dans le dépôt public.

export const BASE = 'atelier-dessin';
const MAGASIN = 'images';

export const cleModele = (id: string) => `modele:${id}`;
export const cleDessin = (id: string) => `dessin:${id}`;
export const cleReserve = (theme: string, n: number) => `reserve:${theme}:${n}`;
export const prefixeReserve = (theme: string) => `reserve:${theme}:`;

/** Dimensions réduites pour que le plus grand côté ne dépasse pas `max`, sans agrandir. */
export function tailleReduite(l: number, h: number, max: number): { l: number; h: number } {
  const r = Math.min(1, max / Math.max(l, h, 1));
  return { l: Math.max(1, Math.round(l * r)), h: Math.max(1, Math.round(h * r)) };
}

/** Vérifie qu'un contenu de sauvegarde a la bonne forme avant de l'importer. */
export function sauvegardeValide(x: unknown): x is { version: 1; images: Record<string, string> } {
  if (!x || typeof x !== 'object') return false;
  const o = x as { version?: unknown; images?: unknown };
  if (o.version !== 1 || !o.images || typeof o.images !== 'object') return false;
  return Object.entries(o.images as Record<string, unknown>).every(
    ([k, v]) => /^(modele|dessin|reserve):[\w:-]{1,80}$/.test(k) && typeof v === 'string' && v.startsWith('data:image/'),
  );
}

function ouvre(): Promise<IDBDatabase> {
  return new Promise((ok, ko) => {
    const r = indexedDB.open(BASE, 1);
    r.onupgradeneeded = () => r.result.createObjectStore(MAGASIN);
    r.onsuccess = () => ok(r.result);
    r.onerror = () => ko(r.error);
  });
}

async function tx<T>(mode: IDBTransactionMode, f: (m: IDBObjectStore) => IDBRequest<T>): Promise<T> {
  const db = await ouvre();
  return new Promise((ok, ko) => {
    const r = f(db.transaction(MAGASIN, mode).objectStore(MAGASIN));
    r.onsuccess = () => ok(r.result);
    r.onerror = () => ko(r.error);
  });
}

export const lis = (cle: string) => tx<string | undefined>('readonly', (m) => m.get(cle) as IDBRequest<string | undefined>);
export const ecris = (cle: string, image: string) => tx('readwrite', (m) => m.put(image, cle));
export const efface = (cle: string) => tx('readwrite', (m) => m.delete(cle));

/** Toutes les images dont la clé commence par `prefixe`, sous forme [clé, image]. */
export async function liste(prefixe = ''): Promise<[string, string][]> {
  const cles = (await tx<IDBValidKey[]>('readonly', (m) => m.getAllKeys())).map(String).filter((k) => k.startsWith(prefixe)).sort();
  const vals = await Promise.all(cles.map((k) => lis(k)));
  return cles.map((k, i): [string, string] => [k, vals[i] ?? '']).filter(([, v]) => v);
}

/** Lit une photo choisie dans la photothèque, la réduit et la renvoie en JPEG (data URL). */
export function reduis(fichier: File, max = 1400): Promise<string> {
  return new Promise((ok, ko) => {
    const url = URL.createObjectURL(fichier);
    const img = new Image();
    img.onload = () => {
      const t = tailleReduite(img.naturalWidth, img.naturalHeight, max);
      const c = document.createElement('canvas');
      c.width = t.l;
      c.height = t.h;
      const g = c.getContext('2d');
      if (!g) return ko(new Error('canvas'));
      g.drawImage(img, 0, 0, t.l, t.h);
      URL.revokeObjectURL(url);
      ok(c.toDataURL('image/jpeg', 0.82));
    };
    img.onerror = () => {
      URL.revokeObjectURL(url);
      ko(new Error('image illisible'));
    };
    img.src = url;
  });
}
