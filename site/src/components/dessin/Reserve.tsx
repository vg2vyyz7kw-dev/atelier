// Ta réserve : des images mises de côté à l'avance, rangées par thème, et la sauvegarde de toutes tes images.
import { useEffect, useState } from 'preact/hooks';
import { cleReserve, ecris, efface, liste, reduis, sauvegardeValide } from '../../lib/photos';
import { THEMES } from '../../lib/themesDessin';
import Vignette from './Vignette';

export default function Reserve() {
  const [imgs, setImgs] = useState<[string, string][] | null>(null);
  const [msg, setMsg] = useState('');
  const charge = () => liste('reserve:').then(setImgs).catch(() => setImgs([]));
  useEffect(() => {
    charge();
  }, []);

  async function ajoute(e: Event, theme: string) {
    const fs = Array.from((e.target as HTMLInputElement).files ?? []);
    setMsg(fs.length > 1 ? `Ajout de ${fs.length} images…` : 'Ajout de l’image…');
    let n = Date.now();
    for (const f of fs) {
      try {
        await ecris(cleReserve(theme, n++), await reduis(f));
      } catch {
        /* image illisible : on passe à la suivante */
      }
    }
    setMsg('');
    charge();
  }

  async function exporte() {
    const tout = Object.fromEntries(await liste(''));
    const blob = new Blob([JSON.stringify({ version: 1, images: tout })], { type: 'application/json' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = `atelier-dessin-sauvegarde-${new Date().toISOString().slice(0, 10)}.json`;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setMsg(`${Object.keys(tout).length} images sauvegardées.`);
  }

  async function importe(e: Event) {
    const f = (e.target as HTMLInputElement).files?.[0];
    if (!f) return;
    try {
      const x: unknown = JSON.parse(await f.text());
      if (!sauvegardeValide(x)) throw new Error('forme');
      for (const [k, v] of Object.entries(x.images)) await ecris(k, v);
      setMsg(`${Object.keys(x.images).length} images restaurées.`);
      charge();
    } catch {
      setMsg('Ce fichier n’est pas une sauvegarde de Dessin.');
    }
  }

  if (!imgs) return <p class="m">Chargement de ta réserve…</p>;
  return (
    <div>
      {THEMES.map((t) => {
        const L = imgs.filter(([k]) => k.startsWith(`reserve:${t.cle}:`));
        return (
          <section class="rs" key={t.cle}>
            <div class="rs-tete"><Vignette theme={t.cle} /><b>{t.nom}</b><span class="m">{L.length || 'vide'}</span></div>
            <div class="rs-grille">
              {L.map(([k, img]) => (
                <span class="rs-it" key={k}><img src={img} alt="" /><button type="button" aria-label="Retirer cette image" onClick={() => efface(k).then(charge)}>×</button></span>
              ))}
              <label class="rs-plus">＋<input type="file" accept="image/*" multiple onChange={(e) => ajoute(e, t.cle)} /></label>
            </div>
          </section>
        );
      })}
      {msg && <p class="m">{msg}</p>}
      <div class="rs-sauve">
        <p class="m">Tes images restent sur ce téléphone. Fais de temps en temps une sauvegarde, pour ne rien perdre si les données de Safari sont effacées.</p>
        <div class="dc-bts">
          <button type="button" class="bt" onClick={exporte}>Sauvegarder mes images</button>
          <label class="bt">Restaurer<input type="file" accept="application/json,.json" onChange={importe} /></label>
        </div>
      </div>
    </div>
  );
}
