import re,subprocess,datetime
d=open('draw.js').read(); v=open('var.js').read()
Xb=d[d.index("/* n nom, q dose"):d.index("const SETS={")]
Xb=re.sub(r"\n(sdt|saut|stup|rowi|tbra|pall|emol|eisc|efes|edos):\{n:.*","",Xb)
va=v[:v.index("const mark=")]
arrow=v[v.index("/* flèche"):v.index("/* grand schéma")].replace('stroke="var(--soft)" stroke-width="5"','stroke="#f4f0e6" stroke-width="4"').replace('stroke="var(--ink)" stroke-width="1.8"','stroke="#b23a22" stroke-width="1.1"').replace('stroke="var(--ink)" stroke-width="2.2"','stroke="#b23a22" stroke-width="1.1"')
te=v[v.index("/* technique en dévers"):v.index("const duo=")]
e2=open('eng2.js').read().replace('@@ARROW@@',arrow).replace('@@TE@@',te)
open('draw9.js','w').write(open('eng.js').read()+Xb+va+e2)

def R(s,rs):
    for a,b in rs:
        assert a in s,a[:100]; s=s.replace(a,b,1)
    return s
p=open('plan7.js').read()
# séance : tout se lit en défilant
i=p.index("/* ---- séance guidée ---- */"); j=p.index("/* cycle de force */")
p=p[:i]+r"""/* ---- séance : tout se lit en défilant ; séries et minuteur restent facultatifs ---- */
let DN={};
const curS=()=>ses&&P[ses.i].s.filter(s=>s.k===ses.k)[0];
const dots=(n,d,x,sk)=>`<div class="sets" data-x="${sk}-${x}">${[...Array(n)].map((_,q)=>`<button data-tick="${q}" data-x="${x}" data-sk="${sk}" aria-pressed="${q<d}" aria-label="Série ${q+1}">${q<d?'✓':q+1}</button>`).join('')}</div>`;
const vseg=k=>VA[k]?`<div class="seg vs">${['f','','d'].map(l=>l&&!VA[k][l]?'':`<button data-nv="${k}" data-l="${l}" aria-pressed="${lv(k)===l}">${NV[l]}</button>`).join('')}</div>`:'';
const expl=k=>{const x=gx(k,lv(k));return`<dl class="xp"><dt>Comment</dt><dd>${x.s}</dd><dt>Attention</dt><dd>${X[k].e}</dd><dt>Pourquoi</dt><dd>${WHY[k]}</dd></dl>`};
const exB=(k,s,q,i)=>{const w=P[clamp(i<0?today:i)].w,n=setsOf(s),ds=dose(k,w),t=secs(ds),two=/côté|jambe|bras/.test(ds),d=DN[i+'.'+s.k+'.'+k]||0,L=SETS[s.k],act=i===today;
 return`<article class="xb"><p class="st">${s.b}, exercice ${q+1} sur ${L.length}</p><div class="hx"><h3>${X[k].n}</h3><strong>${n>1?n+' × ':''}${ds}</strong></div>${lv(k)?`<p class="m">Variante : ${gx(k,lv(k)).t.toLowerCase()}</p>`:''}<div class="bg">${big(k,lv(k))}</div>${capt(k)}${expl(k)}${vseg(k)}${act?(n>1?dots(n,d,k,s.k):'')+`<div id="tm-${s.k}-${k}">${T&&T.x===k&&T.sk===s.k?tmV():''}</div>`+(t?`<button class="cta alt" data-hold="${t}" data-two="${two?1:''}" data-x="${k}" data-sk="${s.k}">Minuteur ${t<60?t+' s':t/60+' min'}${two?' par côté':''}</button>`:''):''}</article>`};
const sesV=()=>{const s=curS();if(!s){v='jour';return V.jour()}return`<div class="sh"><button data-ses="quit" aria-label="Fermer">✕</button></div>`+finV(s)};
const finV=s=>{const f=ses.f;return`<h2>C’était comment ?</h2><p class="m">${s.b}. Vingt secondes, et le plan s’ajuste.</p><h3>Durée réelle</h3><div class="stp"><button data-fd="-5" aria-label="Moins 5 minutes">−</button><b>${hm(f.d)}</b><button data-fd="5" aria-label="Plus 5 minutes">+</button></div><h3>Effort ressenti</h3><div class="eb tap">${[1,2,3,4,5,6,7,8,9,10].map(n=>`<button data-fe="${n}" class="z${n<5?1:n<8?2:3}${f.e===n?' on':''}" aria-pressed="${f.e===n}">${n}</button>`).join('')}</div><p class="m">${f.e?f.e<5?'Facile : tu aurais pu continuer longtemps.':f.e<8?'Soutenu : tu étais content de finir.':'Très dur : à garder rare.':'1 = promenade, 10 = tout donné.'}</p><h3>Une douleur ?</h3><div class="jump"><button data-fp="" aria-pressed="${!f.p}">Non</button>${Object.keys(PN).map(z=>`<button data-fp="${z}" aria-pressed="${f.p===z}">${PN[z]}</button>`).join('')}</div>${f.p?'<p class="m">Une douleur, pas des courbatures. Demain, la page te proposera d’adapter la journée.</p>':''}<div class="bt"><button data-ses="quit">‹ Retour</button><button class="cta" data-ses="save">Enregistrer</button></div>`};
/* minuteur */
let T=null,AC=null;
const tmV=()=>{if(!T)return'';const r=Math.max(0,Math.ceil((T.end-Date.now())/1000)),a=T.q[0],f=1-(T.end-Date.now())/(a[0]*1000);return`<div class="tm ${a[2]||''}"><svg viewBox="0 0 80 80"><circle cx="40" cy="40" r="35" fill="none" stroke="var(--line)" stroke-width="5"/><circle cx="40" cy="40" r="35" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round" stroke-dasharray="220" stroke-dashoffset="${(220*Math.max(0,Math.min(1,f))).toFixed(1)}" transform="rotate(-90 40 40)"/><text x="40" y="48" text-anchor="middle" font-size="24" font-weight="700" fill="var(--ink)">${r>99?Math.floor(r/60)+':'+('0'+r%60).slice(-2):r}</text></svg><div><b>${a[1]}</b><br><button class="lnk" data-tm="skip">Passer</button></div></div>`};
const beep=(f,d)=>{try{if(!AC)return;const o=AC.createOscillator(),g=AC.createGain();o.frequency.value=f;g.gain.value=.15;o.connect(g);g.connect(AC.destination);o.start();o.stop(AC.currentTime+d)}catch(e){}};
const wake=()=>{try{AC=AC||new(window.AudioContext||window.webkitAudioContext)();AC.resume&&AC.resume()}catch(e){}};
const tmE=()=>T&&$('tm-'+T.sk+'-'+T.x);
const startT=(q,x,sk)=>{const o=tmE();if(o)o.innerHTML='';T=q.length?{q,end:Date.now()+q[0][0]*1000,x,sk}:null;const e=tmE();if(e)e.innerHTML=tmV()};
const nextT=()=>{const a=T.q[0],b=T.q.slice(1);beep(b.length?660:990,.25);if(a[3])markSet(T.x,T.sk);startT(b,T.x,T.sk)};
setInterval(()=>{if(!T)return;if(Date.now()>=T.end)nextT();else{const e=tmE();if(e){const r=T.end-Date.now();if(r<3300&&r%1000>740)beep(440,.08);e.innerHTML=tmV()}}},250);
const setD=(x,sk,d)=>{const s=P[today].s.filter(z=>z.k===sk)[0],n=setsOf(s);DN[today+'.'+sk+'.'+x]=Math.max(0,Math.min(n,d));keep();const e=document.querySelector('.sets[data-x="'+sk+'-'+x+'"]');if(e)e.outerHTML=dots(n,DN[today+'.'+sk+'.'+x],x,sk)};
const markSet=(x,sk)=>setD(x,sk,(DN[today+'.'+sk+'.'+x]||0)+1);
"""+p[j:]
p=re.sub(r"const expl=k=>\{.*\n","",p,count=1) if p.count("const expl=k=>")>1 else p
# vue du jour
i=p.index("jour(){"); j=p.index("seance:sesV,")
p=p[:i]+r"""jour(){const p=P[cur],d=day(cur),r=rel(cur),x=dayV(cur);
 const row=s=>{const l=lo(cur,s.k);return`<button class="se" data-j="b-${s.k}">${ico(s.c)}<span><b>${s.b}</b><span class="m">${l?`Fait en ${hm(l.d)}, effort ${l.e||'?'}`:SETS[s.k]?SETS[s.k].length+' exercices':s.c==='run'&&s.m?{'Côtes':'Souffle court en côte','Allure soutenue':'Effort 6 à 7 sur 10'}[s.b]||'Facile, tu peux parler':s.k==='tests'?'Cinq mesures à noter':s.c==='bloc'?'Avec un point technique':'Consignes plus bas'}</span></span><strong>${l||kOf(cur)==='y'&&s.m?'✓':s.m?hm(s.m):''}</strong></button>`};
 const sec=s=>{const l=lo(cur,s.k),L=SETS[s.k]||[],o=/tir|abB|jamB|abA|jambes/.test(s.k);return`<section class="blk" id="s-b-${s.k}"><div class="sth">${ico(s.c)}<h2>${s.t}</h2></div>`+(s.c==='run'&&s.m?prof(s,p.w)+(s.m>=110?fuel(s.m):''):s.c==='bloc'?blocV(s,p.w):'')+(o?cyc(p.w):'')+`<ul class="li">${s.li.map(q=>`<li>${q}</li>`).join('')}</ul>`+(s.k==='tests'?tests():'')+L.map((k,q)=>exB(k,s,q,cur)).join('')+(s.m&&cur<=today?`<div class="nt">${l?`<p>Noté : ${hm(l.d)}, effort ${l.e||'?'} sur 10${l.p?', douleur '+PN[l.p].toLowerCase():''}.</p>`:''}<button class="cta" data-open="${s.k}">${l?'Modifier la note':'Séance finie : noter'}</button></div>`:'')+`</section>`};
 return go(cap(J[d.getDay()])+' '+d.getDate()+' '+M[d.getMonth()].replace('décembre','déc.').replace('janvier','janv.').replace('février','févr.'),(r?r+', ':'')+'semaine '+p.w+', '+phase(p.w))+`<div class="day">${p.s.map(row).join('')}${x.tot?`<p class="m">${hm(x.tot)} au total. Fais défiler : tout est en dessous.</p>`:''}</div>`+(p.note?`<p class="no">${p.note}</p>`:'')+pilot(cur)+p.s.map(sec).join('')+meal(cur)+zz(cur)},
"""+p[j:]
i=p.index("exos(){"); j=p.index("const PV=")
p=p[:i]+r"""exos(){const g=GR.filter(x=>x[0]===grp)[0],e=/etir/.test(grp),s={k:grp,b:g[1],n:e?1:3};return`<h2>Exercices</h2>${play?'':'<button class="lnk" data-play="1">Animer les planches</button>'}<div class="jump">${GR.map(x=>`<button data-grp="${x[0]}" aria-pressed="${x[0]===grp}">${x[1]}</button>`).join('')}</div><p class="m">${g[2]}</p>${e?'':cyc(P[clamp(today)].w)}${SETS[grp].map((k,q)=>exB(k,s,q,-1)).join('')}`}};
"""+p[j:]
p=R(p,[("const setsOf=s=>/etir/.test(s.k)?1:s.n||2;","const setsOf=s=>/etir|tests/.test(s.k)?1:s.n||2;"),
("$('anim').textContent=play?'Arrêter les animations':'Animer les exercices';","$('anim').textContent=play?'Arrêter les animations':'Animer les planches';")])
open('plan9.js','w').write(p)

h=open('shell7.html').read()
h=re.sub(r"@media\(prefers-color-scheme:dark\)\{:root:not.*\n","",h); h=re.sub(r":root\[data-theme=dark\]\{.*\n","",h)
h=re.sub(r":root\{color-scheme:light;[^\n]*\n",":root{color-scheme:light;--bg:#f4f0e6;--ink:#2b2a26;--mut:#5c5a52;--line:#cfc7b4;--soft:#ebe5d5;--run:#3f6470;--bloc:#b23a22;--renfo:#d9a441;--calm:#d3dbd0;--hot:#b23a22;--veg:#5d7f55;--rock:#a9a18e;--sh:#2b2a26}\n",h,count=1)
h=R(h,[("family=Manrope:wght@400;600;800","family=EB+Garamond:ital,wght@0,400;0,700;1,400"),
("font:16px/1.5 Manrope,-apple-system,system-ui,sans-serif","font:18px/1.45 'EB Garamond',Georgia,serif"),
("</style></head><body>","""h1{font-weight:400}h2,h3,b,strong{font-weight:700}</style></head><body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<filter id="wc" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".11" numOctaves="3" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="1" result="d"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1.5 .22" result="a"/><feComposite in="d" in2="a" operator="in"/></filter>
<filter id="ws" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="4" seed="11" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="14" result="d"/><feGaussianBlur in="d" stdDeviation=".5" result="b"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1.6 .1" result="a"/><feComposite in="b" in2="a" operator="in"/></filter>
<filter id="lw" x="-10%" y="-40%" width="120%" height="180%"><feTurbulence type="fractalNoise" baseFrequency=".02" numOctaves="4" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="22" result="d"/><feGaussianBlur in="d" stdDeviation="1.2" result="b"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1.7 .05" result="a"/><feComposite in="b" in2="a" operator="in"/></filter></defs></svg>"""),
("header{position:relative;background:var(--sky)}","header{position:relative}"),
(".leg{margin-top:16px","""/* carnet : papier, encre, lavis */
.m,.se .m,.ro .m,.pil .m,.ts .m,.leg,.two ul,.eq li,.va span,.vol button,.lo div,.zo b,.zo span,.wk .d,.wk .r,.wk .s,.sub button,.tag,.pp figure,.pn,.hint,.fu .ln span,.cy span,.sp span,.pf i,.eb>*{font-size:16px}.cal i,.cal button b,.cal>span{font-size:15px}
nav button,.sub button{font-size:17px}nav [aria-current]{box-shadow:none;text-decoration:underline;text-underline-offset:5px}nav{border-top:1px solid var(--ink);border-bottom:1px solid var(--ink);max-width:980px;margin:0 16px}.sub [aria-current]{box-shadow:none;text-decoration:underline;text-underline-offset:5px}
.top h1{font-size:29px}.top p{font-style:italic;font-weight:400!important}
.cta{background:var(--ink);color:var(--bg);border-radius:4px;font-size:19px}.cta.alt{border-width:1px}.seg,.pil,.tot,.tm,.th,.bg,.pf,.ic,.zo div,.va button,.stp button,.te svg,.cy span:first-child,.cy span:last-child,.eb>*,.jump button,.go>button,.sh button,footer button,.tag,.cal i{border-radius:3px}.go>button,.sh button{border-color:var(--ink)}
.bg{background:none;margin:6px -16px 0}.bg svg{max-height:none}.te svg{background:none;border:1px solid var(--line)}
.pil,.tot{background:var(--soft)}.seg{border-color:var(--ink)}.seg button+button{border-color:var(--ink)}.seg [aria-pressed=true]{background:var(--ink);color:var(--bg)}.seg.vs{margin-top:12px}
.sth{display:flex;align-items:center}.sth .ic{margin-right:12px}.blk{border-top:1px solid var(--ink)}
.xb{margin-top:34px;padding-top:6px;border-top:1px solid var(--line)}.st{font-style:italic;color:var(--mut);margin-top:10px}.xb h3{font-size:26px;margin:0 10px 0 0}.hx strong{font-style:italic;font-weight:400;font-size:21px}.cap{font-style:italic;color:var(--mut);text-align:center;font-size:16px}
.xp{display:grid;grid-template-columns:92px minmax(0,1fr);grid-gap:4px 10px;gap:4px 10px;margin-top:12px}.xp dt{font-weight:400;font-style:italic;color:var(--mut);margin:0}.why dt{font-weight:700}
.nt{margin-top:26px}.day .m{margin-top:10px}.sets button{border-width:1px;border-color:var(--ink)}.sets [aria-pressed=true]{background:var(--ink);border-color:var(--ink)}.tm{color:var(--bloc)}.tm.hold{color:var(--run)}
.z1{background:var(--run)}.pb .c{background:var(--bloc)}.cy .on{background:var(--renfo)}
.leg{margin-top:16px"""),
("Version du 22 décembre, 16 h 50","Version du 22 décembre, 17 h 45"),
("header svg{display:block;width:100%;height:158px}","header svg{display:block;width:100%;height:124px}"),
(".top{position:absolute;left:0;right:0;top:0;padding:14px 16px;",".top{position:static;padding:14px 16px 0;"),
('<header><svg id="ridge" aria-hidden="true"></svg><div class="top"><h1>Cap sur Oléron</h1><p id="left"></p></div></header>','<header><div class="top"><h1>Cap sur Oléron</h1><p id="left"></p></div><svg id="ridge" aria-hidden="true"></svg></header>'),
("chaque exercice est dessiné et animé.","chaque exercice a sa planche d'anatomie animée, à l'encre et à l'aquarelle, avec les muscles qui travaillent en rouge."),
("En-tête illustré de montagnes, mer et phare.","Aspect carnet de croquis : papier, encre, lavis de mer et de sable, phare."),
])
# en-tête : dunes = volume de chaque semaine, à la plume et au lavis
i=h.index("/* paysage :"); j=h.index("/* animation :")
h=h[:i]+r"""/* paysage : la ligne de dunes suit ton volume hebdomadaire, le phare est la course */
const ridge=()=>{const s=$('ridge'),w=s.clientWidth||375,x0=-6,x1=w-Math.min(96,w*.24),px=k=>x0+(x1-x0)*k/13,top=k=>86-W[k].tot/MX*54,I='#2b2a26';
 const pts=W.slice(0,14).map((q,k)=>[px(k),top(k)]).concat([[x1+30,80],[w+10,76]]),f=cr(pts,1),c=Math.min(13,P[clamp(today)].w-1),L=w-40,fx=Math.max(10,px(c)),fy=top(c);
 s.setAttribute('viewBox',`0 0 ${w} 124`);
 s.innerHTML=`<g filter="url(#lw)"><rect x="${w*.06}" y="8" width="${w*.8}" height="40" fill="#b7d6da" opacity=".7"/><circle cx="${w*.5}" cy="46" r="15" fill="#efc98a"/><path d="${f}V104H-10Z" fill="#e2c489" opacity=".9"/><rect x="-10" y="94" width="${w+20}" height="34" fill="#6fa3ab" opacity=".85"/></g>
 <path d="${f}" fill="none" stroke="${I}" stroke-width=".9"/><g fill="none" stroke="${I}" stroke-width=".7">${[0,1,2,3,4,5].filter(i=>i*76<w).map(i=>`<path d="M${14+i*76} ${102+(i%2)*8}q12 -4 24 0t24 0"/>`).join('')}<path d="M${w*.6} 30q4 -4 8 0q4 -4 8 0M${w*.6+26} 22q3 -3 6 0q3 -3 6 0"/></g>
 <path d="M${L-6} 80L${L-3.4} 42H${L+3.4}L${L+6} 80Z" fill="#f4f0e6" stroke="${I}" stroke-width=".9"/><path d="M${L-4.8} 65h9.6l-.7-9h-8.2Z" fill="${I}"/><path d="M${L-4.4} 42h8.8v-2.4h-8.8ZM${L-2.6} 39.6v-6h5.2v6Z" fill="#f4f0e6" stroke="${I}" stroke-width=".8"/><path d="M${L-3.6} 33.6l3.6-5l3.6 5Z" fill="#b23a22"/>
 <path d="M${fx} ${fy}v-17" stroke="${I}" stroke-width="1"/><path d="M${fx} ${fy-17}l10 3.5l-10 3.5Z" fill="#b23a22"/>`};
"""+h[j:]
# événements
i=h.index(" if(t.tick!==undefined)"); j=h.index(" if(t.nv)")
h=h[:i]+r""" if(t.tick!==undefined){wake();const s=P[today].s.filter(z=>z.k===t.sk)[0],n=setsOf(s),q=+t.tick,d=DN[today+'.'+t.sk+'.'+t.x]||0;setD(t.x,t.sk,q<d?q:q+1);const r=rest(t.sk);startT(q>=d&&q+1<n&&r?[[r,'Repos']]:[],t.x,t.sk);return}
 if(t.hold){wake();const hd=+t.hold,s=P[today].s.filter(z=>z.k===t.sk)[0],n=setsOf(s),d=DN[today+'.'+t.sk+'.'+t.x]||0,r=rest(t.sk);if(d>=n)setD(t.x,t.sk,0);const q=[[4,'Prépare-toi','pre']];if(t.two)q.push([hd,'Premier côté','hold'],[5,'Change de côté','pre'],[hd,'Deuxième côté','hold',1]);else q.push([hd,'Tiens, respire','hold',1]);if(n>1&&d%n+1<n&&r)q.push([r,'Repos']);startT(q,t.x,t.sk);return}
"""+h[j:]
h=R(h,[("const keep=()=>{try{ses?localStorage.setItem(LSS,JSON.stringify(ses)):localStorage.removeItem(LSS)}catch(e){}};","const keep=()=>{try{localStorage.setItem(LSS,JSON.stringify({i:today,dn:DN}))}catch(e){}};"),
("if(!(ses&&ses.i===cur&&ses.k===k))ses={i:cur,k,st:-1,dn:{},f:o?Object.assign({},o):{d:s.m||0,e:0,p:''}};T=null;if(k==='tests')tw=Math.max(0,TW.indexOf(P[cur].w));v='seance';keep()","ses={i:cur,k,st:'fin',f:o?Object.assign({},o):{d:s.m||0,e:0,p:''}};v='seance'"),
("if(t.fd)f.d=","if(t.fd)f.d="),
("if(t.ses==='quit'){T=null;v=back;if(back==='jour')cur=ses?ses.i:cur;draw();return}","if(t.ses==='quit'){v='jour';if(ses)cur=ses.i;ses=null;draw();return}"),
("ses=null;T=null;keep();v='jour';cur=i;done();top(1);return}","ses=null;v='jour';cur=i;done();top(1);return}"),
("try{const s=JSON.parse(localStorage.getItem(LSS)||'null');if(s&&s.i===today&&P[s.i]&&P[s.i].s.some(z=>z.k===s.k)&&s.dn&&s.f)ses=s}catch(e){}","try{const s=JSON.parse(localStorage.getItem(LSS)||'null');if(s&&s.i===today&&s.dn&&typeof s.dn==='object')Object.keys(s.dn).forEach(q=>{if(+s.dn[q]>=0&&+s.dn[q]<9)DN[q]=+s.dn[q]})}catch(e){}"),
("t-last>45&&","t-last>80&&"),
("const tick=t=>{if(","const tick=t=>{try{tk(t)}catch(e){}requestAnimationFrame(tick)};\nconst tk=t=>{if("),
("if(n.textContent!==q)n.textContent=q}})}requestAnimationFrame(tick)};","if(n.textContent!==q)n.textContent=q}})}};"),
("const x=gx(g.dataset.k,g.dataset.l),","const x=gx(g.dataset.k,g.dataset.l);if(!x||!x.p[1])return;const "),
("g.innerHTML=man(mix(x.p[0][1],x.p[1][1],k),x.m);","g.innerHTML=man(mix(x.p[0][1],x.p[1][1],k),x.m,k)+lead(g.dataset.k+'|'+g.dataset.l);"),
("if(t.fd||t.fe||t.fp!==undefined){const f=ses.f;","if(t.fd||t.fe||t.fp!==undefined){const f=ses.f;"),
("keep();draw();return}\n if(t.ses)","draw();return}\n if(t.ses)"),
])
h=h.replace("if(t.tw){tw=+t.tw;","if(t.tw!==undefined&&t.tw!==''){tw=+t.tw;") if "if(t.tw){" in h else h
h=h.replace("T=null;keep();draw();top(1);return}\n if(t.st!==undefined","draw();top(1);return}\n if(t.st!==undefined")
open('shell9.html','w').write(h)
exec(open('p10.py').read())
exec(open('p11.py').read())
exec(open('p12.py').read())
exec(open('p13.py').read())
exec(open('p14.py').read())
exec(open('p15.py').read())
exec(open('p16.py').read())
n_=datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=1);VER17='Version du %d %s, %d h %02d'%(n_.day,['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'][n_.month-1],n_.hour,n_.minute)
exec(open('p17.py').read())
exec(open('p18.py').read())
exec(open('p19.py').read())
exec(open('p20.py').read())
exec(open('p21.py').read())
exec(open('p23.py').read())
exec(open('p24.py').read())
exec(open('p25.py').read())
exec(open('p26.py').read())
exec(open('p27.py').read())
exec(open('p28.py').read())
exec(open('p29.py').read())
exec(open('p30.py').read())
exec(open('p31.py').read())
exec(open('p32.py').read())
exec(open('p33.py').read())
exec(open('p34.py').read())
exec(open('p35.py').read())
exec(open('p36.py').read())
exec(open('p37.py').read())
exec(open('p38.py').read())
exec(open('p39.py').read())
exec(open('p40.py').read())
exec(open('p41.py').read())
exec(open('p42.py').read())
exec(open('p43.py').read())
exec(open('p44.py').read())
exec(open('p45.py').read())
exec(open('p46.py').read())
exec(open('p47.py').read())
exec(open('p48.py').read())
exec(open('p49.py').read())
exec(open('p22.py').read())
s=h.replace('@@',open('draw9.js').read()+open('plan9.js').read())
i=s.rindex('<script>')+8;j=s.rindex('</script>')
open('a.js','w').write(s[i:j])
r=subprocess.run('npx esbuild a.js --target=safari11 --charset=utf8 --outfile=o.js',shell=True,capture_output=True,text=True)
if r.returncode: print(r.stderr[:3000]); raise SystemExit(1)
open('../cap/index.html','w').write(s[:i]+'\n'+open('o.js').read()+s[j:])
print('ok',len(s))
