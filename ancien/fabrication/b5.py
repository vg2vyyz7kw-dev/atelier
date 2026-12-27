import re
p=open('plan2.js').read(); h=open('shell.html').read()
def R(s,rs):
    for a,b in rs:
        assert a in s,a[:90]; s=s.replace(a,b,1)
    return s
# le titre brut est gardé pour pouvoir changer la durée
p=R(p,[("t:m&&!/\\d (h|min)/.test(t)?t+', '+hm(m):t,m,","b:t,t:m&&!/\\d (h|min)/.test(t)?t+', '+hm(m):t,m,"),
("const plan=i=>{","const plan=(i,E)=>{"),("lg=LONG[w-1]","lg=E[w-1]"),
])
i=p.index("const P=[...Array(N)]"); j=p.index("/* ---- vues ---- */")
p=p[:i]+r"""/* ---- suivi : ce que tu coches fait bouger le plan ----
   ST.j[i] = {m:'ok'|'fatigue'|'douleur', k:'y'|'n', o:jour du plan placé ici}   ST.lv = {semaine: 1 ou 0.8} */
const ST={j:{},lv:{}};
const sj=i=>ST.j[i]||{};
const org=i=>{const o=sj(i).o;return o>=0&&o<N&&Math.floor(o/7)===Math.floor(i/7)?o:i};
const kOf=i=>sj(i).k||(i===0?'y':'');
const lvl=w=>{let f=1;for(let q=1;q<=w;q++)if(ST.lv[q])f=ST.lv[q];return f};
const r5=x=>Math.max(5,Math.round(x/5)*5);
const redo=(s,m)=>Object.assign(s,{m,t:s.b+', '+hm(m)});
const longs=()=>{const E=[],real=[];LONG.forEach((lg,k)=>{if(!lg){E.push(0);return}
 const last=Math.max(...[120].concat(real).slice(k?-4:0)),cap2=Math.floor(Math.max(last,60)*1.12/5)*5;let m=Math.min(lvl(k+1)<1?r5(lg*.8):lg,cap2);
 const base=k*7+5;let at=base;for(let q=k*7;q<k*7+7;q++)if(org(q)===base)at=q;
 E.push(m);real.push(kOf(at)==='n'?0:sj(at).m==='douleur'?0:sj(at).m==='fatigue'?r5(m*.6):m)});return E};
const build=(i,E)=>{const o=org(i),p=plan(o,E),mood=sj(i).m,race=p.f==='race';p.lg=o%7===5&&p.w<15;p.o=o;
 if(lvl(p.w)<1&&!race&&p.w<15)p.s.forEach(s=>{if((s.c==='run'||s.c==='bloc')&&s.m&&!p.lg){redo(s,r5(s.m*.8));s.li=s.li.concat(['Charge allégée : enlève une ou deux répétitions, ou un ou deux blocs.'])}});
 if(race)return p;
 if(mood==='fatigue'){p.s=p.s.filter(s=>s.c!=='renfo');p.s.forEach(s=>{if(s.c==='run'&&s.m){if(p.lg){redo(s,r5(s.m*.6));s.li=['Raccourcie de 40 %. Très facile, marche quand tu veux.','Mange et bois comme prévu.']}else{s.b='Footing facile';redo(s,Math.min(30,s.m));s.li=['Très tranquille, ou marche 30 min.']}}if(s.c==='bloc'&&s.m){s.b='Bloc facile';redo(s,Math.min(60,s.m));s.li=['Loin de ton maximum. Rentre dès que tu sens que ça tire.']}});p.note='Jour allégé parce que tu es fatigué : pas de renfo, tout en facile. Couche-toi 30 min plus tôt.'}
 if(mood==='douleur'){p.s=[S('calm','Repos','Repos adapté',0,['Pas de course, pas de saut, pas de bloc aujourd’hui.','Si ça ne fait pas mal : vélo doux, nage ou marche, 30 min.','Demain, reprends seulement si la marche et les escaliers sont sans douleur.','Tu boites, ça gonfle, ou ça dure plus d’une semaine : vois un kiné ou un médecin.'])];p.f='repos';p.note='Journée remplacée à cause de la douleur.'}
 return p};
let P=[],W=[],E=[];
const sum=(a,c)=>a.reduce((t,p)=>t+p.s.filter(s=>s.c===c).reduce((u,s)=>u+s.m,0),0);
const load=a=>{const r={run:sum(a,'run'),bloc:sum(a,'bloc'),renfo:sum(a,'renfo'),calm:sum(a,'calm')};r.tot=r.run+r.bloc+r.renfo+r.calm;return r};
const rebuild=()=>{E=longs();P=[...Array(N)].map((_,i)=>build(i,E));W=LONG.map((_,k)=>{const a=P.slice(k*7,k*7+7),r=load(a);r.lg=a.reduce((t,p)=>t+(p.lg?sum([p],'run'):0),0);r.km=Math.round((r.run-r.lg)/6+r.lg/(k<4?6:7.2));r.ok=load(a.filter((p,q)=>kOf(k*7+q)==='y')).tot;return r})};
rebuild();
const MX=770;

"""+p[j:]
p=re.sub(r"const dayV=i=>.*\n","const dayV=i=>load([P[i]]);\n",p)
p=R(p,[("LONG[w-1])}.</p></div>`","x.lg)}.</p></div>`"),
("cette semaine${w===15?', plus les 100 km':''}</p>","prévues${w===15?', plus les 100 km':''}</p>${x.ok?`<p class=\"m\">Déjà fait : <b style=\"color:var(--ink)\">${hm(x.ok)}</b></p>`:''}"),
("longue ${hm(LONG[k])}`}","longue ${hm(x.lg)}`}${x.ok?`, fait ${hm(x.ok)}`:''}"),
("const GR=[",r"""const seg=(n,on,o)=>`<div class="seg" role="group">${o.map(q=>`<button data-set="${n}" data-val="${q[0]}" aria-pressed="${on===q[0]}">${q[1]}</button>`).join('')}</div>`;
const tired=()=>{let n=0;for(let q=today-3;q<=today;q++)if(sj(q).m==='fatigue'||sj(q).m==='douleur')n++;return n>=3&&lvl(P[clamp(today)].w)===1};
const pilot=i=>{const p=P[i],r=p.f==='race';if(r)return'';const a=i>=today&&i<=today+1||sj(i).m,b=i<=today,c=i>=today&&i%7<6&&p.w<15&&!kOf(i);
 return a||b||c?`<section class="pil">${a?`<p><b>Tu te sens comment ?</b></p>${seg('m',sj(i).m,[['ok','En forme'],['fatigue','Fatigué'],['douleur','Douleur']])}`:''}${b?`<p><b>Séance du jour</b></p>${seg('k',kOf(i),[['y','Fait'],['n','Pas fait']])}`:''}${c?`<button class="lnk" data-swap="${i}">Échanger avec ${i===today?'demain':'le lendemain'}</button>`:''}${tired()?`<p class="al">Trois jours de fatigue ou de douleur sur quatre. <button class="lnk" data-set="lv" data-val="0.8">Passer en charge allégée</button></p>`:''}<p class="m" id="sync">${SY}</p></section>`:''};
let SY='';
const GR=["""),
("+(p.note?`<p style=\"margin-bottom:14px;","+pilot(cur)+(p.note?`<p style=\"margin-bottom:14px;"),
("Touche une semaine pour l’ouvrir.</p>","Touche une semaine pour l’ouvrir.</p><section class=\"pil\"><p><b>Charge à partir de cette semaine</b></p>${seg('lv',String(lvl(P[clamp(today)].w)),[['1','Normale'],['0.8','Allégée, −20 %']])}<p class=\"m\">Une sortie longue ratée ou raccourcie fait baisser les suivantes, pour ne pas dépasser d’environ 10 % la plus longue du mois.</p></section>"),
("${x.tot?hm(x.tot):''}</span>","${x.tot?hm(x.tot):''}${kOf(i)==='y'?'<em>fait</em>':kOf(i)==='n'?'<em class=\"no\">pas fait</em>':''}</span>"),
("<b>${k}</b>${p.s","<b>${k}${kOf(i)==='y'?' ✓':''}</b>${p.s"),
])
h=R(h,[(".leg{margin-top",""".pil{background:var(--soft);border-radius:10px;padding:14px 16px;margin-bottom:20px}.pil p+.seg{margin-top:8px}.seg+p{margin-top:14px}.pil .m{font-size:14px;margin-top:10px}.pil #sync:empty{display:none}
.seg{display:flex;border:1px solid var(--rock);border-radius:22px;overflow:hidden;background:var(--bg);max-width:460px}.seg button{flex:1;padding:0 6px;font-size:15px;font-weight:600}.seg button+button{border-left:1px solid var(--rock)}.seg [aria-pressed=true]{background:var(--run);color:#fff}
.lnk{text-decoration:underline;font-weight:600;padding:0;margin-top:6px;text-align:left}.al{margin-top:12px;font-weight:600}
.wk em{display:block;font-style:normal;font-weight:800;color:var(--run);margin-top:3px}.wk em.no{color:var(--bloc)}
.leg{margin-top"""),
("const t=b.dataset;","const t=b.dataset;if(t.set||t.swap){act(t);return}"),
("draw();ridge();addEventListener(",r"""const LS='cap-oleron-1';let db=null,pend={};
const store=()=>{try{localStorage.setItem(LS,JSON.stringify({j:ST.j,lv:ST.lv,pend}))}catch(e){}};
const say=t=>{SY=t;const e=$('sync');if(e)e.textContent=t};
const okJ=d=>{const r={};if(['ok','fatigue','douleur'].indexOf(d.m)>=0)r.m=d.m;if(d.k==='y'||d.k==='n')r.k=d.k;if(typeof d.o==='number')r.o=d.o;return r};
const okL=d=>{const r={};for(const q in d||{})if(+q>=1&&+q<=15&&(d[q]===1||d[q]===.8))r[+q]=d[q];return r};
let busy=false;
const push=async()=>{if(!db||busy)return;busy=true;try{let q;while((q=Object.keys(pend)[0])){const n=pend[q],body=q==='lv'?{lv:ST.lv}:Object.assign({date:fmtD(+q)},ST.j[q]||{});await db.doc(q==='lv'?'reglages/charge':'jours/j'+q).set(body);if(pend[q]===n)delete pend[q];store()}say('Enregistré. Claude peut lire ce suivi.')}catch(e){say('Enregistré sur cet appareil seulement.')}busy=false};
const fmtD=i=>{const d=day(i);return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)};
let seq=0;const touch=q=>{pend[q]=++seq+Date.now()};
const again=()=>{rebuild();draw();ridge()};
const act=t=>{if(t.swap){const i=+t.swap,a=org(i),c=org(i+1);ST.j[i]=Object.assign({},sj(i),{o:c});ST.j[i+1]=Object.assign({},sj(i+1),{o:a});touch(i);touch(i+1)}
 else if(t.set==='lv'){ST.lv=Object.assign({},ST.lv);ST.lv[P[clamp(today)].w]=+t.val;touch('lv')}
 else{const n=Object.assign({},sj(cur));if(n[t.set]===t.val)delete n[t.set];else n[t.set]=t.val;ST.j[cur]=n;touch(cur)}
 SY=db?'Enregistrement…':'Enregistré sur cet appareil.';store();again();push()};
try{const s=JSON.parse(localStorage.getItem(LS)||'{}');for(const q in s.j||{})ST.j[+q]=okJ(s.j[q]);ST.lv=okL(s.lv);pend=s.pend||{};rebuild()}catch(e){}
const link=async()=>{if(!window.claude||!claude.use)return;const d=await claude.use('db');if(!d)return;
 let r1=false,r2=false;const go2=()=>{if(r1&&r2){db=d;push()}};
 d.collection('jours').onSnapshot(s=>{if(s.metadata&&s.metadata.fromCache)return;let ch=false;s.docs.forEach(x=>{const q=+String(x.id).slice(1);if(!(q>=0&&q<N)||pend[q])return;const n=okJ(x.data());if(JSON.stringify(n)!==JSON.stringify(sj(q))){ST.j[q]=n;ch=true}});r1=true;if(ch){store();again()}go2()},()=>say('Enregistré sur cet appareil seulement.'));
 d.doc('reglages/charge').onSnapshot(s=>{if(s.metadata&&s.metadata.fromCache)return;if(s.exists&&!pend.lv){const n=okL(s.data().lv);if(JSON.stringify(n)!==JSON.stringify(ST.lv)){ST.lv=n;store();again()}}r2=true;go2()},()=>{})};
draw();ridge();link().catch(()=>{});addEventListener("""),
])
h=R(h,[("chaque exercice est dessiné et animé.","chaque exercice est dessiné et animé. On indique sa forme et si la séance est faite, et le plan s'adapte.")])
open('plan2.js','w').write(p);open('shell.html','w').write(h)
