# --- 22 déc. soir : lecteur tous les jours, séances repliables, étirements, conseils, recettes, veille, Garmin ---
import re
# plan : plus d'étirements
p=R(p,[
("const eRun=()=>S('calm','Étir.','Étirements jambes',8,","const eGri=()=>S('calm','Étir.','Étirements du grimpeur',6,['Avant-bras, dos, poitrine : tout ce que le bloc raccourcit.'],'etirG');\nconst eRun=()=>S('calm','Étir.','Étirements jambes',11,"),
("'Étirements du soir',7,","'Étirements du soir',8,"),
("if(d===2){s.push(S('run','Course',QUAL[1][0],50,QUAL[1][1]),jam());f='run'}","if(d===2){s.push(S('run','Course',QUAL[1][0],50,QUAL[1][1]),jam(),eRun());f='run'}"),
("if(d===3){s.push(dev(),tir('tirA','Force dévers A'),abA());f='bloc';","if(d===3){s.push(dev(),tir('tirA','Force dévers A'),abA(),eGri());f='bloc';"),
("['Allure où tu peux parler.']),jam());f='run'}","['Allure où tu peux parler.']),jam(),eRun());f='run'}"),
("if(w===14)s.splice(1,0,tst());f='bloc'}","if(w===14)s.splice(1,0,tst());else s.push(eGri());f='bloc'}"),
("s.push(abA());f='run'}","s.push(abA(),eRun());f='run'}"),
("s.push(w===14?eBloc():tir('tirB','Force dévers B'));f='bloc'}","s.push(w===14?eBloc():tir('tirB','Force dévers B'));if(w!==14)s.push(eBloc());f='bloc'}"),
("\n if(d===6){if(SUN[w])","\n if(d===5)s.push(eSoir());\n if(d===6){if(SUN[w])"),
("['etirR','Étirements jambes','Après la course et le vendredi.'],['etirB','Dos et hanches','Après la grimpe.']","['etirR','Étirements jambes','Après chaque course et le vendredi.'],['etirG','Du grimpeur','Après le bloc en dévers : avant-bras, dos, poitrine.'],['etirB','Dos et hanches','Après le bloc technique et le dimanche.']"),
("['etirS','Du soir','Le vendredi, et chaque soir où tu en as envie.']","['etirS','Du soir','Le vendredi, le samedi après la sortie longue, et chaque soir où tu en as envie.']"),
("\n['eat','Manger : les grandes lignes'","\n['gap','Espacer les séances',[['Course et renfo jambes le même jour','Au moins 3 h entre les deux, 6 h si tu peux. Si tu dois les coller : renfo d’abord le lundi, où la force compte ; course d’abord le mercredi, où c’est la séance intense qui compte.'],['Course et bloc le même jour','Footing le matin ou le midi, bloc le soir, avec 3 h ou plus entre les deux. Un footing facile ne gêne pas la grimpe.'],['Deux séances de bloc dures','48 h entre deux séances en dévers. Le bloc facile du dimanche ne compte pas.'],['Renfo jambes lourd, puis séance intense ou sortie longue','48 h. C’est pour cela qu’il est le lundi.'],['Après la sortie longue','24 h sans intensité : bloc facile, nage, ou footing très lent quand le plan le demande.'],['Étirements tenus','Après la séance ou le soir. Pas juste avant la force ou les bonds : préfère alors des mouvements dynamiques.'],['Repas et séance','Repas complet 2 à 3 h avant une séance intense, collation possible 1 h avant.'],['Sport et coucher','Finis le bloc ou la séance intense 2 à 3 h avant de dormir quand tu peux.'],['D’où ça vient','L’écart de 3 à 6 h entre endurance et force vient des études sur l’entraînement combiné. Les 48 h entre séances dures sont un repère d’entraîneurs, à ajuster à tes sensations.']]],\n['eat','Manger : les grandes lignes'"),
("const GN=['Risques','Fatigue et douleur','Manger',","const GN=['Risques','Fatigue et douleur','Espacer','Manger',"),
# lecteur : n'importe quel jour
("const plSteps=sk=>{const s=P[today].s.filter(z=>z.k===sk)[0]","const plSteps=(sk,D)=>{const s=P[D].s.filter(z=>z.k===sk)[0]"),
("r=/^etir/.test(sk)?0:rest(sk),w=P[today].w,o=[];","r=/^etir/.test(sk)?0:rest(sk),w=P[D].w,o=[];"),
("T=null;const st=plSteps(sk);if(!st.length)return;","T=null;AD=cur;const st=plSteps(sk,cur);if(!st.length)return;OP['S'+cur+'-'+sk]=true;const dd=$('s-b-'+sk);if(dd)dd.open=true;"),
("st.some((a,y)=>(DN[today+'.'+sk+'.'+a.k]||0)<=a.j","st.some((a,y)=>(DN[cur+'.'+sk+'.'+a.k]||0)<=a.j"),
("PY={sk,st,i,sq:-1};","PY={sk,st,i,sq:-1,d:cur};"),
("if(a.mk&&nat)markSet(a.k,PY.sk);","if(a.mk&&nat){AD=PY.d;markSet(a.k,PY.sk)}"),
("if(v!=='jour'||cur!==today)return;const e=$('x-'+PY.sk","if(v!=='jour'||cur!==PY.d)return;const e=$('x-'+PY.sk"),
("else if(SETS[a]){if(a===PY.sk){PY.sq=-1;plSc()}else plStart(a)}","else if(SETS[a]){if(a===PY.sk&&cur===PY.d){PY.sq=-1;plSc()}else plStart(a)}"),
("const setD=(x,sk,d)=>{const s=P[today].s.filter(z=>z.k===sk)[0],n=setsOf(s);DN[today+'.'+sk+'.'+x]=Math.max(0,Math.min(n,d));keep();const e=document.querySelector('.sets[data-x=\"'+sk+'-'+x+'\"]');if(e)e.outerHTML=dots(n,DN[today+'.'+sk+'.'+x],x,sk)};","let AD=0;\nconst setD=(x,sk,d)=>{const s=P[AD].s.filter(z=>z.k===sk)[0];if(!s)return;const n=setsOf(s);DN[AD+'.'+sk+'.'+x]=Math.max(0,Math.min(n,d));keep();const e=document.querySelector('.sets[data-x=\"'+sk+'-'+x+'\"]');if(e&&cur===AD)e.outerHTML=dots(n,DN[AD+'.'+sk+'.'+x],x,sk)};"),
("const markSet=(x,sk)=>setD(x,sk,(DN[today+'.'+sk+'.'+x]||0)+1);","const markSet=(x,sk)=>setD(x,sk,(DN[AD+'.'+sk+'.'+x]||0)+1);"),
("act=i===today,x=gx(k,lv(k))","act=i>=0,x=gx(k,lv(k))"),
("PY&&!PY.fin&&PY.sk===s.k&&PY.st[PY.i].k===k?' now':''","PY&&!PY.fin&&PY.d===i&&PY.sk===s.k&&PY.st[PY.i].k===k?' now':''"),
("/* cycle de force */",open('data12.js').read().replace("const veD=k=>","const VE0={'2026-12-22':okV("+__import__('json').dumps(__import__('json').load(open('veille-2026-12-22.json')),ensure_ascii=False).replace("<","\\u003c")+")};VE=Object.assign({},VE0);\nconst veD=k=>",1)+"/* cycle de force */"),
])
# Aujourd'hui : une liste repliable
i=p.index("jour(){"); j=p.index("seance:sesV,")
p=p[:i]+r"""jour(){const p=P[cur],d=day(cur),r=rel(cur),x=dayV(cur),W8=p.s.filter(s=>s.m);
 const fold=(key,ic,t,sub,body,done,id,op)=>{const o=OP[key]!==undefined?OP[key]:!!op;return`<details class="sx"${id?` id="${id}"`:''} data-dk="${key}"${o?' open':''}><summary>${ic}<b>${t}</b><span>${sub||''}</span>${done===null||done===undefined?'<i class="cv"></i>':`<i class="zst${done?' ok':''}">${done?'✓':''}</i>`}</summary><div class="sxb">${body}</div></details>`};
 const first=p.s.findIndex(s=>!lo(cur,s.k)&&(s.m||s.li.length));
 const sec=(s,q)=>{const l=lo(cur,s.k),L=SETS[s.k]||[],li=s.c==='renfo'||s.c==='calm'&&L.length?s.li.slice(0,1):s.li.slice(0,p.lg?5:3).concat(p.lg&&s.c==='run'?['60 g de glucides par heure, dès la première demi-heure']:[]),on=PY&&!PY.fin&&PY.sk===s.k&&PY.d===cur;
  const g=q>0?GAP(p.s[q-1],s):'';
  return(g?`<p class="gap"><b>Délai conseillé.</b> ${g}</p>`:'')+fold('S'+cur+'-'+s.k,ico(s.c),s.b,s.m?hm(s.m):'',(s.c==='run'&&s.m?prof(s,p.w):'')+(li.length?`<ul class="li">${li.map(z=>`<li>${z}</li>`).join('')}</ul>`:'')+(s.c==='bloc'&&(s.b==='Bloc en dévers'||s.b==='Bloc technique')?tech(TE[(TI(p.w)+(s.b==='Bloc en dévers'?0:2))%4],1):'')+(s.k==='tests'?tests():'')+(L.length&&s.k!=='tests'?`<button class="cta" data-pl="${s.k}">${on?'Séance en cours':'Lancer la séance'}</button><p class="m pli">Tout s’enchaîne avec des bips. Monte le son et garde l’écran allumé.</p>`:'')+L.map((k,z)=>exB(k,s,z,cur)).join('')+(s.m&&cur<=today?`<div class="nt">${l?`<p class="m">Noté : ${hm(l.d)}, effort ${l.e||'?'} sur 10${l.p?', douleur '+PN[l.p].toLowerCase():''}.</p>`:''}<button class="cta alt" data-open="${s.k}">${l?'Modifier la note':'Séance finie : noter'}</button></div>`:''),s.m?!!l:null,'s-b-'+s.k,q===first||on)};
 const tp=tipsOf(cur);
 return go(cap(J[d.getDay()])+' '+d.getDate()+' '+M[d.getMonth()].replace('décembre','déc.').replace('janvier','janv.').replace('février','févr.'),(r?r+', ':'')+'semaine '+p.w+', '+phase(p.w))+(W8.length>1?`<p class="sum">${hm(x.tot)} de sport en ${W8.length} séances. Touche une ligne pour l’ouvrir.</p>`:'')+(sj(cur).m==='fatigue'||sj(cur).m==='douleur'?`<p class="no">${p.note}</p>`:'')
 +`<h3 class="dh">Séances</h3>`+p.s.map(sec).join('')
 +`<h3 class="dh">Autour</h3>`
 +fold('T'+cur,icx('tip'),'Conseils du jour',tp.length+' astuces',`<ul class="tp">${tp.map(t=>`<li><b>${t[0]}.</b> ${t[1]}</li>`).join('')}</ul>`)
 +fold('E'+cur,icx('eat'),'Repas et recettes',food(cur)[1],meal(cur)+(p.lg?fuel(150):'')+`<p style="margin-top:14px"><b>Idées pour aujourd’hui</b></p>`+recDay(cur)+`<button class="lnk" data-goto="eat">Toutes les recettes</button>`)
 +fold('V'+cur,icx('news'),'Veille du jour','Énergie, actu, culture',veToday(cur),!!sj(cur).v)
 +fold('Z'+cur,icx('zzz'),'Sommeil de ce soir','',zz(cur))
 +`<p class="ft2"><button class="lnk" data-v="sem">Fatigué, une douleur, ou un jour à déplacer ?</button></p>`},
veille(){const K=veK();return`<h2>Veille</h2><p class="m">Énergie et bâtiment, actualité, culture générale, travail. Écrite ici par tes tâches programmées.</p>`+(K.length?K.slice(0,30).map((k,q)=>{const key='VV'+k,o=OP[key]!==undefined?OP[key]:q===0;return`<details class="sx" data-dk="${key}"${o?' open':''}><summary>${icx('news')}<b>${cap(J[new Date(k+'T12:00:00').getDay()])} ${frD(k)}</b><span>${VE[k].items.length} points</span><i class="cv"></i></summary><div class="sxb">${veD(k)}</div></details>`}).join(''):'<p style="margin-top:18px">Rien pour l’instant. Dès qu’une tâche programmée écrit sa veille dans la page, elle apparaît ici, jour par jour.</p>')},
"""+p[j:]
p=R(p,[("const IC={","const icx=c=>`<span class=\"ic x\"><svg viewBox=\"0 0 24 24\" aria-hidden=\"true\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\" stroke-linejoin=\"round\">${{tip:'<path d=\"M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.8.8 1 1.6 1 2.5h6c0-.9.2-1.7 1-2.5A6 6 0 0 0 12 3z\"/>',eat:'<path d=\"M3 11h18a9 9 0 0 1-18 0zM8 7c0-2 2-2 2-4M13 7c0-2 2-2 2-4\"/>',news:'<path d=\"M4 5h13v14H6a2 2 0 0 1-2-2zM17 9h3v8a2 2 0 0 1-2 2M8 9h5M8 13h5M8 16h3\"/>',zzz:'<path d=\"M20 14.5A8 8 0 0 1 9.5 4 8 8 0 1 0 20 14.5z\"/>'}[c]}</svg></span>`;\nconst IC={")])
p+="\n{const _e=GV.eat;GV.eat=()=>_e()+recAll()}\n"
open('plan9.js','w').write(p)
open('draw9.js','a').write(open('add12.js').read())
h=R(h,[
('<button data-v="exos">Exos</button>','<button data-v="exos">Exos</button><button data-v="veille">Veille</button>'),
("const t=b.dataset;\n if(t.pl){","const t=b.dataset;\n if(t.vl){const n=Object.assign({},sj(cur));if(n.v)delete n.v;else n.v=1;ST.j[cur]=n;touch(cur);done();return}\n if(t.pl){"),
("if(t.tick!==undefined){wake();if(PY&&!PY.fin&&PY.sk===t.sk){const d=DN[today+'.'+t.sk+'.'+t.x]||0,q=+t.tick;setD(t.x,t.sk,q<d?q:q+1);return}const s=P[today].s.filter(z=>z.k===t.sk)[0],n=setsOf(s),q=+t.tick,d=DN[today+'.'+t.sk+'.'+t.x]||0;","if(t.tick!==undefined){wake();AD=cur;if(PY&&!PY.fin&&PY.sk===t.sk&&PY.d===cur){const d=DN[cur+'.'+t.sk+'.'+t.x]||0,q=+t.tick;setD(t.x,t.sk,q<d?q:q+1);return}const s=P[cur].s.filter(z=>z.k===t.sk)[0],n=setsOf(s),q=+t.tick,d=DN[cur+'.'+t.sk+'.'+t.x]||0;"),
("if(d.k==='y'||d.k==='n')r.k=d.k;","if(d.k==='y'||d.k==='n')r.k=d.k;if(d.v===1)r.v=1;"),
(" Object.keys(RG).forEach(q=>{let f=0;d.doc('reglages/'"," d.collection('veille').onSnapshot(s=>{if(s.metadata&&s.metadata.fromCache)return;const n={};s.docs.forEach(x=>{if(/^\\d{4}-\\d\\d-\\d\\d$/.test(String(x.id)))n[x.id]=okV(x.data())});const m=Object.assign({},VE0,n);if(JSON.stringify(m)===JSON.stringify(VE))return;VE=m;try{localStorage.setItem('cap-oleron-veille',JSON.stringify(n))}catch(e){}if(v==='jour'||v==='veille'){const y=scrollY;draw();scrollTo(0,y)}},()=>{});\n Object.keys(RG).forEach(q=>{let f=0;d.doc('reglages/'"),
("tw=Math.max(0,TW.filter(","try{const s=JSON.parse(localStorage.getItem('cap-oleron-veille')||'null');if(s&&typeof s==='object')Object.keys(s).forEach(k=>{if(/^\\d{4}-\\d\\d-\\d\\d$/.test(k))VE[k]=okV(s[k])})}catch(e){}\ntw=Math.max(0,TW.filter("),
(".ft2{margin-top:30px",""".dh{font-size:15px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--mut);margin:26px 0 4px}
details.sx{margin:0;border-top:1px solid var(--ink);border-bottom:0}details.sx:last-of-type{border-bottom:1px solid var(--ink)}
details.sx>summary{min-height:60px;font-style:normal;color:var(--ink);font-size:18px;list-style:none}details.sx>summary::-webkit-details-marker{display:none}
details.sx>summary b{font-size:21px;line-height:1.2;flex:1 1 auto;min-width:0}details.sx>summary>span:not(.ic){font-style:italic;color:var(--mut);white-space:nowrap;padding-left:10px;font-size:16px}
.zst{flex:none;width:26px;height:26px;margin-left:10px;border:1.5px solid var(--rock);border-radius:50%;font-style:normal;font-size:15px;line-height:23px;text-align:center}.zst.ok{background:var(--veg);border-color:var(--veg);color:#fff}
details.sx[open]>summary b{color:var(--bloc)}.sxb{padding:2px 0 22px}.sxb>.blk:first-child{border-top:0;padding-top:6px}
.ic.x{background:var(--soft);color:var(--ink)}details.sx>summary .ic{margin-right:12px}
.cv{flex:none;width:26px;margin-left:10px;text-align:center;font-style:normal}.cv::before{content:'›';display:inline-block;font-size:24px;line-height:1;color:var(--mut);-webkit-transform:rotate(90deg);transform:rotate(90deg)}details[open]>summary .cv::before{-webkit-transform:rotate(-90deg);transform:rotate(-90deg)}
.gap{font-size:15px;line-height:1.35;color:var(--mut);padding:7px 0 7px 14px;border-top:1px solid var(--ink);border-left:3px solid var(--renfo);margin:0}.gap b{color:var(--ink);font-weight:600}.gap+details.sx{border-top:1px solid var(--line)}
.tp{margin:6px 0 0;padding-left:20px}.tp li{margin-bottom:10px}
details.rc{margin-top:8px;border:1px solid var(--line);border-radius:10px;padding:0 12px}details.rc>summary{font-style:normal;color:var(--ink);min-height:48px}details.rc>summary b{flex:1 1 auto;font-weight:600;line-height:1.25;padding:8px 0}details.rc>summary span{white-space:nowrap;padding-left:10px;font-style:italic;color:var(--mut);font-size:15px}details.rc ol{margin:8px 0 0;padding-left:22px}details.rc p{margin-top:6px}
.rh{font-size:17px;font-weight:700;margin:20px 0 4px}.vi{margin:10px 0 16px}.vi p{margin:3px 0 4px}.vi a{font-size:16px;font-weight:600}
.fitm:empty{display:none}.fitm{font-size:15px;margin-top:4px}
.ft2{margin-top:30px"""),
("nav button{flex:1 1 auto;padding:0 3px;min-height:52px;font-size:15px;","nav button{flex:1 1 auto;padding:0 2px;min-height:52px;font-size:14.5px;"),
("Version du 22 décembre, 18 h 50","Version du 22 décembre, 22 h 55"),
])
open('shell9.html','w').write(h)
