# --- lecteur plein écran, sons, catalogue d'enchaînements, habillage ---
import base64
NSM='data:video/mp4;base64,'+base64.b64encode(open('/tmp/ns.mp4','rb').read()).decode()
a=p.index("/* lecteur de séance */");b=p.index("/* ---- conseils du jour ---- */")
p=p[:a]+"const NSM='"+NSM+"';\n"+open('player23.js').read()+p[b:]
p=R(p,[
("const beep=(f,d)=>{try{if(!AC)return;const o=AC.createOscillator(),g=AC.createGain();o.frequency.value=f;g.gain.value=.15;o.connect(g);g.connect(AC.destination);o.start();o.stop(AC.currentTime+d)}catch(e){}};",
 "let ACo=null;const tone=(f,at,d,vol,ty)=>{try{if(!AC)return;const t=AC.currentTime+(at||0),o=AC.createOscillator(),g=AC.createGain();o.type=ty||'triangle';o.frequency.value=f;g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(vol||.5,t+.012);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(g);g.connect(ACo||AC.destination);o.start(t);o.stop(t+d+.03)}catch(e){}};\nconst beep=(f,d)=>tone(f,0,Math.max(.14,d),.5);"),
("const wake=()=>{try{AC=AC||new(window.AudioContext||window.webkitAudioContext)();AC.resume&&AC.resume()}catch(e){}};",
 "const wake=()=>{try{if(!AC){AC=new(window.AudioContext||window.webkitAudioContext)();try{const s=AC.createBufferSource();s.buffer=AC.createBuffer(1,1,22050);s.connect(AC.destination);s.start(0)}catch(e){}}AC.resume&&AC.resume()}catch(e){}};"),
("/^jam|^pou/.test(k)?45","/^jam|^pou|^mx|^fav/.test(k)?45"),
("<p class=\"m pli\">Tout s’enchaîne avec des bips. Monte le son et garde l’écran allumé.</p>","<p class=\"m pli\">En plein écran : décompte, bips, voix et aperçu de l’exercice suivant.</p>"),
("exos(){const g=GR.filter(x=>x[0]===grp)[0]","exos(){favSeq();if(!SETS[grp])grp='jambes';const g=GR.filter(x=>x[0]===grp)[0]"),
("${FAMS.map(f=>`<p class=\"fam\">${f[0]}</p><div class=\"jump\">${f[1].map(k=>GR.filter(x=>x[0]===k)[0]).map(x=>`<button data-grp=\"${x[0]}\" aria-pressed=\"${x[0]===grp}\">${x[1]}</button>`).join('')}</div>`).join('')}<p class=\"m\">${g[2]}</p>",
 "<h3 class=\"dh\">Enchaînements prêts à lancer</h3>${seqRows()}<div id=\"sql\"></div><h3 class=\"sqh\">${plN(grp)}</h3><p class=\"m\">${g[2]}</p><button class=\"cta\" data-pl=\"${grp}\" data-plf=\"1\">Lancer cet enchaînement</button>"),
])
i=p.index("const rest=k=>")
p=p[:i]+r"""Object.assign(SETS,{mxA:['esqu','pomp','rowa','ours'],mxB:['erdl','pike','ebrt','late2'],mxE:['emon','ebrt','epre','pall'],mxS:['bird','pomp','flut','cope'],mxG:['step','emon','abdu','moll']});
GR.push(['fav','Mes préférés','Tes exercices marqués d’un cœur, enchaînés. Ajoute ou retire un cœur pour changer la liste.'],['mxA','Tout le corps A','Jambes, poussée, tirage, gainage : un tour complet quand tu n’as qu’un quart d’heure.'],['mxB','Tout le corps B','La même idée avec d’autres gestes : chaîne arrière, épaules, dos, gainage de côté.'],['mxE','Tout à l’élastique','Un élastique et un poteau suffisent : hanches, dos, épaules, anti-rotation.'],['mxS','Sol seul','Sans aucun matériel, où que tu sois.'],['mxG','Spécial genoux','Ce qui tient le genou à la course : descente contrôlée, hanches, mollets.']);
FAMS.splice(0,FAMS.length,['À la carte',['fav','mxA','mxB','mxE','mxS','mxG']],['Gainage',['abA','abB','abC','abD']],['Jambes',['jambes','jamB','jamD']],['Dévers et tirage',['tirA','tirB','tirC']],['Poussée',['pouA','pouB']],['Étirements et rouleau',['etirR','etirG','etirB','etirO','etirS']]);
const favSeq=()=>{const F=Object.keys(ST.fv).filter(k=>X[k]&&!STR[k]).slice(0,6);if(F.length>=3)SETS.fav=F;else delete SETS.fav};
const seqEst=k=>Math.max(1,Math.round(plSteps(k,clamp(today),/^etir/.test(k)?1:2).reduce((s,b)=>s+(b.d||45),0)/60));
const seqMat=k=>{const m=[];SETS[k].forEach(x=>((TG[x]||{}).m||[]).forEach(z=>{if(z!=='sol'&&m.indexOf(z)<0)m.push(z)}));const N={ela:'élastique',pot:'poteau',cha:'chaise ou marche',rou:'rouleau',sal:'barre'};return m.length?m.map(z=>N[z]||z).join(', '):'sol seul'};
const seqRows=()=>FAMS.map((f,fi)=>{const K=f[1].filter(k=>SETS[k]);return K.length?`<p class="fam">${f[0]}</p><div class="sqr">${K.map(k=>`<div class="sqc f${fi}${k===grp?' on':''}"><button class="sqt" data-grp="${k}"><i class="sqi">${thumb(SETS[k][0],lv(SETS[k][0]))}</i><b>${plN(k)}</b><span>${seqEst(k)} min · ${seqMat(k)}</span><span class="sqe">${SETS[k].map(x=>X[x].n).join(' · ')}</span></button><button class="sqg" data-pl="${k}" data-plf="1">Lancer</button></div>`).join('')}</div>`:''}).join('');
"""+p[i:]
open('plan9.js','w').write(p)
NAV={'jour':'<circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6L7 7M17 17l1.4 1.4M5.6 18.4L7 17M17 7l1.4-1.4"/>','sem':'<rect x="4" y="5" width="16" height="15" rx="3"/><path d="M4 10h16M9 3v4M15 3v4"/>','exos':'<path d="M7 8v8M4 10v4M17 8v8M20 10v4M7 12h10"/>','veille':'<path d="M12 7c-2-1.5-4.5-2-8-2v13c3.5 0 6 .5 8 2 2-1.5 4.5-2 8-2V5c-3.5 0-6 .5-8 2zM12 7v13"/>','guide':'<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>'}
for k,t in [('jour','Aujourd’hui'),('sem','Plan'),('exos','Exos'),('veille','Veille'),('guide','Guide')]:
    o='<button data-v="%s">%s</button>'%(k,t);assert h.count(o)==1,k
    h=h.replace(o,'<button data-v="%s"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg><span>%s</span></button>'%(k,NAV[k],t))
h=R(h,[
('<meta name="viewport" content="width=device-width,initial-scale=1">','<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="theme-color" content="#f4f1ea"><meta name="apple-mobile-web-app-status-bar-style" content="default">'),
(" if(t.pl){plClick(t.pl);"," if(t.pl){plClick(t.pl,t.plf);"),
(" if(t.plx){cur=today;plClose()}"," if(t.plx){if(PY&&PY.d>=0)cur=PY.d;plClose()}"),
("const tk=t=>{if(play&&t-last>80&&!document.hidden){last=t;document.querySelectorAll('g[data-k]').forEach(g=>{","const tk=t=>{if((play||PY&&PY.ph==='run')&&t-last>80&&!document.hidden){last=t;document.querySelectorAll('g[data-k]').forEach(g=>{if((PY||!play)&&!g.closest('#pl'))return;"),
(" if(t.grp){grp=t.grp;FQ='';FW='';draw();return}"," if(t.grp){const SL=[].map.call(document.querySelectorAll('.sqr'),e=>e.scrollLeft),y=scrollY;grp=t.grp;FQ='';FW='';draw();[].forEach.call(document.querySelectorAll('.sqr'),(e,i)=>{e.scrollLeft=SL[i]||0});const q=$('sql');if(q&&b.classList&&b.classList.contains('sqt'))scrollTo(0,q.getBoundingClientRect().top+scrollY-10);else scrollTo(0,y);return}"),
])
i=h.rindex('</style>')
h=h[:i]+open('theme23.css').read()+h[i:]
h=_re.sub(r"Version du \d+ [a-zéû]+, \d+ h \d+",VER17,h)
open('shell9.html','w').write(h)
