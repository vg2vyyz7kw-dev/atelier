/* rôle de chaque muscle par exercice : [moteurs, aident, stabilisent] */
const RO={pogo:[['cA','cB'],['qA'],['ab']],bulg:[['qA','gA'],['hA','cA'],['ab','er']],moll:[['cA'],[],['ab']],step:[['qA','gA'],['hA'],['ab','cA']],pont:[['gA','hA'],['er'],['ab']],glis:[['hA','hB'],['gA','cA'],['ab']],abdu:[['gA'],[],['ab']],
mpied:[['ab'],['qA'],['la','fa']],mlock:[['la','bi'],['fa','de'],['ab']],susp:[['tz','la'],['fa'],[]],assi:[['la','bi'],['fa','tz'],[]],tuck:[['la','ab'],['fa'],['de']],rowa:[['la','tz'],['bi','de'],['er','ab']],pull:[['la'],['tr','pe'],['ab']],
plan:[['ab'],[],['de','qA','gA']],late2:[['ab'],['gA'],['de']],creu:[['ab'],['qA'],[]],dead:[['ab'],['qA'],[]],gcou:[['ab'],['qA'],['de','tr']],rele:[['ab'],['qA'],[]],supe:[['er','gA'],['hA','de'],['tz']],
chien:[['cA','hA'],[],[]],ehan:[['qB'],[],[]],leza:[['gA','qB'],[],[]],pinc:[['hA'],[],[]],pige:[['gA'],[],[]],chaa:[['er'],[],[]],fili:[['tz','de'],[],[]],chio:[['la','de'],[],[]],sphi:[['ab'],[],[]],yogi:[['gA'],[],[]],eava:[['fa'],[],[]],papi:[['ad'],[],[]],tors:[['ab'],[],[]],bebe:[['gA'],[],[]],jamu:[[],[],[]]};
Object.keys(RO).forEach(k=>X[k].m={P:RO[k][0],S:RO[k][1],T:RO[k][2]});
X.moll.bg=G+MUR+box(49,87.6,20);
const STR={};['chien','ehan','leza','pinc','pige','chaa','fili','chio','sphi','yogi','eava','papi','tors','bebe','jamu'].forEach(k=>STR[k]=1);
/* nom court sur la planche, nom anatomique dans la fiche */
const MN={qA:'quadriceps',qB:'quadriceps',hA:'ischio-jambiers',hB:'ischio-jambiers',gA:'grand fessier',cA:'mollet',cB:'mollet',tA:'tibial antérieur',ab:'abdominaux',er:'érecteurs',la:'grand dorsal',tz:'trapèze',pe:'pectoraux',de:'deltoïde',bi:'biceps',tr:'triceps',fa:'avant-bras',ad:'adducteurs'};
const EXA={qA:'quadriceps fémoral (droit fémoral et vastes)',hA:'ischio-jambiers (biceps fémoral, semi-tendineux, semi-membraneux)',gA:'grand glutéal',cA:'triceps sural (gastrocnémiens et soléaire)',tA:'tibial antérieur',ab:'droit de l’abdomen, obliques, transverse',er:'érecteurs du rachis',la:'grand dorsal, grand rond',tz:'trapèze moyen et inférieur, rhomboïdes',pe:'grand pectoral',de:'deltoïde',bi:'biceps brachial, brachial',tr:'triceps brachial',fa:'fléchisseurs des doigts et du poignet',ad:'adducteurs (long et grand), gracile'};
EXA.qB=EXA.qA;EXA.hB=EXA.hA;EXA.cB=EXA.cA;
const PSO='ilio-psoas, droit fémoral';
const LN={abdu:{gA:['moyen fessier','moyen et petit glutéal']},late2:{ab:['obliques','obliques interne et externe, carré des lombes'],gA:['moyen fessier','moyen glutéal']},ehan:{qB:['psoas',PSO]},leza:{qB:['psoas','ilio-psoas']},tors:{ab:['obliques','obliques, érecteurs du rachis']},mpied:{qA:['psoas',PSO]},creu:{qA:['psoas',PSO]},dead:{qA:['psoas',PSO]},gcou:{qA:['psoas',PSO]},rele:{qA:['psoas',PSO]},susp:{tz:['trapèze','trapèze inférieur']},chio:{de:['épaules','deltoïde, grand pectoral']},sphi:{ab:['abdominaux','droit de l’abdomen, ilio-psoas']},yogi:{gA:['fessiers','grand glutéal, adducteurs']},eava:{fa:['avant-bras','fléchisseurs du poignet et des doigts']}};
const nm=(k,c,x)=>((LN[k]||{})[c]||[MN[c],EXA[c]])[x];
const RC={P:'#b23a22',S:'#a85e0a',T:'#2f6585'},RF={P:'#c23a1f',S:'#e8901f',T:'#4f8fb5'};
const roles=(k,x)=>['P','S','T'].map(r=>{const s={};return{r,l:(X[k].m[r]||[]).map(c=>({c,r,t:nm(k,c,x)})).filter(o=>!s[o.t]&&(s[o.t]=1))}});
const labs=k=>{const R=roles(k,0),s={};return R[0].l.concat(R[1].l.slice(0,2),R[2].l.slice(0,2)).filter(o=>!s[o.t]&&(s[o.t]=1)).slice(0,5)};
const RN=k=>({P:STR[k]?'étiré':'moteur',S:'aide',T:'stabilise'});
const legend=k=>{const R=roles(k,0).filter(o=>o.l.length);return R.length?`<p class="lgd">${R.map(o=>`<span><i style="background:${RF[o.r]}"></i>${RN(k)[o.r]} : ${o.l.map(q=>q.t).join(', ')}</span>`).join('')}</p>`:''};
const mark=(x,y,ok)=>`<g transform="translate(${x},${y})"><circle r="6" fill="${ok?'#3f6470':'#b23a22'}"/><path d="${ok?'M-2.6 0l1.8 2.3l3.5-4.4':'M-2.3-2.3l4.6 4.6M2.3-2.3l-4.6 4.6'}" fill="none" stroke="#fff" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></g>`;
const FT='font-family="EB Garamond,Georgia,serif"';
const tx=(x,y,s,o)=>`<text x="${x}" y="${y}" font-size="6.4" ${FT} font-style="italic" text-anchor="middle" fill="${INK}" ${o||''}>${s}</text>`;
@@ARROW@@
const LAY={};
const lead=key=>(LAY[key]||[]).map(o=>{const p=LT[o.c];return p?`<path d="M${p[0].toFixed(1)} ${p[1].toFixed(1)}L${o.lx} ${o.ly}" stroke="${INK}" stroke-width=".25" fill="none"/><circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r=".8" fill="${RF[o.r]}" stroke="#fff" stroke-width=".3"/>`:''}).join('');
const wash=(bb)=>{const cx=(bb[0]+bb[2])/2,cy=(bb[1]+bb[3])/2;return`<g filter="url(#ws)"><ellipse cx="${cx}" cy="${cy}" rx="${(bb[2]-bb[0])/2+6}" ry="${Math.max(16,(bb[3]-bb[1])/2+2)}" fill="#9fc6cc" opacity=".5"/><ellipse cx="${cx}" cy="93.5" rx="${(bb[2]-bb[0])/2+14}" ry="4.6" fill="#e2c489" opacity=".8"/></g>`};
/* grande planche : lavis, position de départ en filigrane, corps animé, annotations */
const big=(k,l)=>{const x=gx(k,l),a=x.p[0],b=x.p[1],key=k+'|'+(l||'');
 if(x.ref&&b){man(a[1],[]);const y0=Math.max(0,Math.min(LT.bb[1],(man(b[1],[]),LT.bb[1]))-12);return`<svg viewBox="0 ${y0} 200 ${116-y0}" role="img" aria-label="Schéma : ${x.n}">${[a,b].map((z,i)=>`<g transform="translate(${i*100},6)">${x.bg}${man(z[1],x.m)}${tx(50,104,z[0])}${mark(10,y0+2,x.inv?!i:!!i)}</g>`).join('')}</svg>`}
 man((b||a)[1],x.m);const T=LT;let bb=T.bb.slice();if(b){man(a[1],[]);const q=LT.bb;bb=[Math.min(bb[0],q[0]),Math.min(bb[1],q[1]),Math.max(bb[2],q[2]),Math.max(bb[3],q[3])]}
 const L=labs(k).filter(o=>T[o.c]),tall=bb[3]-bb[1]>56&&(bb[2]-bb[0])/2+5+Math.max(0,...labs(k).map(o=>o.t.length))*2.35<69,cx=(bb[0]+bb[2])/2;let vb;
 if(tall){[0,1].forEach(s=>{let y=0;L.filter(o=>(T[o.c][0]>=cx)==!!s).sort((p,q)=>T[p.c][1]-T[q.c][1]).forEach(o=>{y=Math.max(T[o.c][1]-4,y+8,14);o.ly=y;o.lx=s?bb[2]+3:bb[0]-3;o.an=s?'start':'end'})});const y0=Math.max(-4,bb[1]-10);vb=[cx-69,y0,138,108-y0]}
 else{const two=L.length>3,px=[-99,-99];L.sort((p,q)=>T[p.c][0]-T[q.c][0]).forEach((o,i)=>{const r=two?i%2:0;px[r]=Math.max(T[o.c][0],px[r]+38,14);o.lx=px[r];o.row=r;o.an='middle'});[0,1].forEach(r=>{const ov=px[r]-86;if(ov>0)L.forEach(o=>{if(o.row===r)o.lx-=ov})});const y=Math.max(two?18:10,bb[1]-9);L.forEach(o=>o.ly=y-o.row*7.5);const y0=y-(two?18:10);vb=[-9,y0,118,108-y0]}
 LAY[key]=L;const cap=b?(play?'1. '+a[0]:a[0]+', puis '+b[0].toLowerCase().replace(/^puis /,'')):a[0];
 return`<svg viewBox="${vb.join(' ')}" role="img" aria-label="Planche : ${x.n}${l?', '+x.t:''}">${wash(bb)}${x.bg}${b?`<g opacity=".24">${(LITE=1,man(a[1],[]))}</g>${(LITE=0,arrow(a[1],b[1]))}`:''}<g${b?` data-k="${k}" data-l="${l||''}"`:''}>${man(b&&play?a[1]:(b||a)[1],x.m,b&&play?0:1)}${lead(key)}</g>${L.map(o=>`<text x="${o.lx+(o.an==='start'?1.2:o.an==='end'?-1.2:0)}" y="${o.ly+(o.an==='middle'?-1.2:1.5)}" text-anchor="${o.an}" font-size="5.4" ${FT} fill="${RC[o.r]}">${o.t}</text>`).join('')}<text x="${tall?cx:50}" y="104" font-size="5.6" ${FT} font-style="italic" text-anchor="middle" fill="${INK}" data-lab="1">${cap}</text></svg>`};
const thumb=(k,l)=>{const x=gx(k,l),z=x.ref?(x.inv?x.p[0]:x.p[1]):x.p[1]||x.p[0];LITE=1;const s=`<svg viewBox="-4 -4 110 104" aria-hidden="true">${x.bg}${man(z[1],x.m)}</svg>`;LITE=0;return s};
@@TE@@
const duo=t=>`<svg viewBox="0 0 224 122" role="img" aria-label="${t.no[0]} : à éviter. ${t.ok[0]} : à chercher.">${[t.no,t.ok].map((z,i)=>`<g transform="translate(${i*114},10)"><g clip-path="url(#cw)">${DEV}${man(z[1],['ab'])}</g>${tx(50,107,z[0])}${mark(10,4,!!i)}</g>`).join('')}<defs><clipPath id="cw"><rect x="0" y="-6" width="106" height="100"/></clipPath></defs></svg>`;

/* fiche : [articulation et mouvement, contraction, erreur 1, erreur 2] */
const HOLD='Étirement passif tenu.';
const FI={pogo:['Cheville : flexion plantaire rapide. Genou et hanche presque fixes.','Cycle étirement-raccourcissement : le tendon d’Achille restitue l’énergie.','Plier les genoux pour amortir.','Rester longtemps au sol.'],
bulg:['Hanche et genou de la jambe avant : flexion à la descente, extension à la remontée.','Excentrique en descendant (tu freines), concentrique en remontant.','Genou qui rentre vers l’intérieur.','Pousser avec la jambe arrière.'],
moll:['Cheville : flexion plantaire, puis retour en flexion dorsale sous le niveau de la marche.','Concentrique à la montée, excentrique lent à la descente.','Rebondir en bas.','Amplitude incomplète.'],
step:['Genou et hanche de la jambe d’appui : flexion contrôlée.','Excentrique lent du quadriceps : le travail des descentes.','Bassin qui s’affaisse du côté libre.','Se laisser tomber sur le pied du bas.'],
pont:['Hanche : extension. Genou fixe.','Concentrique à la montée, tenue isométrique 1 s en haut.','Cambrer le bas du dos au lieu de monter le bassin.','Pousser sur la pointe du pied.'],
glis:['Genou : extension freinée, puis flexion. Hanche maintenue en extension.','Excentrique des ischio-jambiers à l’aller.','Laisser tomber le bassin.','Aller trop vite.'],
abdu:['Hanche : abduction.','Concentrique à la montée, excentrique 3 s à la descente.','Bassin qui roule vers l’arrière.','Pointe du pied qui tourne vers le haut.'],
mpied:['Hanche : flexion. Bassin : rétroversion.','Concentrique pour monter le pied, isométrique pour le tenir.','Prendre de l’élan.','Plier les bras.'],
mlock:['Épaule : extension et adduction. Coude : flexion tenue.','Isométrique sur le bras qui bloque, excentrique au retour.','Hanche qui s’éloigne du mur.','Épaule qui remonte vers l’oreille.'],
susp:['Scapula : abaissement, coudes tendus.','Isométrique.','Épaules collées aux oreilles.','Cambrer et se balancer.'],
assi:['Épaule : extension et adduction. Coude : flexion.','Concentrique à la montée, excentrique 4 s à la descente.','Avancer le menton sans monter la poitrine.','Se laisser tomber en bas.'],
tuck:['Épaule : extension, bras tendus. Hanches et genoux fléchis.','Isométrique.','Plier les coudes.','Laisser descendre les hanches.'],
rowa:['Scapula : rétraction. Épaule : extension. Coude : flexion.','Concentrique en tirant, excentrique au retour.','Hausser les épaules.','Se pencher en arrière pour tirer.'],
pull:['Épaule : extension, bras tendus.','Concentrique en tirant, excentrique au retour.','Plier les coudes.','Décoller le bas du dos.'],
plan:['Rachis et bassin : aucun mouvement, tu résistes à l’extension.','Isométrique.','Bassin qui tombe.','Fesses trop hautes.'],
late2:['Rachis : tu résistes à l’inclinaison latérale.','Isométrique.','Bassin qui tombe.','Buste qui tourne vers le sol.'],
creu:['Rachis : légère flexion tenue. Bassin : rétroversion.','Isométrique.','Bas du dos qui se décolle.','Menton collé à la poitrine.'],
dead:['Hanche et épaule opposées : extension. Rachis immobile.','Isométrique du tronc pendant que les membres bougent.','Bas du dos qui se creuse.','Bouger vite.'],
gcou:['Hanche : flexion. Rachis stable.','Isométrique du tronc, concentrique des fléchisseurs de hanche.','Fesses qui montent.','Épaules en arrière des mains.'],
rele:['Hanche : extension freinée, puis flexion. Bassin : rétroversion.','Excentrique à la descente.','Bas du dos qui se décolle.','Descendre trop bas trop tôt.'],
supe:['Rachis et hanches : extension. Épaules : flexion.','Concentrique, puis tenue 2 s.','Monter trop haut en pinçant les lombaires.','Lever la tête.'],
chien:['Cheville : flexion dorsale. Hanche : flexion, genou tendu.','Étirement dynamique, un côté puis l’autre.','Arrondir le dos.','Forcer le talon au sol.'],
ehan:['Hanche arrière : extension.',HOLD,'Cambrer le bas du dos.','Relâcher la fesse arrière.'],
leza:['Hanche avant : flexion profonde. Hanche arrière : extension.',HOLD,'Arrondir le dos.','Genou avant qui tombe vers l’intérieur.'],
pinc:['Hanche : flexion, genou tendu.',HOLD,'Arrondir le dos pour aller plus loin.','Verrouiller le genou en force.'],
pige:['Hanche avant : flexion et rotation externe.',HOLD,'Bassin qui bascule sur le côté.','Forcer si le genou tire.'],
chaa:['Rachis : flexion et extension alternées.','Mobilisation active, sans tenue.','Bouger seulement le cou.','Aller vite.'],
fili:['Rachis thoracique : rotation. Épaule : adduction horizontale.',HOLD,'Hanches qui partent sur le côté.','Forcer sur la nuque.'],
chio:['Épaule : flexion complète. Rachis thoracique : extension.',HOLD,'Cambrer les lombaires au lieu d’ouvrir le haut du dos.','Reculer les hanches.'],
sphi:['Rachis et hanches : extension douce.',HOLD,'Hausser les épaules.','Serrer les fesses.'],
yogi:['Hanches : flexion profonde et abduction. Chevilles : flexion dorsale.',HOLD,'Talons qui décollent.','Dos qui s’arrondit.'],
eava:['Poignet : extension, doigts tendus.',HOLD,'Décoller les paumes.','Forcer malgré une douleur au poignet.'],
papi:['Hanches : abduction et rotation externe.',HOLD,'Appuyer sur les genoux.','Arrondir le dos.'],
tors:['Rachis : rotation.',HOLD,'Épaule opposée qui se décolle.','Retenir sa respiration.'],
bebe:['Hanches : flexion et abduction.',HOLD,'Décoller le sacrum du sol.','Tirer avec la nuque.'],
jamu:['Aucun mouvement : position de repos.','Relâchement.','Fesses trop loin du mur.','Garder le téléphone en main.']};
const fiche=k=>{const f=FI[k],R=roles(k,1).filter(o=>o.l.length),N={P:STR[k]?'Étirés':'Moteurs',S:'Aident',T:'Stabilisent'};return`<dl class="fa"><dt>Mouvement</dt><dd>${f[0]}</dd><dt>Contraction</dt><dd>${f[1]}</dd>${R.map(o=>`<dt><i style="background:${RF[o.r]}"></i>${N[o.r]}</dt><dd>${o.l.map(q=>q.t).join(' ; ')}</dd>`).join('')}<dt>Erreurs</dt><dd>${f[2]} ${f[3]}</dd><dt>Repère</dt><dd>${X[k].e}</dd><dt>Utilité</dt><dd>${WHY[k]}</dd></dl>`};
