// Ta galerie : chaque défi dessiné, ton dessin à côté de l'image modèle.
import { useEffect, useState } from 'preact/hooks';
import { cleDessin, cleModele, liste } from '../../lib/photos';
import { themeDe } from '../../lib/themesDessin';
import Vignette from './Vignette';

interface Defi {
  id: string;
  theme: string;
  titre: string;
  libelle: string;
}

export default function Galerie({ defis }: { defis: Defi[] }) {
  const [imgs, setImgs] = useState<Record<string, string> | null>(null);
  useEffect(() => {
    Promise.all([liste('modele:'), liste('dessin:')])
      .then(([a, b]) => setImgs(Object.fromEntries([...a, ...b])))
      .catch(() => setImgs({}));
  }, []);
  if (!imgs) return <p class="m">Chargement de ta galerie…</p>;
  const faits = defis.filter((d) => imgs[cleDessin(d.id)]);
  if (!faits.length)
    return <p class="m vide">Ta galerie se remplira au fil des défis : ajoute la photo de ton dessin sur un défi, elle apparaîtra ici à côté de l’image modèle.</p>;
  return (
    <div class="gal">
      {faits.map((d) => (
        <a class="gal-it" href={`../#d-${d.id}`} key={d.id}>
          <span class="gal-paire">
            <Vignette theme={d.theme} image={imgs[cleModele(d.id)]} />
            <span class="dv dv-img"><img src={imgs[cleDessin(d.id)]} alt="" /></span>
          </span>
          <span class="dc-k">{themeDe(d.theme).nom} · {d.libelle}</span>
          <b>{d.titre}</b>
        </a>
      ))}
    </div>
  );
}
