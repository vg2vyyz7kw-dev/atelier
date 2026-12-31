// La vignette d'un défi : l'image modèle si elle existe, sinon le pictogramme du thème sur sa tache d'aquarelle.
import { themeDe } from '../../lib/themesDessin';

export default function Vignette({ theme, image, grande }: { theme: string; image?: string | undefined; grande?: boolean }) {
  const t = themeDe(theme);
  if (image) return <span class={grande ? 'dv dv-g dv-img' : 'dv dv-img'}><img src={image} alt="" /></span>;
  return (
    <span class={`dv mi-${t.tache}${grande ? ' dv-g' : ''}`}>
      <span class="mp">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d={t.trace} /></svg>
      </span>
    </span>
  );
}
