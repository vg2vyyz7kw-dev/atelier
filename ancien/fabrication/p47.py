# --- Séances déplacées ou annulées : les étirements suivent la séance, et le type du jour (menu, sommeil, recettes) suit le contenu réel ---
# 1. Ce qui accompagne une course (étirements jambes, renfo jambes) ou un bloc (étirements, force dévers) part avec elle quand on la déplace,
#    sauf s'il reste une séance de même nature le jour de départ.
p=RA(p,"P[t].s.push(s)})}","P[t].s.push(s);const CMP=({run:['etirR','jambes','jamB','jamD'],bloc:['etirB','etirG','tirA','tirB','tirC']})[s.c]||[];if(!P[i].s.some(z=>z.c===s.c&&z.m))CMP.forEach(ck=>{const qi=P[i].s.findIndex(z=>z.k===ck&&z.mvf===undefined);if(qi<0)return;const cz=P[i].s.splice(qi,1)[0];if(!P[t].s.some(z=>z.k===ck)){cz.mvf=i;cz.mvk=ck;P[t].s.push(cz)}})})}")
# 2. Après déplacements, séances hors plan et journées « pas fait », le type du jour est recalculé d'après ce qui reste vraiment.
p=RA(p,"applyMv();adjust();","applyMv();adjust();retype();")
p=RA(p,"const rebuild=()=>{",r"""const retype=()=>{const touche=q=>!!(sj(q).mv||sj(q).fx||kOf(q)==='n'),wk=[];for(let k=0;k*7<N;k++){let a=false;for(let q=k*7;q<k*7+7&&q<N;q++)if(touche(q))a=true;wk.push(a)}
 const T=[];for(let i=0;i<N;i++){const p=P[i];if(!wk[Math.floor(i/7)]||p.f==='race'||p.f==='affut'||sj(i).m==='douleur'){T.push(null);continue}
  const has=c=>p.s.some(s=>s.c===c&&s.m>0);T.push(kOf(i)==='n'?'repos':p.lg&&has('run')?'longue':has('run')?'run':has('bloc')?'bloc':'repos')}
 for(let i=0;i<N;i++){if(!T[i])continue;let f=T[i];if(f!=='longue'&&i+1<N&&(T[i+1]||P[i+1].f)==='longue')f='veille';P[i].f=f}};
const rebuild=()=>{""")
open('plan9.js','w').write(p)
