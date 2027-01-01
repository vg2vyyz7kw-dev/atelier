// « Ce matin » : l'édition en version courte, à trier d'un geste (lire, plus tard, pas pour moi).
import { useEffect, useState } from 'preact/hooks';
import { etiquette, parSection, resumeDe, type Article, type CleSection, type Etat, type Tri } from '../../lib/apprendre';
import Parcours from './Parcours';
import { chargeJour, derniereEdition, derniersJours, ecrisEtat, jourLong, lisEtatLocal } from '../../lib/editions';

const base = import.meta.env.BASE_URL;

export default function CeMatin() {
  const [date, setDate] = useState<string>();
  const [articles, setArticles] = useState<Article[] | null>(null);
  const [etat, setEtat] = useState<Etat>(lisEtatLocal);
  const [filtre, setFiltre] = useState<CleSection | 'tout'>('tout');

  useEffect(() => {
    derniereEdition().then((e) => {
      if (!e) return setArticles([]);
      setDate(e.date);
      setArticles(e.articles);
    });
  }, []);

  useEffect(() => {
    if (!articles?.length) return;
    // Garde un résumé de chaque article vu : la pile pourra l'afficher plus tard sans recharger l'édition.
    const e = lisEtatLocal();
    for (const a of articles) e.vus[a.id] = resumeDe(a);
    ecrisEtat(e);
    setEtat(e);
  }, [articles]);

  async function change(sens: number) {
    if (!date) return;
    const jours = derniersJours(10);
    let i = jours.indexOf(date) - sens;
    while (i >= 0 && i < jours.length) {
      const a = await chargeJour(jours[i]!);
      if (a.length) {
        setDate(jours[i]);
        setArticles(a);
        return;
      }
      i -= sens;
    }
  }

  function trie(a: Article, t: Tri) {
    const e = lisEtatLocal();
    if (e.tri[a.id] === t && t !== 'lu') delete e.tri[a.id];
    else e.tri[a.id] = t;
    e.vus[a.id] = resumeDe(a);
    ecrisEtat(e);
    setEtat(e);
    if (t === 'lu') location.href = `${base}apprendre/article/?id=${encodeURIComponent(a.id)}`;
  }

  if (!articles) return <p class="m">Chargement de l’édition…</p>;
  if (!articles.length) return <p class="m">Pas d’édition ces sept derniers jours.</p>;
  const tries = articles.filter((a) => etat.tri[a.id]).length;
  const jours = derniersJours(10);
  const sections = parSection(articles);
  return (
    <div>
      <div class="cm-tete">
        <button type="button" class="cm-fl" aria-label="Édition précédente" onClick={() => change(-1)} disabled={date === jours[jours.length - 1]}>‹</button>
        <div>
          <p class="ov ov-a">{date ? jourLong(date) : ''}</p>
          <h2 class="titre-d">{date === jours[0] ? 'Ce matin' : 'Édition passée'}</h2>
        </div>
        <button type="button" class="cm-fl" aria-label="Édition suivante" onClick={() => change(1)} disabled={date === jours[0]}>›</button>
      </div>
      <p class="m">Chaque article tient en trois lignes. Pour chacun : <b>Lire</b>, le garder pour <b>plus tard</b>, ou passer.</p>
      <div class="cm-prog"><u style={{ width: `${(tries / articles.length) * 100}%` }} /></div>
      <p class="m cm-sm">{tries} trié{tries > 1 ? 's' : ''} sur {articles.length}</p>
      <Parcours court />
      <div class="cm-chips" role="tablist">
        <button type="button" aria-pressed={filtre === 'tout'} onClick={() => setFiltre('tout')}>Tout · {articles.length}</button>
        {sections.map((sec) => (
          <button type="button" key={sec.cle} aria-pressed={filtre === sec.cle} onClick={() => setFiltre(sec.cle)}>{sec.nom} · {sec.articles.length}</button>
        ))}
      </div>
      {sections.filter((sec) => filtre === 'tout' || filtre === sec.cle).map((sec) => (
        <section class={`cm-sec cm-${sec.cle}`} key={sec.cle}>
          <div class="cm-st">
            <h3>{sec.nom}</h3>
            <span>{sec.articles.filter((a) => etat.tri[a.id]).length}/{sec.articles.length} · {sec.minutes} min</span>
          </div>
          <p class="m cm-sm">{sec.sous}</p>
        {sec.articles.map((a) => {
        const t = etat.tri[a.id];
        return (
          <article class={`ca${t === 'non' ? ' pale' : ''}`} key={a.id}>
            <a class="ca-lien" href={`${base}apprendre/article/?id=${encodeURIComponent(a.id)}`}>
              <span class="ca-h">
                <span class="rub">{etiquette(a)}</span>
                <span class="mn">{a.minutes} min</span>
                {t === 'tard' && <span class="tag t">Mis de côté</span>}
                {t === 'non' && <span class="tag n">Pas pour moi</span>}
                {t === 'lu' && <span class="tag l">Lu</span>}
              </span>
              <b>{a.t}</b>
              {a.r && <span class="ca-r">{a.r}</span>}
              {a.n && <span class="ca-n">{a.n}</span>}
            </a>
            <div class="tri">
              <button type="button" class="l" onClick={() => trie(a, 'lu')}>Lire</button>
              <button type="button" aria-pressed={t === 'tard'} onClick={() => trie(a, 'tard')}>{t === 'tard' ? '✓ De côté' : '＋ Plus tard'}</button>
              <button type="button" class="x" aria-pressed={t === 'non'} onClick={() => trie(a, 'non')}>Pas pour moi</button>
            </div>
          </article>
        );
        })}
        </section>
      ))}
      <p class="cm-pied"><a href={`${base}apprendre/parcours/`}>Tous tes parcours de leçons ›</a></p>
    </div>
  );
}
