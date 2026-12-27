# --- 23 déc. : déplacer une séance, séance hors plan, mise à jour de la suite ---
p=R(p,[
("const build=(i,E)=>{","""const FXT={run:'Course',bloc:'Bloc',renfo:'Renfo',calm:'Étirements'},FXK=['fxa','fxb','fxc','fxd'],ORD={run:0,bloc:1,renfo:2,calm:3},EASYB=['Footing facile','Petit footing','Course sur jambes fatiguées','Footing réveil'];
let WN=[],MV='',FXO=-1;
const JL=i=>J[day(i).getDay()];
const applyMv=()=>{for(let i=0;i<N;i++){const mv=sj(i).mv;if(!mv)continue;Object.keys(mv).forEach(k=>{const t=mv[k],q=P[i].s.findIndex(s=>s.k===k&&s.mvf===undefined);
  if(q<0||!(t>=0&&t<N)||t===i||Math.floor(t/7)!==Math.floor(i/7)||P[i].f==='race'||P[t].f==='race')return;
  const s=P[i].s[q];let nk=k;if(P[t].s.some(z=>z.k===nk)){if(s.c!=='run'||P[t].s.some(z=>z.k==='runM'))return;nk='runM'}
  P[i].s.splice(q,1);s.k=nk;s.mvf=i;s.mvk=k;P[t].in=1;
  if(P[i].lg&&s.c==='run'){P[i].lg=false;P[t].lg=true;const f=P[i].f;P[i].f=P[t].f;P[t].f=f}
  P[t].s.push(s)})}
 for(let i=0;i<N;i++){const p=P[i];if(p.in){if(p.s.some(s=>s.mvf!==undefined&&s.m))p.s=p.s.filter(s=>s.m||SETS[s.k]||s.c!=='calm');p.s=p.s.map((s,q)=>[s,q]).sort((a,b)=>(ORD[a[0].c]-ORD[b[0].c])||(a[1]-b[1])).map(x=>x[0])}
  if(!p.s.length)p.s=[S('calm','Repos','Repos',0,['Journée libérée : tu as déplacé la séance.'])];
  (sj(i).fx||[]).slice(0,4).forEach((x,q)=>{if(!FXT[x.c])return;const l=lo(i,FXK[q]),m=l?l.d:x.d;p.s.push(Object.assign(S(x.c,FXT[x.c],FXT[x.c]+' hors plan',m,['Séance ajoutée par toi. Elle compte dans le volume de la semaine.']),{k:FXK[q],free:1,fq:q}))})}};
const adjust=()=>{WN=[];for(let k=0;k<15;k++){const a=k*7,w=[];let plan=0,any=false;for(let q=a;q<a+7&&q<N;q++){P[q].s.forEach(s=>{if(s.c==='run'&&!s.free)plan+=s.m});if(sj(q).mv||sj(q).fx)any=true}
  let ex=-Math.round(plan*.1),tot=0;
  for(let q=a;q<a+7&&q<N;q++){const p=P[q];if(p.f==='race')continue;
   p.s.forEach(s=>{if(ex>0&&s.c==='run'&&!s.free&&!p.lg&&EASYB.indexOf(s.b)>=0&&s.m>20){const cut=Math.floor(Math.min(ex,s.m-20)/5)*5;if(cut>0){s.was=s.m;redo(s,s.m-cut);s.li=['Raccourci de '+cut+' min : tu as déjà couru '+tot+' min hors plan cette semaine.'].concat(s.li);ex-=cut}}});
   p.s.forEach(s=>{if(s.free&&s.c==='run'){ex+=s.m;tot+=s.m}})}
  if(any){const hb=q=>P[q].s.some(s=>s.c==='bloc'&&!s.free&&s.m&&s.b!=='Bloc facile'),ql=q=>P[q].s.some(s=>s.c==='run'&&!s.free&&s.m&&!P[q].lg&&EASYB.indexOf(s.b)<0),jb=q=>P[q].s.some(s=>s.k==='jambes');
   for(let q=a;q<a+7&&q<N;q++){if(P[q].lg&&jb(q))w.push([q,'Renfo jambes lourd le jour de la sortie longue. Fais-le après la sortie, ou déplace-le.']);if(q===a+6||q+1>=N)continue;
    if(hb(q)&&hb(q+1))w.push([q+1,'Deux blocs durs à moins de 48 h, '+JL(q)+' et '+JL(q+1)+'. Rends le second facile, ou décale-le.']);
    if(jb(q)&&P[q+1].lg)w.push([q,'Renfo jambes lourd la veille de la sortie longue. Avance-le d’un jour si tu peux.']);
    if(jb(q)&&ql(q+1))w.push([q,'Renfo jambes lourd la veille de la séance intense de course. Laisse 48 h si tu peux.']);
    if(P[q].lg&&(ql(q+1)||hb(q+1)))w.push([q+1,'Séance dure le lendemain de la sortie longue. Garde 24 h faciles.'])}}
  WN.push(w)}};
const build=(i,E)=>{"""),
("const rebuild=()=>{E=longs();P=[...Array(N)].map((_,i)=>build(i,E));","const rebuild=()=>{E=longs();P=[...Array(N)].map((_,i)=>build(i,E));applyMv();adjust();"),
("E.push(m);real.push(lo(at,'run')?lo(at,'run').d:","const mt=(sj(at).mv||{}).run;if(mt>=0&&mt<N&&Math.floor(mt/7)===k)at=mt;const lr=lo(at,'run')||lo(at,'runM');\n E.push(m);real.push(lr?lr.d:"),
# Aujourd'hui
("const g=q>0?GAP(p.s[q-1],s):'';","const g=q>0&&!s.free&&!p.s[q-1].free?GAP(p.s[q-1],s):'';"),
("(s.c==='run'&&s.m?prof(s,p.w):'')+(li.length?","(s.c==='run'&&s.m&&!s.free?prof(s,p.w):'')+(li.length?"),
(",s.m?!!l:null,'s-b-'+s.k,q===first||on)};","+mvUI(s,l),s.m?!!l:null,'s-b-'+s.k,q===first||on||MV===cur+'.'+s.k)};"),
("+`<h3 class=\"dh\">Séances</h3>`+p.s.map(sec).join('')","+`<h3 class=\"dh\">Séances</h3>`+(WN[p.w-1]||[]).filter(x=>x[0]===cur).map(x=>`<p class=\"al wn\">${x[1]}</p>`).join('')+p.s.map(sec).join('')+fxUI()"),
("const tots=w=>{","""const mvUI=(s,l)=>{const p=P[cur];if(p.f==='race')return'';
 if(s.free)return`<p class="mvl"><button class="lnk" data-fxd="${s.fq}">Supprimer cette séance ajoutée</button></p>`;
 if(!s.m&&!SETS[s.k])return'';const a=Math.floor(cur/7)*7,on=MV===cur+'.'+s.k,src=s.mvf!==undefined?s.mvf:cur;
 const days=[0,1,2,3,4,5,6].map(z=>{const t=a+z,bad=t===cur||t<today||t>=N||P[t].f==='race'||t!==src&&P[t].s.some(x=>x.k===(s.mvk||s.k))&&(s.c!=='run'||P[t].s.some(x=>x.k==='runM'));return`<button data-mvt="${t}"${bad?' disabled':''}>${JL(t).slice(0,3)}. ${day(t).getDate()}${t===src&&t!==cur?' (prévu)':''}</button>`}).join('');
 return`<div class="mvl">${s.mvf!==undefined?`<p class="m">Déplacée depuis ${JL(s.mvf)}.</p>`:''}${l?'':`<button class="lnk" data-mvo="${s.k}">${on?'Annuler le déplacement':'Déplacer cette séance'}</button>`}${on?`<p style="margin-top:10px"><b>Vers quel jour ?</b></p><div class="jump mvd">${days}</div><p class="m">Même semaine seulement. La page te prévient si un repère saute.</p>`:''}</div>`};
const fxUI=()=>cur>today||P[cur].f==='race'?'':`<div class="fxu"><button class="lnk" data-fxo="1">${FXO===cur?'Annuler':'Ajouter une séance faite, hors plan'}</button>${FXO===cur?((sj(cur).fx||[]).length>=4?'<p class="m">Quatre séances ajoutées au plus par jour.</p>':`<p style="margin-top:10px"><b>Qu’as-tu fait ?</b></p><div class="jump">${Object.keys(FXT).map(c=>`<button data-fxa="${c}">${FXT[c]}</button>`).join('')}</div><p class="m">Tu règles ensuite la durée et l’effort. Le vélo du trajet et la nage ne se comptent pas ici.</p>`):''}</div>`;
const modV=w=>{const a=(w-1)*7,L=[];for(let q=a;q<a+7&&q<N;q++){P[q].s.forEach(s=>{if(s.mvf!==undefined)L.push(`${s.b} : ${JL(s.mvf)} vers ${JL(q)}. <button class="lnk" data-mvx="${s.mvf}.${s.mvk}">Remettre</button>`);if(s.free)L.push(`${s.b}, ${JL(q)}, ${hm(s.m)}.`);if(s.was)L.push(`${s.b} de ${JL(q)} : ${hm(s.m)} au lieu de ${hm(s.was)}, pour garder le volume de la semaine.`)})}
 const W2=(WN[w-1]||[]).map(x=>`<p class="al wn">${cap(JL(x[0]))} : ${x[1]}</p>`).join('');
 return L.length||W2?`<section class="pil"><p><b>Semaine modifiée</b></p><ul class="li">${L.map(x=>`<li>${x}</li>`).join('')}</ul>${W2}${L.some(x=>/data-mvx/.test(x))?`<button class="lnk" data-mvr="${w}">Remettre toutes les séances à leur jour</button>`:''}</section>`:''};
const tots=w=>{"""),
("+tots(w)+'<div class=\"wk\">'","+modV(w)+tots(w)+'<div class=\"wk\">'"),
("<span class=\"s\">${ico(s.c)}${s.t}</span>","<span class=\"s\">${ico(s.c)}${s.t}${s.mvf!==undefined?' (déplacée)':s.free?' (ajoutée)':''}</span>"),
])
open('plan9.js','w').write(p)
h=R(h,[
("const t=b.dataset;\n if(t.vl){","""const t=b.dataset;
 if(t.mvo){MV=MV===cur+'.'+t.mvo?'':cur+'.'+t.mvo;FXO=-1;OP['S'+cur+'-'+t.mvo]=true;const y=scrollY;draw();scrollTo(0,y);return}
 if(t.mvt!==undefined&&t.mvt!==''){const z=MV.split('.'),s=P[+z[0]]&&P[+z[0]].s.filter(x=>x.k===z[1])[0],to=+t.mvt;MV='';if(!s){draw();return}const src=s.mvf!==undefined?s.mvf:+z[0],key=s.mvk||s.k,n=Object.assign({},sj(src)),m=Object.assign({},n.mv);if(to===src)delete m[key];else m[key]=to;if(Object.keys(m).length)n.mv=m;else delete n.mv;ST.j[src]=n;touch(src);cur=to;done();const e=$('s-b-'+(P[to].s.filter(x=>x.mvk===key&&x.mvf===src)[0]||{k:key}).k);if(e){e.open=true;scrollTo(0,Math.max(0,e.getBoundingClientRect().top+scrollY-64))}return}
 if(t.mvx){const z=t.mvx.split('.'),n=Object.assign({},sj(+z[0])),m=Object.assign({},n.mv);delete m[z[1]];if(Object.keys(m).length)n.mv=m;else delete n.mv;ST.j[+z[0]]=n;touch(+z[0]);const y=scrollY;done();scrollTo(0,y);return}
 if(t.mvr){const a=(+t.mvr-1)*7;for(let q=a;q<a+7&&q<N;q++)if(sj(q).mv){const n=Object.assign({},sj(q));delete n.mv;ST.j[q]=n;touch(q)}done();return}
 if(t.fxo){FXO=FXO===cur?-1:cur;MV='';const y=scrollY;draw();scrollTo(0,y);return}
 if(t.fxa){const n=Object.assign({},sj(cur)),f=(n.fx||[]).slice(0,4);if(!FXT[t.fxa]||f.length>=4||cur>today)return;f.push({c:t.fxa,d:30});const key=FXK[f.length-1],L=Object.assign({},n.lo);L[key]={d:30,e:0,p:''};n.fx=f;n.lo=L;ST.j[cur]=n;touch(cur);FXO=-1;done();back='jour';open1(key);draw();top(1);return}
 if(t.fxd!==undefined&&t.fxd!==''){const n=Object.assign({},sj(cur)),f=(n.fx||[]).slice(),L=Object.assign({},n.lo),q=+t.fxd;if(!(q>=0&&q<f.length))return;f.splice(q,1);for(let z=q;z<4;z++){if(L[FXK[z+1]])L[FXK[z]]=L[FXK[z+1]];else delete L[FXK[z]]}if(f.length)n.fx=f;else delete n.fx;if(Object.keys(L).length)n.lo=L;else delete n.lo;ST.j[cur]=n;touch(cur);const y=scrollY;done();scrollTo(0,y);return}
 if(t.vl){"""),
("if(Object.keys(L).length)r.lo=L}return r};","if(Object.keys(L).length)r.lo=L}if(d.mv&&typeof d.mv==='object'){const m={};Object.keys(d.mv).sort().slice(0,8).forEach(k=>{const t=d.mv[k];if(/^[a-zA-Z]{2,8}$/.test(k)&&typeof t==='number'&&t>=0&&t<N&&t===Math.round(t))m[k]=t});if(Object.keys(m).length)r.mv=m}if(Array.isArray(d.fx)){const f=[];d.fx.slice(0,4).forEach(x=>{if(x&&FXT[x.c]&&x.d>=5&&x.d<=600)f.push({c:x.c,d:Math.round(x.d)})});if(f.length)r.fx=f}return r};"),
(".ft2{margin-top:30px",".mvl{margin-top:14px}.mvl .lnk,.fxu .lnk{font-size:17px}.mvd button:disabled{opacity:.35}.fxu{padding:14px 0 4px;border-top:1px solid var(--ink)}.al.wn{margin:8px 0;padding:8px 0 8px 12px;border-left:3px solid var(--bloc);font-weight:400}\n.ft2{margin-top:30px"),
("Version du 22 décembre, 22 h 55","Version du 23 décembre, 18 h 35"),
("if(P[i].s.filter(s=>s.m&&s.c!=='calm').every(s=>L[s.k]))n.k='y';","if(!/^fx/.test(ses.k)&&P[i].s.filter(s=>s.m&&s.c!=='calm'&&!s.free).every(s=>L[s.k]))n.k='y';"),
])
open('shell9.html','w').write(h)
