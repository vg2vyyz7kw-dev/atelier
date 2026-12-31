// Un défi de la semaine : la carte, et en la touchant la consigne, l'astuce et les images à ajouter.
import { useEffect, useState } from 'preact/hooks';
import { CLE_MEMOIRE, lisFaits } from '../../lib/dessin';
import { cleDessin, cleModele, ecris, efface, liste, lis, prefixeReserve, reduis } from '../../lib/photos';
import { themeDe } from '../../lib/themesDessin';
import Vignette from './Vignette';

interface Props {
  id: string;
  theme: string;
  titre: string;
  duree: number;
  consigne: string;
  astuce: string;
  chercher: string;
}

function aujourdhui(): string {
  const d = new Date();
  const deux = (n: number) => String(n).padStart(2, '0');
  return `${d.getFullYear()}-${deux(d.getMonth() + 1)}-${deux(d.getDate())}`;
}

export default function DefiCarte(p: Props) {
  const t = themeDe(p.theme);
  const [ouvert, setOuvert] = useState(false);
  const [modele, setModele] = useState<string>();
  const [dessin, setDessin] = useState<string>();
  const [reserve, setReserve] = useState<[string, string][] | null>(null);
  const [fait, setFait] = useState(false);
  const [msg, setMsg] = useState('');

  useEffect(() => {
    lis(cleModele(p.id)).then(setModele).catch(() => {});
    lis(cleDessin(p.id)).then(setDessin).catch(() => {});
    try {
      setFait(Boolean(lisFaits(localStorage.getItem(CLE_MEMOIRE))[`defi/${p.id}`]));
    } catch {
      /* mémoire indisponible */
    }
    if (location.hash === `#d-${p.id}`) setOuvert(true);
  }, [p.id]);

  async function ajoute(e: Event, quoi: 'modele' | 'dessin') {
    const f = (e.target as HTMLInputElement).files?.[0];
    if (!f) return;
    setMsg('Ajout de l’image…');
    try {
      const img = await reduis(f);
      await ecris(quoi === 'modele' ? cleModele(p.id) : cleDessin(p.id), img);
      if (quoi === 'modele') setModele(img);
      else {
        setDessin(img);
        marque(true);
      }
      setMsg('');
    } catch {
      setMsg('Cette image n’a pas pu être ajoutée. Essaie une autre photo.');
    }
  }

  async function ouvreReserve() {
    setReserve(await liste(prefixeReserve(p.theme)).catch(() => []));
  }

  async function choisit(img: string) {
    await ecris(cleModele(p.id), img);
    setModele(img);
    setReserve(null);
  }

  async function retire(quoi: 'modele' | 'dessin') {
    await efface(quoi === 'modele' ? cleModele(p.id) : cleDessin(p.id));
    if (quoi === 'modele') setModele(undefined);
    else setDessin(undefined);
  }

  function marque(v: boolean) {
    setFait(v);
    try {
      const faits = lisFaits(localStorage.getItem(CLE_MEMOIRE));
      if (v) faits[`defi/${p.id}`] = aujourdhui();
      else delete faits[`defi/${p.id}`];
      localStorage.setItem(CLE_MEMOIRE, JSON.stringify(faits));
    } catch {
      /* rien de grave */
    }
  }

  const pinterest = `https://www.pinterest.fr/search/pins/?q=${encodeURIComponent(p.chercher)}`;

  return (
    <article class={`dc${fait ? ' fait' : ''}`} id={`d-${p.id}`}>
      <button type="button" class="dc-tete" aria-expanded={ouvert} onClick={() => setOuvert(!ouvert)}>
        <Vignette theme={p.theme} image={modele} />
        <span class="dc-tx">
          <span class="dc-k">{t.nom}{fait ? ' · fait' : ''}</span>
          <b>{p.titre}</b>
          <span class="dc-m">{p.duree} min · {modele ? 'image prête' : '＋ ajouter une image'}</span>
        </span>
      </button>
      {ouvert && (
        <div class="dc-corps">
          {modele && <Vignette theme={p.theme} image={modele} grande />}
          <p class="dc-consigne">{p.consigne}</p>
          <div class="dc-astuce"><span>L’astuce</span><p>{p.astuce}</p></div>
          <p class="dc-chercher">À chercher : <a href={pinterest} target="_blank" rel="noopener">« {p.chercher} » sur Pinterest ›</a></p>
          <div class="dc-bts">
            <label class="bt">{modele ? 'Changer l’image' : 'Image modèle'}<input type="file" accept="image/*" onChange={(e) => ajoute(e, 'modele')} /></label>
            <button type="button" class="bt" onClick={ouvreReserve}>Depuis ma réserve</button>
          </div>
          {reserve && (
            <div class="dc-reserve">
              {reserve.length ? reserve.map(([k, img]) => <button type="button" key={k} onClick={() => choisit(img)}><img src={img} alt="" /></button>) : <p class="m">Ta réserve « {t.nom} » est vide. Ajoute des images dans l’écran Réserve.</p>}
            </div>
          )}
          <div class="dc-bts">
            <label class="bt p">{dessin ? 'Changer la photo de mon dessin' : 'Photo de mon dessin'}<input type="file" accept="image/*" onChange={(e) => ajoute(e, 'dessin')} /></label>
            <button type="button" class="bt" onClick={() => marque(!fait)}>{fait ? 'Pas encore fait' : 'C’est fait'}</button>
          </div>
          {dessin && <div class="dc-paire"><Vignette theme={p.theme} image={modele} /><span class="dv dv-img"><img src={dessin} alt="Mon dessin" /></span></div>}
          {(modele || dessin) && (
            <p class="dc-retire">
              {modele && <button type="button" onClick={() => retire('modele')}>Retirer l’image modèle</button>}
              {dessin && <button type="button" onClick={() => retire('dessin')}>Retirer la photo du dessin</button>}
            </p>
          )}
          {msg && <p class="m">{msg}</p>}
        </div>
      )}
    </article>
  );
}
