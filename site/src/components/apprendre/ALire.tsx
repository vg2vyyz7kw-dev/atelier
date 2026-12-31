// « À lire » : la pile. Ce qui est à reprendre, ce qui est mis de côté, ce qui n'est pas encore trié,
// et tes goûts de la semaine à copier pour orienter les prochaines éditions.
import { useEffect, useState } from 'preact/hooks';
import { dateDe, gouts, pile, resumeDe, type Etat, type Resume } from '../../lib/apprendre';
import { chargeJour, derniersJours, ecrisEtat, lisEtatLocal, quand } from '../../lib/editions';
import { lundiDe } from '../../lib/semaines';

const base = import.meta.env.BASE_URL;
const lien = (id: string) => `${base}apprendre/article/?id=${encodeURIComponent(id)}`;

function Ligne({ id, r, sous, pale }: { id: string; r: Resume; sous: string; pale?: boolean }) {
  return (
    <a class={`li${pale ? ' dim' : ''}`} href={lien(id)}>
      <span class="tx"><span class="rub">{r.rub}</span><b>{r.t}</b><span class="m cm-sm">{sous}</span></span>
      <span class="go">›</span>
    </a>
  );
}

export default function ALire() {
  const [etat, setEtat] = useState<Etat>(lisEtatLocal);
  const [nonTries, setNonTries] = useState<string[] | null>(null);
  const [copie, setCopie] = useState('');

  useEffect(() => {
    // Les trois dernières éditions : ce qui n'a pas été trié y reste visible, puis part dans la bibliothèque.
    // L'édition du jour est dans Ce matin : ici, seulement les deux jours précédents.
    const jours = derniersJours(3).slice(1);
    Promise.all(jours.map(chargeJour)).then((L) => {
      const e = lisEtatLocal();
      const ids: string[] = [];
      for (const a of L.flat()) {
        e.vus[a.id] ??= resumeDe(a);
        if (!e.tri[a.id] && !e.pos[a.id]) ids.push(a.id);
      }
      ecrisEtat(e);
      setEtat(e);
      setNonTries(ids);
    });
  }, []);

  const p = pile(etat);
  const debut = lundiDe(new Date()), fin = derniersJours(1)[0]!;
  const texte = gouts(etat, debut, fin);

  async function copier() {
    try {
      await navigator.clipboard.writeText(texte);
      setCopie('Copié. Colle-le dimanche en réponse au menu de la semaine.');
    } catch {
      setCopie('Sélectionne le texte ci-dessous et copie-le.');
    }
  }

  const reste = (id: string) => {
    const j = Math.round((Date.parse(derniersJours(1)[0]!) - Date.parse(dateDe(id))) / 864e5);
    return j >= 2 ? ' · part demain en bibliothèque' : '';
  };

  return (
    <div>
      {p.reprendre.length > 0 && <p class="titre-m">À reprendre</p>}
      {p.reprendre.map((id) => {
        const r = etat.vus[id]!, [f, it] = etat.pos[id]!;
        return (
          <a class="ca rep" href={lien(id)} key={id}>
            <span class="ca-h"><span class="rub">{r.rub}</span><span class="mn">reste {Math.max(1, Math.round(r.min * (1 - f)))} min</span></span>
            <b>{r.t}</b>
            <span class="cm-prog"><u style={{ width: `${f * 100}%` }} /></span>
            <span class="m cm-sm">{it ? `Arrêté à « ${it} » · reprendre ›` : 'Reprendre ›'}</span>
          </a>
        );
      })}
      <p class="titre-m">Mis de côté · {p.tard.length}</p>
      {p.tard.length ? p.tard.map((id) => <Ligne key={id} id={id} r={etat.vus[id]!} sous={`${quand(dateDe(id))} · ${etat.vus[id]!.min} min`} />) : <p class="m">Rien pour l’instant. Touche « Plus tard » sur un article de Ce matin pour le garder ici.</p>}
      {nonTries && nonTries.length > 0 && (
        <details class="nt-d">
          <summary class="titre-m">Pas encore trié des jours précédents · {nonTries.length}</summary>
          {nonTries.map((id) => <Ligne key={id} id={id} r={etat.vus[id]!} sous={`${quand(dateDe(id))} · ${etat.vus[id]!.min} min${reste(id)}`} pale />)}
        </details>
      )}
      <section class="gt">
        <p class="titre-m">Tes goûts de la semaine</p>
        {texte ? (
          <>
            <pre class="gt-t">{texte}</pre>
            <div class="dc-bts"><button type="button" class="bt p" onClick={copier}>Copier mes goûts de la semaine</button></div>
            {copie && <p class="m cm-sm">{copie}</p>}
          </>
        ) : (
          <p class="m">Note les articles (« Intéressant » ou « Bof » en fin d’article) et trie-les : tes goûts apparaîtront ici, prêts à copier pour le menu du dimanche.</p>
        )}
      </section>
    </div>
  );
}
