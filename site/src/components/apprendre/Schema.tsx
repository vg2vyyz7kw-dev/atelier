// Un schéma de la veille, dessiné à partir de ses données : barres, courbe, part, frise, étapes, comparaison.
import type { Schema as S } from '../../lib/apprendre';

const num = (v: unknown) => (typeof v === 'number' && isFinite(v) ? v : null);
const str = (v: unknown) => (typeof v === 'string' ? v : '');
const fmt = (v: number) => v.toLocaleString('fr-FR', { maximumFractionDigits: 1 });

export default function Schema({ s }: { s?: S | undefined }) {
  if (!s || typeof s !== 'object') return null;
  const titre = str(s.title).slice(0, 90);
  const data = Array.isArray(s.data) ? s.data : [];
  let corps = null;
  if (s.type === 'bar') {
    const L = data.filter((r): r is [string, number] => Array.isArray(r) && num(r[1]) !== null && (r[1] as number) >= 0).slice(0, 6);
    const mx = Math.max(...L.map((r) => r[1]), 1);
    corps = (
      <div class="sc-bar">
        {L.map(([k, v]) => (
          <div class="sc-l" key={k}><span class="sc-k">{str(k).slice(0, 40)}</span><span class="sc-b"><i style={{ width: `${(v / mx) * 100}%` }} /></span><span class="sc-v">{fmt(v)}</span></div>
        ))}
      </div>
    );
  } else if (s.type === 'line') {
    const L = data.filter((r): r is [string, number] => Array.isArray(r) && num(r[1]) !== null).slice(0, 14);
    if (L.length >= 2) {
      const vs = L.map((r) => r[1]), mn = Math.min(...vs), mx = Math.max(...vs), W = 300, H = 120;
      const pts = L.map((r, i) => [10 + (i * (W - 20)) / (L.length - 1), H - 18 - ((r[1] - mn) / (mx - mn || 1)) * (H - 36)] as const);
      corps = (
        <svg class="sc-svg" viewBox={`0 0 ${W} ${H}`} role="img" aria-label={titre}>
          <polyline points={pts.map((p) => p.join(',')).join(' ')} fill="none" stroke="currentColor" stroke-width="2.2" />
          {pts.map((p, i) => <circle key={i} cx={p[0]} cy={p[1]} r="3" />)}
          <text x="10" y={H - 3}>{str(L[0]![0])}</text>
          <text x={W - 10} y={H - 3} text-anchor="end">{str(L[L.length - 1]![0])}</text>
          <text x={pts[pts.length - 1]![0]} y={pts[pts.length - 1]![1] - 7} text-anchor="end">{fmt(L[L.length - 1]![1])}</text>
        </svg>
      );
    }
  } else if (s.type === 'part') {
    const v = num(s.value) ?? 0, t = num(s.total) || 100, f = Math.max(0, Math.min(1, v / t));
    corps = <div class="sc-part"><span class="sc-b"><i style={{ width: `${f * 100}%` }} /></span><span><b>{fmt(v)}</b> sur {fmt(t)} {str(s.label)}</span></div>;
  } else if (s.type === 'time' || s.type === 'steps') {
    const L = data.slice(0, 6);
    corps = (
      <ol class={s.type === 'time' ? 'sc-time' : 'sc-steps'}>
        {L.map((r, i) => (Array.isArray(r) ? <li key={i}><b>{str(r[0])}</b> {str(r[1])}</li> : <li key={i}>{str(r)}</li>))}
      </ol>
    );
  } else if (s.type === 'vs' && s.a && s.b) {
    corps = (
      <div class="sc-vs">
        {[s.a, s.b].map((c, i) => (
          <div key={i}><b>{str(c.t)}</b><ul>{(Array.isArray(c.l) ? c.l : []).slice(0, 5).map((z, j) => <li key={j}>{str(z)}</li>)}</ul></div>
        ))}
      </div>
    );
  }
  if (!corps) return null;
  return (
    <figure class="sc">
      {titre && <figcaption>{titre}{s.unit ? ` (${str(s.unit)})` : ''}</figcaption>}
      {corps}
    </figure>
  );
}
