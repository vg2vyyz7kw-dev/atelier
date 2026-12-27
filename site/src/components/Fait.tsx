// Bouton « C'est fait » d'un défi ou d'une leçon. L'état reste sur le téléphone.
import { useEffect, useState } from 'preact/hooks';
import { CLE_MEMOIRE, lisFaits } from '../lib/dessin';

interface Props {
  /** Identifiant gardé en mémoire, par exemple « defi/oleron-le-phare ». */
  cle: string;
}

function aujourdhui(): string {
  const d = new Date();
  const deux = (n: number) => String(n).padStart(2, '0');
  return `${d.getFullYear()}-${deux(d.getMonth() + 1)}-${deux(d.getDate())}`;
}

export default function Fait({ cle }: Props) {
  const [fait, setFait] = useState(false);

  // La mémoire du téléphone n'existe que dans le navigateur : on la lit après l'affichage.
  useEffect(() => {
    try {
      setFait(Boolean(lisFaits(localStorage.getItem(CLE_MEMOIRE))[cle]));
    } catch {
      /* mémoire indisponible : le bouton reste utilisable pour cette visite */
    }
  }, [cle]);

  function bascule() {
    const suivant = !fait;
    setFait(suivant);
    try {
      const faits = lisFaits(localStorage.getItem(CLE_MEMOIRE));
      if (suivant) faits[cle] = aujourdhui();
      else delete faits[cle];
      localStorage.setItem(CLE_MEMOIRE, JSON.stringify(faits));
    } catch {
      /* mémoire pleine ou interdite : rien de grave, l'état n'est simplement pas gardé */
    }
  }

  return (
    <button type="button" class="cta" aria-pressed={fait} onClick={bascule}>
      {fait ? '✓ Fait' : 'C’est fait'}
    </button>
  );
}
