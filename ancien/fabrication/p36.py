# --- coque « fil du jour » : quatre mini-applis en haut, barre du bas propre à chaque mini-appli, accueil = fil du jour ---
import json,os
_AT=os.environ.get('ATELIER') or ('../..' if os.path.exists('../../site/src/lib/coque.json') else '/home/claude/atelier')
CQ=json.load(open(_AT+'/site/src/lib/coque.json')); QI=CQ['icones']
COQ=open(_AT+'/site/src/styles/coque.css').read()
_sv=lambda d:'<svg viewBox="0 0 24 24" aria-hidden="true">'+d+'</svg>'
# 1. gabarit : titre cliquable, pastilles des mini-applis, barre du bas vide (remplie à chaque dessin)
NV0=dict(re.findall(r'<button data-v="(\w+)"><svg[^>]*>(.*?)</svg><span>',h))
assert all(k in NV0 for k in ('jour','sem','exos','guide')),NV0.keys()
h,n_=re.subn(r'<div id="nav">.*?</div></nav>','<div id="nav"></div></nav>',h,count=1,flags=re.S); assert n_==1
h=RA(h,'<h1>Cap sur Oléron</h1>','<h1><button data-v="fil" aria-label="Cap sur Oléron : retour à l’accueil">Cap sur Oléron</button></h1>')
_mi=lambda k,n,at,tag='button':'<%s class="mi-%s" data-mi="%s" %s><span class="mp">%s</span>%s</%s>'%(tag,k,k,at,_sv(QI[k]),n,tag)
MINIS='<div class="minis" id="minis">'+_mi('sport','Sport','data-v="jour"')+_mi('veille',[m['nom'] for m in CQ['minis'] if m['cle']=='veille'][0],'data-v="veille"')+_mi('dessin','Dessin','href="dessin/"','a')+_mi('offres','Offres','data-v="job"')+'</div>'
h=RA(h,'<p id="left"></p></div>','<p id="left"></p></div>'+MINIS)
# 2. adresse des données : servie depuis /atelier/, l'appli lit la veille écrite dans /training/
h=RA(h,"const web=()=>{","const VB=/\\/atelier\\//.test(location.pathname)?'/training/':'';\nlet DFJ=null;\nconst web=()=>{")
h=RA(h,"G('veille/'+k+'.'+z+'.json')","G(VB+'veille/'+k+'.'+z+'.json')")
h=RA(h,"fetch('veille/'+k9+","fetch(VB+'veille/'+k9+")
p=RA(p,"G('veille/index.'+s+'.json')","G(VB+'veille/index.'+s+'.json')")
h=RA(h,"if(v==='jour'||v==='veille'){const y=sc","if(v==='fil'||v==='jour'||v==='veille'){const y=sc",2)
# l'idée de dessin du jour vient des pages Dessin du site
h=RA(h,"\n syn(2);const bust=","\n fetch('dessin/fil.json?'+Math.floor(Date.now()/36e5)).then(r=>r.ok?r.json():null).then(d=>{if(d&&Array.isArray(d.defis)){DFJ=d;if(v==='fil'){const y=scrollY;draw();scrollTo(0,y)}}}).catch(()=>{});\n syn(2);const bust=")
# 3. navigation
p=RA(p,"let cur=clamp(today),v='jour',mo=","let cur=clamp(today),v=({sport:'jour',veille:'veille',offres:'job'})[(location.hash||'').slice(1)]||'fil',mo=")
p=RA(p,"document.querySelectorAll('#nav button').forEach(b=>b.dataset.v===v||b.dataset.v==='sem'&&PV.indexOf(v)>=0?b.setAttribute('aria-current','page'):b.removeAttribute('aria-current'))};","navB()};")
p=RA(p,"const vSub=()=>{","const vSub=()=>{return'';")
p=RA(p,"<section class=\"vsu\"><div class=\"vtis\">${tile('a','à voir')}${tile('i','intéressantes')}${tile('p','postulé')}${tile('e','entretien')}</div></section>","")
h=RA(h,"if(t.v){v=t.v;VAR9=null;","if(t.v){v=t.v;VAR9=null;if(v==='fil'){draw();scrollTo(0,0);return}")
h=RA(h," if(t.bth!==undefined){"," if(t.fgo!==undefined){v='veille';VS='ed';if(t.fgo)VD=t.fgo;VAR9=null;draw();scrollTo(0,0);return}\n if(t.bth!==undefined){")
JS=r"""/* ---- coque : mini-applis, barre du bas, fil du jour ---- */
const QI=@@QI@@,NV0=@@NV0@@;
const APP=()=>v==='fil'?'fil':v==='veille'?'veille':v==='job'?'offres':'sport';
const NB=(at,ic,lab,on,n)=>`<button ${at}${on?' aria-current="page"':''}><svg viewBox="0 0 24 24" aria-hidden="true">${ic}</svg><span>${lab}</span>${n?`<i class="nb">${n}</i>`:''}</button>`;
const navB=()=>{const a=APP();document.documentElement.setAttribute('data-app',a);let o='';
 if(a!=='fil'){o=`<button class="maison" data-v="fil" aria-label="Retour à l’accueil"><svg viewBox="0 0 24 24" aria-hidden="true">${QI.jour}</svg><span>Accueil</span></button>`;
  if(a==='sport')o+=NB('data-v="jour"',NV0.jour,'Séance',v==='jour'||v==='seance')+NB('data-v="sem"',NV0.sem,'Plan',PV.indexOf(v)>=0)+NB('data-v="exos"',NV0.exos,'Exos',v==='exos'||v==='exo')+NB('data-v="guide"',NV0.guide,'Guide',v==='guide');
  else if(a==='veille'){const s=VS==='of'?'ed':VS;o+=NB('data-vs="ed"',QI.veille,'Édition',s==='ed')+NB('data-vs="arch"',QI.biblio,'Biblio',s==='arch')+NB('data-vs="quiz"',QI.quiz,'Quiz',s==='quiz',vDue().length)+NB('data-vs="kp"',QI.gardes,'Gardés',s==='kp')}
  else{const A=vOfAll(),n=c=>A.filter(z=>(ST.es.of[z.k+'|'+z.x.i]||'a')===c).length;o+=[['a','avoir','À voir'],['i','retenues','Retenues'],['p','postule','Postulé'],['e','entretien','Entretien']].map(z=>NB(`data-vofl="${VOF===z[0]?'t':z[0]}"`,QI[z[1]],z[2],VOF===z[0],n(z[0]))).join('')}}
 $('nav').innerHTML=o;
 [].forEach.call(document.querySelectorAll('#minis [data-mi]'),b=>b.dataset.mi===a?b.setAttribute('aria-current','page'):b.removeAttribute('aria-current'));
 try{history.replaceState(null,'',location.pathname+location.search+(a==='fil'?'':'#'+a))}catch(e){}};
V.fil=()=>{cur=clamp(today);const T=fmtD(today),p=P[cur],d=day(cur),K=veK();let o=`<p class="fdt">${cap(J[d.getDay()])} ${d.getDate()} ${M[d.getMonth()]} · semaine ${p.w} sur ${P[P.length-1].w}</p>`;
 {const k=K.indexOf(T)>=0?T:K[0];
  if(k){const st=vStat(k),L=vEd(k),a=L.filter(x=>x.c==='actu')[0]||L[0],f=L.filter(x=>x.c==='fond')[0];
   o+=`<p class="titre-m">${k===T?'Ce matin · à lire':'À lire · édition '+(k===vAdd(T,-1)?'d’hier':'du '+frD(k))}</p><button class="fil" data-fgo="${k}"><span class="vk"><span class="vg k-veille">Veille</span><span>${st.n} sujet${st.n>1?'s':''} · ${st.min} min${st.lu?' · '+st.lu+' lu'+(st.lu>1?'s':''):''}</span></span><b>${a?esc(a.t):'L’édition du jour'}</b>${f&&f!==a?`<span class="m">Grand format : ${esc(f.t)}</span>`:''}</button>`}
  else o+=`<p class="titre-m">À lire</p><button class="fil" data-fgo=""><span class="vk"><span class="vg k-veille">Veille</span></span><b>La prochaine édition arrive demain matin</b></button>`}
 {const S=p.s.filter(s=>s.m||(s.li&&s.li.length)),R=S.filter(s=>s.m),tot=R.reduce((a,s)=>a+s.m,0),todo=R.filter(s=>!sDn(cur,s)),n=todo[0],dn=R.length-todo.length;
  o+=`<p class="titre-m">À faire</p><div class="fil"><span class="vk"><span class="vg k-sport">Sport</span><span>${tot?hm(tot):'Repos'}${dn?' · '+dn+' faite'+(dn>1?'s':''):''}</span></span>`;
  if(n){const rest=todo.slice(1).map(s=>s.b.charAt(0).toLowerCase()+s.b.slice(1));o+=`<b>${n.b}</b>${rest.length?`<span class="m">Puis ${rest.join(', ')}</span>`:''}`+(SETS[n.k]&&SETS[n.k].length&&n.k!=='tests'?`<button class="cta" data-pl="${n.k}">${PY&&!PY.fin&&PY.sk===n.k&&PY.d===cur?'Reprendre la séance':'Lancer la séance'}</button>`:`<button class="cta" data-v="jour">Voir la séance</button>`)}
  else if(R.length)o+=`<b>C’est fait pour aujourd’hui</b><span class="m">${R.map(s=>s.b).join(', ')}</span><button class="cta alt" data-v="sem">Voir la semaine</button>`;
  else o+=`<b>${S[0]?S[0].b:'Repos'}</b><span class="m">Pas de séance aujourd’hui.</span><button class="cta alt" data-v="sem">Voir la semaine</button>`;
  o+='</div>'}
 {let c='';try{if(DFJ){const F=JSON.parse(localStorage.getItem('atelier-dessin')||'{}')||{},A=DFJ.defis.filter(x=>x.image),B=A.filter(x=>!F['defi/'+x.id]),L=B.length?B:A,x=L[Math.floor(Date.now()/864e5)%(L.length||1)],le=DFJ.lecons||[],nx=le.filter(l=>!F['lecon/'+l.id])[0];
   if(x)c=`<div class="fil"><a href="dessin/defi/${esc(x.id)}/"><span class="ph"><img src="${esc(x.image)}" alt="" onerror="this.parentNode.className+=' absente'"></span><span class="vk"><span class="vg k-dessin">Dessin</span><span>${esc(x.envie)} · ${esc(x.duree)}</span></span><b>${esc(x.titre)}</b></a>${nx?`<a class="suite" href="dessin/lecon/${esc(nx.id)}/">Ou la suite du parcours : séance ${nx.rang} sur ${le.length} ›</a>`:''}</div>`}}catch(e){}
  o+=`<p class="titre-m">Si tu as vingt minutes</p>`+(c||`<a class="fil" href="dessin/"><span class="vk"><span class="vg k-dessin">Dessin</span><span>Mur · Parcours · Séries</span></span><b>Une idée à dessiner</b></a>`)}
 {const N=vOf(T).map(x=>({k:T,x})),A=vOfAll().filter(z=>(ST.es.of[z.k+'|'+z.x.i]||'a')==='a'),bst=(N.length?N:A).slice().sort((a,b)=>vjN(b.x)-vjN(a.x))[0];
  o+=`<p class="titre-m">Côté métier</p><button class="fil" data-v="job"><span class="vk"><span class="vg k-offres">Offres</span><span>${N.length?N.length+' nouvelle'+(N.length>1?'s':''):A.length+' à voir'}</span></span><b>${bst?esc(bst.x.t):'Aucune offre à trier'}</b>${bst&&vjN(bst.x)?`<span class="m">Compatibilité ${vjN(bst.x)} sur 100</span>`:''}</button>`}
 return o};
"""
JS=JS.replace('@@QI@@',json.dumps(QI,ensure_ascii=False)).replace('@@NV0@@',json.dumps({k:NV0[k] for k in ('jour','sem','exos','guide')},ensure_ascii=False))
p=RA(p,"const PV=['sem','mois','vol','prog'];\nconst draw=","const PV=['sem','mois','vol','prog'];\n"+JS+"const draw=")
open('plan9.js','w').write(p)
CSS=COQ+"""
/* coque dans l'appli d'origine */
html[data-app=fil] nav{display:none}html[data-app=fil] main{padding-bottom:60px}
#nav button{position:relative}
.k-sport{color:var(--run)}.k-veille{color:#4f7a5a}.k-dessin{color:var(--bloc)}.k-offres{color:#a8791f}
html[data-th=dark] .k-veille{color:#a9c3a0}html[data-th=dark] .k-offres{color:#e0b352}
html[data-app=fil] main>.fdt{margin-top:2px}
"""
i=h.rindex('</style>');h=h[:i]+CSS+h[i:]
open('shell9.html','w').write(h)
