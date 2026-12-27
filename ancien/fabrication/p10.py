# --- pistes 1 à 3 : Aujourd'hui épuré, rôles, fiche ---
i=p.index("const exB="); j=p.index("const sesV=")
p=p[:i]+r"""const OP={};
const exB=(k,s,q,i,full)=>{const w=P[clamp(i<0?today:i)].w,n=setsOf(s),ds=dose(k,w),t=secs(ds),two=/côté|jambe|bras/.test(ds),d=DN[i+'.'+s.k+'.'+k]||0,act=i===today,x=gx(k,lv(k)),key=s.k+'-'+k;
 const tmd=`<div id="tm-${s.k}-${k}">${T&&T.x===k&&T.sk===s.k?tmV():''}</div>`,hold=act&&t?tmd+`<button class="cta alt tb" data-hold="${t}" data-two="${two?1:''}" data-x="${k}" data-sk="${s.k}">Lancer le minuteur : ${t<60?t+' s':t/60+' min'}${two?' par côté':''}</button>`:'',tools=act?(n>1?dots(n,d,k,s.k):'')+(t?'':tmd):'';
 return`<article class="xb"><div class="hx"><h3>${q+1}. ${X[k].n}</h3><strong>${n>1?n+' × ':''}${ds}</strong></div><div class="bg">${big(k,lv(k))}</div>${legend(k)}<p class="how">${lv(k)?`<i>${x.t}.</i> `:''}${x.s}</p>${hold}${full?'':tools}${full?fiche(k)+vseg(k):`<details data-dk="${key}"${OP[key]?' open':''}><summary>Anatomie, variantes</summary>${fiche(k)}${vseg(k)}</details>`}</article>`};
"""+p[j:]
i=p.index("jour(){"); j=p.index("seance:sesV,")
p=p[:i]+r"""jour(){const p=P[cur],d=day(cur),r=rel(cur),x=dayV(cur),W8=p.s.filter(s=>s.m);
 const sec=s=>{const l=lo(cur,s.k),L=SETS[s.k]||[],li=s.c==='renfo'||s.c==='calm'&&L.length?[]:s.li.slice(0,p.lg?5:3).concat(p.lg&&s.c==='run'?['60 g de glucides par heure, dès la première demi-heure']:[]);
  return`<section class="blk" id="s-b-${s.k}"><div class="sth">${ico(s.c)}<h2>${s.b}</h2>${s.m?`<strong>${hm(s.m)}</strong>`:''}</div>`+(s.c==='run'&&s.m?prof(s,p.w):'')+(li.length?`<ul class="li">${li.map(q=>`<li>${q}</li>`).join('')}</ul>`:'')+(s.c==='bloc'&&(s.b==='Bloc en dévers'||s.b==='Bloc technique')?tech(TE[(TI(p.w)+(s.b==='Bloc en dévers'?0:2))%4],1):'')+(s.k==='tests'?tests():'')+L.map((k,q)=>exB(k,s,q,cur)).join('')+(s.m&&cur<=today?`<div class="nt">${l?`<p class="m">Noté : ${hm(l.d)}, effort ${l.e||'?'} sur 10${l.p?', douleur '+PN[l.p].toLowerCase():''}.</p>`:''}<button class="cta alt" data-open="${s.k}">${l?'Modifier la note':'Séance finie : noter'}</button></div>`:'')+`</section>`};
 return go(cap(J[d.getDay()])+' '+d.getDate()+' '+M[d.getMonth()].replace('décembre','déc.').replace('janvier','janv.').replace('février','févr.'),(r?r+', ':'')+'semaine '+p.w+', '+phase(p.w))+(W8.length>1?`<p class="sum">${W8.map(s=>s.b+' '+hm(s.m)).join(', puis ').toLowerCase()}. ${hm(x.tot)} au total.</p>`:'')+(sj(cur).m==='fatigue'||sj(cur).m==='douleur'?`<p class="no">${p.note}</p>`:'')+p.s.map(sec).join('')+`<p class="ft2"><button class="lnk" data-v="sem">Fatigué, une douleur, ou un jour à déplacer ?</button><button class="lnk" data-goto="eat">Repas et sommeil du jour</button></p>`},
"""+p[j:]
i=p.index("exos(){"); j=p.index("const PV=")
p=p[:i]+r"""exos(){const g=GR.filter(x=>x[0]===grp)[0],e=/etir/.test(grp),s={k:grp,b:g[1],n:e?1:3};return`<h2>Exercices</h2>${play?'':'<button class="lnk" data-play="1">Animer les planches</button>'}<div class="jump">${GR.map(x=>`<button data-grp="${x[0]}" aria-pressed="${x[0]===grp}">${x[1]}</button>`).join('')}</div><p class="m">${g[2]}</p>${SETS[grp].map((k,q)=>exB(k,s,q,-1,1)).join('')}`}};
"""+p[j:]
p=R(p,[("+tots(w)+'<div class=\"wk\">'","+(pilot(cur)?`<h3 style=\"margin:0 0 10px\">Adapter ${rel(cur)?rel(cur).toLowerCase():'le '+J[day(cur).getDay()]+' '+day(cur).getDate()}</h3>`+pilot(cur):'')+tots(w)+'<div class=\"wk\">'"),
("eat:()=>`<div class=\"pp\">","eat:()=>meal(clamp(today))+fuel(150)+`<p style=\"margin-top:22px\"><b>Les trois assiettes</b></p><div class=\"pp\">"),
("zzz:()=>`<p><b>Une soirée type","zzz:()=>zz(clamp(today)).replace(/<button.*?<\\/button>/,'')+`<p style=\"margin-top:18px\"><b>Une soirée type"),
])
open('plan9.js','w').write(p)
h=R(h,[(".leg{margin-top:16px",""".sum{margin:-6px 0 18px;text-align:center;color:var(--mut);font-style:italic}.sum::first-letter{text-transform:uppercase}
.sth strong{margin-left:auto;font-weight:400;font-style:italic;white-space:nowrap;padding-left:10px}.sth h2{font-size:24px}
.xb{margin-top:30px}.xb h3{font-size:23px}.how{margin-top:8px;max-width:66ch}
.lgd{display:flex;flex-wrap:wrap;justify-content:center;font-size:16px;line-height:1.35;margin-top:2px}.lgd span{margin:2px 9px}.lgd i,.fa dt i{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:6px}
details{margin-top:10px;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}summary{min-height:44px;display:flex;align-items:center;font-style:italic;color:var(--mut);cursor:pointer;font-size:17px}details[open]{padding-bottom:16px}details .seg{margin-top:14px}
.fa{display:grid;grid-template-columns:112px minmax(0,1fr);grid-gap:6px 10px;gap:6px 10px;margin-top:10px;font-size:17px;line-height:1.35}.fa dt{font-style:italic;color:var(--mut)}.xb>.fa{border-top:1px solid var(--line);padding-top:10px}
.tb{margin:12px 0 4px}
.ft2{margin-top:30px;border-top:1px solid var(--ink);padding-top:8px}.ft2 button{display:block;min-height:44px}.blk{padding:22px 0}.nt{margin-top:18px}.nt .cta{margin:6px 0 0}
.leg{margin-top:16px"""),
("Version du 22 décembre, 17 h 45","Version du 22 décembre, 18 h 25"),
("draw();ridge();link()","addEventListener('toggle',e=>{const k=e.target.dataset&&e.target.dataset.dk;if(k)OP[k]=e.target.open},true);\ndraw();ridge();link()"),
])
open('shell9.html','w').write(h)
