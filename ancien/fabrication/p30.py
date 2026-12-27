# --- onglet Offres à part, avec score de compatibilité et intérêt ; Veille allégée ---
# 0. données : détail du score (k) et intérêt personnel (oi)
p=RA(p,"s:S(x.s,60),v:okViz(x.v)};if(!o.a)o.q='';","s:S(x.s,60),v:okViz(x.v)};if(Array.isArray(x.k)&&x.k.length===5){const M=[35,30,15,10,10];o.k=x.k.map((n,q)=>Math.max(0,Math.min(M[q],Math.round(+n)||0)))}if(!o.a)o.q='';")
p=RA(p,"const okE=d=>{const r={lu:{},kp:[],sr:{},vu:{},of:{}};if(!d||typeof d!=='object')return r;","const okE=d=>{const r={lu:{},kp:[],sr:{},vu:{},of:{},oi:{}};if(!d||typeof d!=='object')return r;\n Object.keys(d.oi||{}).filter(k=>DI.test(k)).sort().slice(-300).forEach(k=>{const n=Math.round(+d.oi[k]);if(n>=1&&n<=5)r.oi[k]=n});")
p=RA(p,"es:{lu:{},kp:[],sr:{},vu:{},of:{}}};","es:{lu:{},kp:[],sr:{},vu:{},of:{},oi:{}}};")
p=RA(p,"/^(exos|veille|guide)$/.test(v)?v:'jour');","/^(exos|veille|guide|job)$/.test(v)?v:'jour');")
# 1. page Offres
i=p.index("const veTab=()=>{const K=veK(),T=fmtD(today);")
p=p[:i]+r"""let VJS='c';const VJK=[['Métier',35],['Logiciel et data',30],['Niveau',15],['Lieu et télétravail',10],['Salaire et employeur',10]];
const vjN=x=>{const m=/(\d{1,3})\s*$/.exec(x.g||'');return m?Math.min(100,+m[1]):0};
const vJob=(k,x)=>{const key='IT'+k+x.i,id=k+'|'+x.i,s=ST.es.of[id]||'a',n=vjN(x),ok=/^Offre/.test(x.g||''),T=fmtD(today),tt=(x.t||'').split(/\s[—–-]\s/),co=tt.length>1?tt[0]:'',ro=tt.length>1?tt.slice(1).join(' — '):x.t,it=ST.es.oi[id]||0,lv=n>=75?'hi':n>=60?'mi':'lo';
 return`<details class="vjb s-${s}" data-dk="${key}"${OP[key]?' open':''}><summary><span class="vjs ${lv}"><svg viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="19" class="vj0"/><circle cx="22" cy="22" r="19" class="vj1" stroke-dasharray="${(119.4*n/100).toFixed(1)} 119.4" transform="rotate(-90 22 22)"/></svg><b>${n||'?'}</b></span><span class="vjm"><span class="vjt">${k===T?'<i class="vnw">Nouveau</i>':''}${ok?'':'<i class="vav">À vérifier</i>'}${s!=='a'?`<i class="vob s-${s}">${VOS[s]}</i>`:''}${it?`<i class="vst5">${'★'.repeat(it)}</i>`:''}</span><b>${esc(ro)}</b>${co?`<span class="vje">${esc(co)}</span>`:''}${x.n?`<span class="vsr">${esc(x.n)}</span>`:''}</span><i class="cv"></i></summary><div class="vib">${x.k?`<div class="vjk"><p class="vos"><b>Compatibilité : ${n} sur 100</b></p>${VJK.map((a,q)=>`<div><span>${a[0]}</span><i><b style="width:${(100*x.k[q]/a[1]).toFixed(0)}%"></b></i><em>${x.k[q]}/${a[1]}</em></div>`).join('')}</div>`:`<p class="vos"><b>Compatibilité : ${n} sur 100</b></p>`}<div class="vt">${vBody(x)}</div>${x.u?`<a class="vol" href="${esc(x.u)}" target="_blank" rel="noopener noreferrer">Voir l’offre</a>`:''}<p class="vs2">${x.s?`Repérée sur : ${esc(x.s)} · `:''}reçue le ${frDL(k).toLowerCase()}${ok?'':' · page non relue, à vérifier'}</p><p class="vos"><b>Mon intérêt</b></p><div class="vj5">${[1,2,3,4,5].map(z=>`<button data-voi="${id}" data-vv="${z}" aria-pressed="${it>=z}" aria-label="${z} sur 5">${it>=z?'★':'☆'}</button>`).join('')}</div><p class="vos"><b>Où j’en suis</b></p><div class="ch vosc">${['a','i','p','e','x'].map(c=>`<button data-vof="${id}" data-vv="${c}" aria-pressed="${s===c}">${VOS[c]}</button>`).join('')}</div></div></details>`};
const veJob=()=>{const T=fmtD(today),A=vOfAll(),st=o=>ST.es.of[o.k+'|'+o.x.i]||'a',n=c=>A.filter(o=>st(o)===c).length,tn=vOf(T).length,R={e:0,p:1,i:2,a:3,x:4};
 const L=A.filter(o=>VOF==='t'?st(o)!=='x':st(o)===VOF).sort((a,b)=>VJS==='d'?(a.k<b.k?1:a.k>b.k?-1:vjN(b.x)-vjN(a.x)):VJS==='i'?((ST.es.oi[b.k+'|'+b.x.i]||0)-(ST.es.oi[a.k+'|'+a.x.i]||0))||(vjN(b.x)-vjN(a.x)):(VOF==='t'?R[st(a)]-R[st(b)]:0)||(vjN(b.x)-vjN(a.x)));
 const tile=(c,t)=>`<button class="vti${VOF===c?' on':''}" data-vofl="${VOF===c?'t':c}"><b>${n(c)}</b><span>${t}</span></button>`;
 return`<h2>Offres</h2><p class="vst">${tn?`<b>${tn} nouvelle${tn>1?'s':''}</b> ce matin.`:VE[T]&&VE[T].of?'Aucune nouvelle offre ce matin.':'La recherche de ce matin n’est pas encore arrivée.'} ${A.length-n('x')} offre${A.length-n('x')>1?'s':''} suivie${A.length-n('x')>1?'s':''} sur 30 jours.</p><section class="vsu"><div class="vtis">${tile('a','à voir')}${tile('i','intéressantes')}${tile('p','postulé')}${tile('e','entretien')}</div></section><div class="vjf"><span>Trier</span><div class="seg">${[['c','Compatibilité'],['i','Mon intérêt'],['d','Date']].map(z=>`<button data-vjs="${z[0]}" aria-pressed="${VJS===z[0]}">${z[1]}</button>`).join('')}</div></div><p class="m vjc">${VOF==='t'?'Toutes les offres':VOF==='x'?'Offres écartées':({a:'À voir',i:'Intéressantes',p:'Postulé',e:'Entretien'})[VOF]} · ${L.length}${VOF!=='t'?' · <button class="lnk" data-vofl="t">tout afficher</button>':n('x')?` · <button class="lnk" data-vofl="x">${n('x')} écartée${n('x')>1?'s':''}</button>`:''}</p>`
  +(L.length?L.map(o=>vJob(o.k,o.x)).join(''):'<p class="m" style="margin-top:18px">Aucune offre dans cette liste.</p>')
  +`<details class="vjh" data-dk="VJH"${OP.VJH?' open':''}><summary>Comment lire le score</summary><p>La <b>compatibilité</b> est calculée chaque matin par la recherche, sur 100 : ${VJK.map(a=>a[0].toLowerCase()+' sur '+a[1]).join(', ')}. À partir de 75, l’offre colle bien au profil ; entre 60 et 74, elle mérite un coup d’œil ; en dessous, elle est là faute de mieux.</p><p>« À vérifier » : la page de l’offre n’a pas pu être relue ce jour-là, la note est donc moins sûre.</p><p><b>Mon intérêt</b>, c’est ta note à toi, de 1 à 5 étoiles. Elle reste sur ce téléphone, comme le statut.</p></details>`+(DBOK?'':VOFF)};
"""+p[i:]
p=RA(p,"};\nconst PV=","};\nV.job=()=>veJob();\nconst PV=")
# 2. Veille allégée : plus de Carrière, rubriques en pastilles, « À la une »
a=p.index(" if(VS==='of'){const A=vOfAll(),n=c=>");b=p.index(" if(!K.length)return vSub()+`<h2>Veille</h2>`",a)
p=p[:a]+" if(VS==='of')VS='ed';\n"+p[b:]
p=RA(p,"[['ed','Édition'],['of','Carrière'+(no?' · '+no:'')],['quiz','Quiz'+(due?' · '+due:'')],['kp','Gardés'],['arch','Archives']]","[['ed','Édition'],['quiz','Quiz'+(due?' · '+due:'')],['kp','Gardés'],['arch','Archives']]")
p=RA(p,"st=vStat(k),all=vEd(k),L=all.filter(x=>!VT[x.c]),due=vDue(),sk=vStreak();","st=vStat(k),all=vEd(k),L=all,due=vDue(),sk=vStreak();")
p=RA(p,"kp.map(o=>o.x.c==='offres'?vOffer(o.k,o.x):vItem(o.k,o.x)).join('')","kp.map(o=>o.x.c==='offres'?vJob(o.k,o.x):vItem(o.k,o.x)).join('')")
p=RA(p,"${tile(due.length,'à réviser','data-vs=\"quiz\"',1)}${tile(nov,'offres à voir','data-vs=\"of\"',1)}</div></section>`;","${tile(due.length,'à réviser','data-vs=\"quiz\"',1)}</div></section>`;")
a=p.index(" const tools=`<div class=\"vtl\">${vOp('vth','VTH','Mes rubriques'");b=p.index("const veBrief=i=>",a)
p=p[:a]+r""" if(VRU&&!cs.some(c=>c[0]===VRU))VRU='';
 const chips=`<div class="xfr vrf"><div class="xsc"><button data-vru="" aria-pressed="${!VRU}">À la une</button>${cs.map(c=>`<button data-vru="${c[0]}" aria-pressed="${VRU===c[0]}">${c[1]} <b>${L.filter(x=>x.c===c[0]).length}</b></button>`).join('')}</div></div>`;
 const sec=(c,full)=>{const Lc=L.filter(x=>x.c===c[0]),nl=Lc.filter(x=>vLu(k,x.i)).length,lead=Lc.filter(x=>!vLu(k,x.i))[0]||Lc[0],rest=Lc.length-1;return`<section class="vru c-${c[0]}"><h3 class="vrh">${vIc(c[0])}<b>${c[1]}</b><span>${Lc.length} sujet${Lc.length>1?'s':''} · ${vMin(Lc)} min${nl?' · '+nl+' lu'+(nl>1?'s':''):''}</span></h3><div class="vrc">${full?Lc.map((x,j)=>vRow(k,x,j===0)).join(''):vRow(k,lead,true)+(rest>0?`<button class="vmore" data-vru="${c[0]}">${rest} autre${rest>1?'s':''} sujet${rest>1?'s':''} ›</button>`:'')}</div></section>`};
 const R=L.filter(x=>x.r),rec=R.length?vFold('vrb vrc2','RC'+k,`<b>L’essentiel de l’édition</b><span>${R.length} phrases</span>`,`<ol class="vrl">${R.map(x=>`<li>${esc(x.r)}</li>`).join('')}</ol>`,false):'';
 if(VRU)return vSub()+hd+chips+sec(cs.filter(c=>c[0]===VRU)[0],1);
 return vSub()+hd+chips+suivi+cs.map(c=>sec(c,0)).join('')+rec+`<div class="vend">${st.lu<st.n?`<button class="cta alt" data-vall="${k}">Tout marquer comme lu</button>`:'<p class="vsc"><b>Édition lue.</b></p>'}${nq2?`<button class="cta" data-vs="quiz">Me tester : ${nq2} question${nq2>1?'s':''}</button>`:''}</div>`};
let VRU='';
"""+p[b:]
open('plan9.js','w').write(p)
# 3. coque : onglet, gestes
h=RA(h,'<button data-v="guide"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/>','<button data-v="job"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 8.5h16V19H4zM9 8.500V5.500h6v3M4 13h16"/></svg><span>Offres</span></button><button data-v="guide"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/>')
h=RA(h," if(t.va!==undefined){VAR9=t.va||null;"," if(t.vs==='of'||t.vgo==='of'){v='job';draw();top();return}\n if(t.vru!==undefined){VRU=t.vru;draw();top();return}\n if(t.vjs){VJS=t.vjs;const y=scrollY;draw();scrollTo(0,y);return}\n if(t.voi){const id9=t.voi,n9=+t.vv;vSet(e=>{if(e.oi[id9]===n9)delete e.oi[id9];else e.oi[id9]=n9});return}\n if(t.va!==undefined){VAR9=t.va||null;")
h=RA(h," if(t.vs){VS=t.vs;VAR9=null;draw();top();return}"," if(t.vs){VS=t.vs;VAR9=null;VRU='';draw();top();return}")
D='html[data-th=dark]'
CSS=f"""
/* onglet Offres */
nav button span{{white-space:nowrap}}nav button{{font-size:10.5px;letter-spacing:-.01em}}
html[data-pg=job] body{{background-image:{_bg('#cdbbd6','#c9d9dc',25)}}}
.vjf{{display:flex;align-items:center;margin:14px 0 4px}}.vjf>span{{font:600 13px var(--sans);color:var(--mut);margin-right:10px}}.vjf .seg{{flex:1 1 auto;margin:0;max-width:none}}.vjf .seg button{{min-height:38px;font-size:13px;padding:0 4px}}.vjc{{margin:10px 2px 8px;font-size:14px}}
.vjb{{background:var(--card);border-radius:var(--r);box-shadow:var(--sh1);margin:10px 0;padding:0 14px}}.vjb>summary{{display:flex;align-items:center;list-style:none;padding:14px 0;min-height:0;font-style:normal;color:var(--ink)}}.vjb>summary::-webkit-details-marker{{display:none}}
.vjs{{position:relative;flex:none;width:52px;height:52px;margin-right:12px;display:flex;align-items:center;justify-content:center}}.vjs svg{{position:absolute;left:0;top:0;width:100%;height:100%}}.vj0{{fill:none;stroke:var(--line);stroke-width:4}}.vj1{{fill:none;stroke:var(--mut);stroke-width:4;stroke-linecap:round}}.vjs b{{position:relative;font:700 17px/1 var(--sans)}}
.vjs.hi .vj1{{stroke:#3f8a55}}.vjs.mi .vj1{{stroke:#d9a441}}.vjs.hi b{{color:#2c6b3f}}{D} .vjs.hi b{{color:#8fd0a2}}
.vjm{{flex:1 1 auto;display:block}}.vjm>b{{display:block;font:600 16.5px/1.25 var(--sans)}}.vje{{display:block;font:600 14px/1.3 var(--sans);color:#7a5a86;margin-top:2px}}{D} .vje{{color:#c9a9cd}}.vjm .vsr{{display:block;font:13px/1.35 var(--sans);color:var(--mut);margin-top:3px}}
.vjt{{display:block}}.vjt i{{display:inline-block;font:700 11px/1 var(--sans);font-style:normal;letter-spacing:.03em;border-radius:20px;padding:4px 8px;margin:0 5px 6px 0}}.vnw{{background:var(--bloc);color:#fff}}.vav{{border:1px solid var(--line);color:var(--mut)}}.vst5{{color:#c58a1c;padding-left:0!important;letter-spacing:.05em!important}}
.vjb.s-x>summary .vjm>b{{color:var(--mut);font-weight:500;text-decoration:line-through}}.vjb .vib{{padding:0 0 16px}}
.vjk{{margin-bottom:12px}}.vjk div{{display:flex;align-items:center;margin-top:7px;font-size:13px}}.vjk span{{flex:none;width:136px;color:var(--mut)}}.vjk i{{flex:1 1 auto;height:6px;border-radius:3px;background:var(--soft);overflow:hidden}}.vjk i b{{display:block;height:100%;background:#7a5a86;border-radius:3px}}{D} .vjk i b{{background:#c9a9cd}}.vjk em{{flex:none;width:46px;text-align:right;font-style:normal;font-weight:600;font-variant-numeric:tabular-nums}}
.vj5{{display:flex;margin-top:4px}}.vj5 button{{width:44px;height:44px;font-size:26px;line-height:1;color:#8e887a;padding:0}}{D} .vj5 button{{color:#7f8f8c}}{D} .vj5 [aria-pressed=true]{{color:#e0b352}}.vj5 [aria-pressed=true]{{color:#d9a441}}
.vjh{{margin:22px 2px 0;font-size:14px;color:var(--mut)}}.vjh summary{{font-weight:600;color:var(--ink);padding:8px 0}}.vjh p{{margin-top:8px}}.vjh b{{color:var(--ink)}}
/* veille allégée */
.vrf{{margin:12px -16px 2px}}.vrf .xsc b{{font-weight:700;margin-left:3px;opacity:.7}}.vmore{{display:block;width:100%;text-align:left;border-top:1px solid var(--line);padding:13px 16px;font:600 14px var(--sans);color:var(--c)}}.vru{{margin-top:20px}}.vsu{{margin-top:12px}}
"""
i=h.rindex('</style>');h=h[:i]+CSS+h[i:]
h=_re.sub(r"Version du \d+ [a-zéû]+, \d+ h \d+",VER17,h)
open('shell9.html','w').write(h)
