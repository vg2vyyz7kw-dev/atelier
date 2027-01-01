// Les parcours de leçons : où tu en es dans chacun, les leçons déjà écrites (à lire) et celles à venir.
import { useEffect, useState } from 'preact/hooks';
import { chargeJour, chargeParcours, derniersJours, ecrisEtat, jourLong, lisEtatLocal, type Programme } from '../../lib/editions';
import { resumeDe } from '../../lib/apprendre';

const base = import.meta.env.BASE_URL;

export default function Parcours({ court }: { court?: boolean }) {
  const [prog, setProg] = useState<Programme | null>();
  const [ids, setIds] = useState<Record<string, string>>({});
  const auj = derniersJours(1)[0]!;

  useEffect(() => {
    chargeParcours().then(async (p) => {
      setProg(p);
      if (!p) return;
      // Retrouve l'article de chaque leçon déjà parue, pour pouvoir l'ouvrir.
      const parues = p.parcours.flatMap((x) => x.lecons.filter((l) => l.date <= auj).map((l) => ({ cle: x.cle, ...l })));
      const trouve: Record<string, string> = {};
      const e = lisEtatLocal();
      await Promise.all(
        parues.map(async (l) => {
          const a = (await chargeJour(l.date)).find((z) => z.pc === l.cle && z.pn === l.n);
          if (a) {
            trouve[`${l.cle}-${l.n}`] = a.id;
            e.vus[a.id] ??= resumeDe(a);
          }
        }),
      );
      ecrisEtat(e);
      setIds(trouve);
    });
  }, []);

  if (prog === undefined) return court ? null : <p class="m">Chargement des parcours…</p>;
  if (!prog) return court ? null : <p class="m">Les parcours ne sont pas disponibles pour l’instant.</p>;
  const etat = lisEtatLocal();
  const lu = (id?: string) => Boolean(id && (etat.tri[id] === 'lu' || etat.avis[id]));
  // Un parcours est « en cours » s'il a commencé et n'est pas fini ; sinon « à venir » ou « terminé ».
  const liste = prog.parcours.map((p) => {
    const parues = p.lecons.filter((l) => l.date <= auj);
    const prochaine = p.lecons.find((l) => l.date > auj);
    return { p, parues, prochaine, encours: parues.length > 0 && Boolean(prochaine) };
  });

  if (court) {
    const actifs = liste.filter((x) => x.encours);
    if (!actifs.length) return null;
    return (
      <a class="pc-court" href={`${base}apprendre/parcours/`}>
        <span class="rub">Tes parcours</span>
        {actifs.map(({ p, parues, prochaine }) => (
          <span class="pc-l" key={p.cle}><b>{p.nom}</b><span class="m cm-sm">leçon {parues.length} sur {p.lecons.length}{prochaine ? ` · prochaine ${jourLong(prochaine.date).toLowerCase()}` : ''}</span></span>
        ))}
        <span class="pc-v">Voir tous les parcours ›</span>
      </a>
    );
  }

  return (
    <div>
      {liste.sort((a, b) => Number(b.encours) - Number(a.encours) || (a.p.lecons[0]!.date < b.p.lecons[0]!.date ? -1 : 1)).map(({ p, parues, prochaine, encours }) => {
        const piste = prog.pistes[p.piste];
        return (
          <details class="pc" key={p.cle} open={encours}>
            <summary>
              <span class="rub">{piste ? `${piste.nom} · le ${piste.jour}` : p.piste}</span>
              <b>{p.nom}</b>
              <span class="cm-prog"><u style={{ width: `${(parues.length / p.lecons.length) * 100}%` }} /></span>
              <span class="m cm-sm">{parues.length ? `${parues.length} leçon${parues.length > 1 ? 's' : ''} sur ${p.lecons.length}` : `${p.lecons.length} leçons · commence ${jourLong(p.lecons[0]!.date).toLowerCase()}`}{prochaine && parues.length ? ` · prochaine ${jourLong(prochaine.date).toLowerCase()}` : ''}</span>
            </summary>
            <ol class="pc-lecons">
              {p.lecons.map((l) => {
                const id = ids[`${p.cle}-${l.n}`];
                const corps = <><span class="pc-n">{l.n}</span><span class="pc-tx"><b>{l.titre}</b><span class="m cm-sm">{l.date <= auj ? (id ? (lu(id) ? 'lue' : 'à lire') : 'parue') : jourLong(l.date).toLowerCase()}</span></span></>;
                return <li key={l.n} class={l.date > auj ? 'av' : lu(id) ? 'lu' : ''}>{id ? <a href={`${base}apprendre/article/?id=${encodeURIComponent(id)}`}>{corps}<span class="go">›</span></a> : <span class="pc-ligne">{corps}</span>}</li>;
              })}
            </ol>
          </details>
        );
      })}
    </div>
  );
}
