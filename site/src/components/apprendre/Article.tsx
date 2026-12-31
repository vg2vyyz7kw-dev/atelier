// Un article : l'essentiel en 30 secondes, puis le texte entier si on le veut, et ton avis à la fin.
import { useEffect, useRef, useState } from 'preact/hooks';
import { dateDe, resumeDe, rubrique, type Article as A, type Avis } from '../../lib/apprendre';
import { chargeJour, ecrisEtat, lisEtatLocal } from '../../lib/editions';
import Corps from './Corps';
import Schema from './Schema';

const base = import.meta.env.BASE_URL;

export default function Article() {
  const [a, setA] = useState<A | null | undefined>();
  const [suivant, setSuivant] = useState<string>();
  const [entier, setEntier] = useState(false);
  const [avis, setAvis] = useState<Avis>();
  const [rep, setRep] = useState(false);
  const corps = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const id = new URLSearchParams(location.search).get('id') ?? '';
    chargeJour(dateDe(id)).then((L) => {
      const x = L.find((z) => z.id === id) ?? null;
      setA(x);
      if (!x) return;
      const e = lisEtatLocal();
      e.vus[x.id] = resumeDe(x);
      ecrisEtat(e);
      setAvis(e.avis[x.id]);
      const reste = L.filter((z) => z.id !== id && !e.tri[z.id]);
      setSuivant(reste[0]?.id);
      const pos = e.pos[x.id];
      if (pos && pos[0] > 0.04) setEntier(true);
    });
  }, []);

  // Reprend là où tu t'étais arrêté, puis retient ton avancement pendant la lecture.
  useEffect(() => {
    if (!entier || !a || !corps.current) return;
    const el = corps.current;
    const pos = lisEtatLocal().pos[a.id];
    if (pos && pos[0] > 0.04) {
      const titres = Array.from(el.querySelectorAll('h4'));
      const h = titres.find((t) => t.getAttribute('data-it') === pos[1]);
      const y = h ? h.getBoundingClientRect().top + scrollY - 70 : el.offsetTop + el.offsetHeight * pos[0] - 120;
      scrollTo(0, Math.max(0, y));
    }
    let attente = 0;
    const note = () => {
      clearTimeout(attente);
      attente = window.setTimeout(() => {
        const r = el.getBoundingClientRect();
        const f = Math.max(0, Math.min(1, (innerHeight * 0.6 - r.top) / Math.max(1, r.height)));
        const passe = Array.from(el.querySelectorAll('h4')).filter((t) => t.getBoundingClientRect().top < innerHeight * 0.4).pop();
        const e = lisEtatLocal();
        e.pos[a.id] = [f, passe?.getAttribute('data-it') ?? ''];
        if (f > 0.9 && !e.tri[a.id]) e.tri[a.id] = 'lu';
        ecrisEtat(e);
      }, 250);
    };
    addEventListener('scroll', note, { passive: true });
    return () => removeEventListener('scroll', note);
  }, [entier, a]);

  function donne(v: Avis) {
    if (!a) return;
    const e = lisEtatLocal();
    if (e.avis[a.id] === v) delete e.avis[a.id];
    else e.avis[a.id] = v;
    e.tri[a.id] = e.tri[a.id] === 'non' && v === 'oui' ? 'lu' : e.tri[a.id] ?? 'lu';
    ecrisEtat(e);
    setAvis(e.avis[a.id]);
  }

  function compris() {
    if (!a) return;
    const e = lisEtatLocal();
    if (!e.tri[a.id] || e.tri[a.id] === 'tard') e.tri[a.id] = 'lu';
    ecrisEtat(e);
    location.href = suivant ? `${base}apprendre/article/?id=${encodeURIComponent(suivant)}` : `${base}apprendre/`;
  }

  function plusTard() {
    if (!a) return;
    const e = lisEtatLocal();
    e.tri[a.id] = 'tard';
    ecrisEtat(e);
    location.href = `${base}apprendre/`;
  }

  if (a === undefined) return <p class="m">Chargement de l’article…</p>;
  if (a === null) return <p class="m">Cet article n’est plus disponible ici. <a href={`${base}bibliotheque/`}>Cherche-le dans la bibliothèque ›</a></p>;
  return (
    <div>
      <div class="vab"><a class="lnk" href={`${base}apprendre/`}>‹ Ce matin</a><button type="button" class="lnk v" onClick={plusTard}>＋ Plus tard</button></div>
      <p class="ov ov-a">{rubrique(a)} · {a.minutes} min</p>
      <h2 class="titre-d ar-t">{a.t}</h2>
      {(a.r || a.n || a.m) && (
        <div class="ess">
          <span class="k">L’essentiel en 30 secondes</span>
          {a.r && <p class="ess-r">{a.r}</p>}
          {a.n && <p class="ess-n">{a.n}</p>}
          {a.m && <p class="ess-m"><b>Pour s’en souvenir</b>{a.m}</p>}
        </div>
      )}
      {!entier ? (
        <>
          <div class="dc-bts">
            <button type="button" class="bt p" onClick={() => setEntier(true)}>Lire en entier · {a.minutes} min</button>
            <button type="button" class="bt" onClick={compris}>J’ai compris, suivant ›</button>
          </div>
          <div class="ar-apercu"><Corps x={a.x.split('\n').slice(0, 4).join('\n')} /></div>
        </>
      ) : (
        <div ref={corps}>
          <Schema s={a.v} />
          <Corps x={a.x} vv={a.vv} />
          {a.p && <div class="ar-recul"><span class="k">Prendre du recul</span><p>{a.p}</p></div>}
          {a.q && (
            <div class="ar-q">
              <span class="k">Pour te tester</span>
              <p>{a.q}</p>
              {rep ? <p class="ar-a">{a.a}</p> : <button type="button" class="lnk v" onClick={() => setRep(true)}>Voir la réponse</button>}
            </div>
          )}
          {a.rf && a.rf.length > 0 && (
            <div class="ar-src">
              <span class="k">Pour aller plus loin</span>
              <ul>{a.rf.map((r, i) => <li key={i}>{r.u ? <a href={r.u} target="_blank" rel="noopener">{r.t}</a> : r.t}{r.a ? `, ${r.a}` : ''}{r.y ? ` (${r.y})` : ''}{r.w ? ` : ${r.w}` : ''}</li>)}</ul>
            </div>
          )}
          {(a.u || a.l?.length) && (
            <div class="ar-src">
              <span class="k">Sources</span>
              <ul>
                {a.u && <li><a href={a.u} target="_blank" rel="noopener">{a.s || 'Source principale'}</a></li>}
                {(a.l ?? []).map(([t, u], i) => <li key={i}><a href={u} target="_blank" rel="noopener">{t}</a></li>)}
              </ul>
            </div>
          )}
        </div>
      )}
      <div class="ar-avis">
        <p>Cet article t’a plu ?</p>
        <div class="dc-bts">
          <button type="button" class="bt" aria-pressed={avis === 'oui'} onClick={() => donne('oui')}>{avis === 'oui' ? '✓ Intéressant' : 'Intéressant'}</button>
          <button type="button" class="bt" aria-pressed={avis === 'bof'} onClick={() => donne('bof')}>{avis === 'bof' ? '✓ Bof' : 'Bof'}</button>
        </div>
        <div class="dc-bts"><button type="button" class="bt p" onClick={compris}>{suivant ? 'Article suivant ›' : 'Retour à Ce matin'}</button></div>
      </div>
    </div>
  );
}
