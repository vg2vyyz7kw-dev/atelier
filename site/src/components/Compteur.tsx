// Petit composant interactif, écrit avec Preact.
// Il sert de témoin sur la page d'essai : s'il s'affiche et compte, les composants
// interactifs du futur site (plan, lecteur de séance, quiz) fonctionneront sur ce téléphone.
import { useEffect, useState } from 'preact/hooks';

interface Props {
  /** Identifiant de la ligne de la page d'essai à passer à « oui » quand le composant démarre. */
  temoin: string;
}

export default function Compteur({ temoin }: Props) {
  const [n, setN] = useState(0);

  useEffect(() => {
    const ligne = document.getElementById(temoin);
    if (ligne) {
      ligne.setAttribute('data-etat', 'oui');
      ligne.textContent = 'oui';
    }
  }, [temoin]);

  return (
    <p>
      <button type="button" class="bouton" onClick={() => setN(n + 1)}>
        Touche-moi
      </button>{' '}
      <span>
        {n === 0 ? 'Le compteur doit monter à chaque toucher.' : `Touché ${n} fois : ça marche.`}
      </span>
    </p>
  );
}
