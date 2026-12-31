// Le texte d'un article : intertitres, listes, paragraphes, et les schémas placés dans le texte.
import type { Schema as S } from '../../lib/apprendre';
import Schema from './Schema';

export default function Corps({ x, vv }: { x: string; vv?: S[] | undefined }) {
  const blocs: preact.JSX.Element[] = [];
  let liste: string[] = [];
  const ferme = () => {
    if (liste.length) blocs.push(<ul key={`u${blocs.length}`}>{liste.map((l, i) => <li key={i}>{l}</li>)}</ul>);
    liste = [];
  };
  x.split('\n').forEach((ligne, i) => {
    const l = ligne.trim();
    if (!l) return ferme();
    const sch = /^\[schéma (\d)\]$/.exec(l);
    if (sch) {
      ferme();
      blocs.push(<Schema key={`s${i}`} s={vv?.[Number(sch[1]) - 1]} />);
    } else if (l.startsWith('## ')) {
      ferme();
      blocs.push(<h4 key={`h${i}`} data-it={l.slice(3)}>{l.slice(3)}</h4>);
    } else if (l.startsWith('- ')) liste.push(l.slice(2));
    else {
      ferme();
      blocs.push(<p key={`p${i}`}>{l}</p>);
    }
  });
  ferme();
  return <div class="ar-corps">{blocs}</div>;
}
