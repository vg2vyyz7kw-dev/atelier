# --- lecteur de séance : enchaînement automatique, bips, barre fixe ---
a="""const tmd=`<div id="tm-${s.k}-${k}">${T&&T.x===k&&T.sk===s.k?tmV():''}</div>`,hold=act&&t?tmd+`<button class="cta alt tb" data-hold="${t}" data-two="${two?1:''}" data-x="${k}" data-sk="${s.k}">Lancer le minuteur : ${t<60?t+' s':t/60+' min'}${two?' par côté':''}</button>`:'',tools=act?(n>1?dots(n,d,k,s.k):'')+(t?'':tmd):'';"""
assert a in p
p=p.replace(a,"""const tmd=`<div id="tm-${s.k}-${k}">${T&&T.x===k&&T.sk===s.k?tmV():''}</div>`,hold='',tools=act?(n>1?dots(n,d,k,s.k):'')+tmd:'';""")
a='return`<article class="xb"><div class="hx">'; assert a in p
p=p.replace(a,"""return`<article class="xb${!full&&act&&PY&&!PY.fin&&PY.sk===s.k&&PY.st[PY.i].k===k?' now':''}"${full?'':` id="x-${s.k}-${k}"`}><div class="hx">""")
a="+L.map((k,q)=>exB(k,s,q,cur)).join('')"; assert a in p
p=p.replace(a,"+(L.length&&cur===today&&s.k!=='tests'?`<button class=\"cta\" data-pl=\"${s.k}\">${PY&&PY.sk===s.k&&!PY.fin?'Séance en cours':'Lancer la séance'}</button><p class=\"m pli\">Tout s’enchaîne avec des bips. Monte le son et garde l’écran allumé.</p>`:'')"+a)
a="/* cycle de force */"; assert a in p
p=p.replace(a,r"""/* lecteur de séance */
let PY=null,WL=null;
const awake=on=>{try{if(on){if(navigator.wakeLock&&!WL)navigator.wakeLock.request('screen').then(l=>{WL=l;l.addEventListener('release',()=>{WL=null})}).catch(()=>{})}else if(WL){WL.release();WL=null}}catch(e){}};
document.addEventListener('visibilitychange',()=>{if(PY&&!PY.fin&&!document.hidden){awake(1);wake()}});
const plSteps=sk=>{const s=P[today].s.filter(z=>z.k===sk)[0],L=SETS[sk]||[],n=setsOf(s),r=/^etir/.test(sk)?0:rest(sk),w=P[today].w,o=[];
 L.forEach((k,q)=>{const ds=dose(k,w),t=secs(ds),two=/côté|jambe|bras/.test(ds),S=(d,c,l,mk)=>o.push({k,q,n,d,c,l,mk:mk||0,j:0});
  for(let j=0;j<n;j++){const z=o.length;
   if(t){S(5,'pre','Place-toi');if(two){S(t,'hold','Premier côté');S(5,'pre','Change de côté');S(t,'hold','Deuxième côté',1)}else S(t,'hold','Tiens, respire',1)}
   else S(0,'reps',ds,1);
   if(r&&!(j===n-1&&q===L.length-1))S(r,'rest','Repos');
   for(let y=z;y<o.length;y++)o[y].j=j}});
 return o};
const plGo=i=>{PY.i=i;PY.end=Date.now()+PY.st[i].d*1000;PY.lt=Date.now();PY.pz=0;PY.ls=-1;plR();plSc()};
const plStart=sk=>{wake();const o=tmE();if(o)o.innerHTML='';T=null;const st=plSteps(sk);if(!st.length)return;
 let i=-1;st.some((a,y)=>(DN[today+'.'+sk+'.'+a.k]||0)<=a.j&&a.c!=='rest'?(i=y,true):false);
 if(i<0){SETS[sk].forEach(k=>setD(k,sk,0));i=0}
 PY={sk,st,i,sq:-1};awake(1);beep(880,.12);plGo(i)};
const plClose=()=>{PY=null;awake(0);plR();const e=document.querySelector('.xb.now');if(e)e.classList.remove('now');const b=document.querySelector('[data-pl]:not([data-pl="x"])');if(v==='jour'&&b&&b.textContent==='Séance en cours')b.textContent='Lancer la séance'};
const plDone=nat=>{const a=PY.st[PY.i];if(a.mk&&nat)markSet(a.k,PY.sk);
 if(PY.i+1>=PY.st.length){PY.fin=1;awake(0);beep(990,.18);setTimeout(()=>beep(990,.18),300);setTimeout(()=>beep(1320,.5),600);plR();const e=document.querySelector('.xb.now');if(e)e.classList.remove('now');return}
 const b=PY.st[PY.i+1];beep(b.c==='hold'?880:660,b.c==='hold'?.3:.5);plGo(PY.i+1)};
const plPrev=()=>{const a=PY.st[PY.i];let i=PY.i;while(i>0&&PY.st[i-1].q===a.q)i--;if(i===PY.i&&i>0){const q=PY.st[i-1].q;i--;while(i>0&&PY.st[i-1].q===q)i--}plGo(i)};
const plSc=()=>{const a=PY.st[PY.i];if(PY.sq===a.q)return;PY.sq=a.q;const o=document.querySelector('.xb.now');if(o)o.classList.remove('now');if(v!=='jour'||cur!==today)return;const e=$('x-'+PY.sk+'-'+a.k);if(e){e.classList.add('now');scrollTo(0,Math.max(0,e.getBoundingClientRect().top+scrollY-64))}};
const plLeft=()=>{const a=PY.st[PY.i];let s=a.d?Math.max(0,(PY.pz?PY.rem:PY.end-Date.now())/1000):45;PY.st.slice(PY.i+1).forEach(b=>{s+=b.d||45});return s};
const plBar=()=>{const a=PY.st[PY.i],n=$('pln'),g=$('plg'),t=$('plt');if(!n)return;const r=a.d?Math.max(0,PY.pz?PY.rem:PY.end-Date.now()):0,s=Math.ceil(r/1000);
 n.textContent=a.d?(s>99?Math.floor(s/60)+':'+('0'+s%60).slice(-2):s):(parseInt(a.l)?'×'+parseInt(a.l):'•');
 g.style.width=(a.d?100*(1-r/(a.d*1000)):0).toFixed(1)+'%';const m=Math.ceil(plLeft()/60);t.textContent='reste '+(PY.st.some(b=>!b.d)?'env. ':'')+m+' min'};
const plR=()=>{const e=$('pl');if(!e)return;if(!PY){e.style.display='none';e.innerHTML='';document.documentElement.classList.remove('pl');return}
 e.style.display='block';document.documentElement.classList.add('pl');
 if(PY.fin){e.className='fin';e.innerHTML=`<div class="ypw"><div class="ypt"><b class="ypn">✓</b><div><strong>Séance terminée</strong><span>Note-la tant que c’est frais.</span></div></div><div class="ypb"><button class="cta" data-open="${PY.sk}" data-plx="1">Noter la séance</button><button class="ypx" data-pl="x" aria-label="Fermer le lecteur">✕</button></div></div>`;return}
 const a=PY.st[PY.i],nx=PY.st.slice(PY.i+1).filter(b=>b.q!==a.q)[0],L=SETS[PY.sk],sr=a.n>1?'série '+(a.j+1)+' sur '+a.n:'';
 const lab=a.c==='reps'?cap(sr?sr+' : ':'')+a.l:a.c==='rest'?'Repos'+(sr&&PY.st[PY.i+1].q===a.q?', puis série '+(a.j+2)+' sur '+a.n:''):a.l+(sr&&a.c==='hold'?', '+sr:'');
 e.className=a.c+(PY.pz?' pz':'');
 e.innerHTML=`<i class="ypg"><i id="plg"></i></i><div class="ypw"><div class="ypt"><b class="ypn" id="pln"></b><div><strong>${a.c==='rest'&&nx&&PY.st[PY.i+1].q!==a.q?'Ensuite : '+X[nx.k].n:X[a.k].n}</strong><span>${PY.pz?'En pause':lab}</span><span class="m">Exercice ${a.q+1} sur ${L.length}, <i id="plt"></i></span></div></div><div class="ypb"><button class="ypr" data-pl="prev" aria-label="Exercice précédent">‹</button>${a.c==='reps'?'<button class="cta" data-pl="ok">Série faite</button>':`<button class="cta alt" data-pl="pz">${PY.pz?'Reprendre':'Pause'}</button>`}<button class="ypr" data-pl="next" aria-label="Passer à la suite">›</button><button class="ypx" data-pl="x" aria-label="Fermer le lecteur">✕</button></div></div>`;plBar()};
const plClick=a=>{if(a==='x'){plClose();return}if(!PY||PY.fin){if(SETS[a])plStart(a);return}
 if(a==='pz'){if(PY.pz){PY.end=Date.now()+PY.rem;PY.lt=Date.now();PY.pz=0;wake()}else{PY.rem=PY.end-Date.now();PY.pz=1}plR()}
 else if(a==='next')plDone(0);else if(a==='ok')plDone(1);else if(a==='prev')plPrev();
 else if(SETS[a]){if(a===PY.sk){PY.sq=-1;plSc()}else plStart(a)}};
setInterval(()=>{if(!PY||PY.pz||PY.fin)return;const now=Date.now(),a=PY.st[PY.i];if(now-PY.lt>3000)PY.end+=now-PY.lt-200;PY.lt=now;if(!a.d)return;const r=PY.end-now;if(r<=0){plDone(1);return}const s=Math.ceil(r/1000);if(s!==PY.ls){PY.ls=s;if(s<=3&&a.d>4)beep(440,.09)}plBar()},200);
/* cycle de force */""")
open('plan9.js','w').write(p)
h=R(h,[("const t=b.dataset;\n if(t.set||t.swap)","const t=b.dataset;\n if(t.pl){plClick(t.pl);if(SETS[t.pl]&&v==='jour'){const z=document.querySelector('[data-pl=\"'+t.pl+'\"]');if(z&&PY)z.textContent='Séance en cours'}return}\n if(t.plx){cur=today;plClose()}\n if(t.set||t.swap)"),
("if(t.tick!==undefined){wake();","if(t.tick!==undefined){wake();if(PY&&!PY.fin&&PY.sk===t.sk){const d=DN[today+'.'+t.sk+'.'+t.x]||0,q=+t.tick;setD(t.x,t.sk,q<d?q:q+1);return}"),
("<footer>","<div id=\"pl\" style=\"display:none\" role=\"region\" aria-label=\"Lecteur de séance\"></div>\n<footer>"),
(".tb{margin:12px 0 4px}",""".pli{font-size:15px;margin:0 0 6px;text-align:center}.xb.now{box-shadow:-4px 0 0 var(--bloc);padding-left:12px;margin-left:-12px}
.pl main{padding-bottom:40px}.pl footer{padding-bottom:230px}
#pl{position:fixed;left:0;right:0;bottom:0;z-index:5;background:var(--bg);border-top:1px solid var(--ink);box-shadow:0 -8px 22px rgba(43,42,38,.14)}
#pl.hold{background:#fbf8f0}#pl.pre{background:#f3e3bd}#pl.rest{background:#dbe6e6}#pl.reps{background:#f6e9e2}#pl.fin{background:#e1e8da}
.ypg{display:block;height:4px;background:var(--line)}.ypg i{display:block;height:4px;width:0;background:var(--bloc)}#pl.rest .ypg i{background:var(--run)}
.ypw{max-width:560px;margin:0 auto;padding:10px 16px 12px;padding-bottom:calc(12px + env(safe-area-inset-bottom))}
.ypt{display:flex;align-items:center}.ypn{color:var(--bloc);flex:none;min-width:104px;font-size:68px;line-height:1;font-weight:700;font-variant-numeric:tabular-nums lining-nums;text-align:center;margin-right:14px}#pl.pz .ypn{opacity:.4}
.ypt strong{display:block;font-size:20px;line-height:1.2}.ypt span{display:block;font-size:16px;line-height:1.3}.ypt .m{font-size:14px;margin-top:2px}
.ypb{display:flex;align-items:center;margin-top:8px}.ypb .cta{flex:1 1 auto;width:auto;min-height:48px;margin:0 8px}.ypr,.ypx{flex:none;width:48px;height:48px;border:1px solid var(--ink);border-radius:50%;font-size:24px;line-height:1;padding:0}.ypx{border-color:var(--line);font-size:18px}#plt{font-style:normal}.ypx{margin-left:8px}"""),
("Version du 22 décembre, 18 h 25","Version du 22 décembre, 18 h 50"),
])
open('shell9.html','w').write(h)
