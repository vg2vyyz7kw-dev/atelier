// « Ta séance » : la prochaine leçon du parcours qui n'a pas encore été faite, et l'avancement.
import { useEffect, useState } from 'preact/hooks';
import { CLE_MEMOIRE, lisFaits } from '../lib/dessin';

interface Etape {
  id: string;
  titre: string;
  accroche: string;
  duree: string;
  materiel: string;
  url: string;
}

interface Props {
  etapes: Etape[];
}

export default function Parcours({ etapes }: Props) {
  const [faites, setFaites] = useState<string[]>([]);

  useEffect(() => {
    try {
      const faits = lisFaits(localStorage.getItem(CLE_MEMOIRE));
      setFaites(etapes.filter((e) => faits[`lecon/${e.id}`]).map((e) => e.id));
    } catch {
      /* mémoire indisponible : on propose simplement la première séance */
    }
  }, [etapes]);

  const suivante = etapes.find((e) => !faites.includes(e.id));
  const rang = suivante ? etapes.indexOf(suivante) + 1 : etapes.length;

  return (
    <section class="seance">
      <p class="etiquette">Ta séance</p>
      {suivante ? (
        <a class="seance-carte" href={suivante.url}>
          <span class="seance-rang">
            Séance {rang} sur {etapes.length}
          </span>
          <b>{suivante.titre}</b>
          <span class="seance-acc">{suivante.accroche}</span>
          <span class="meta">
            {suivante.duree} · {suivante.materiel}
          </span>
        </a>
      ) : (
        <p class="seance-carte">
          <b>Parcours terminé.</b>
          <span class="seance-acc">Les huit séances sont faites. Le mur et les séries prennent le relais.</span>
        </p>
      )}
      <div class="seance-pas" aria-hidden="true">
        {etapes.map((e) => (
          <i key={e.id} class={faites.includes(e.id) ? 'ok' : ''} />
        ))}
      </div>
    </section>
  );
}
