import re
def rep(s,rs):
    for a,b in rs:
        assert a in s,a[:90]; s=s.replace(a,b,1)
    return s
d=open('draw7.js').read()
d=rep(d,[("let best=0,a,b;","let best=0,a,b,key;"),("best=d;a=u;b=w}","best=d;a=u;b=w;key=z}"),
("if(best<8)return'';\n","if(best<8)return'';\n if(key==='h'||best<22){const e=Math.max(18,best)/2,u=(b[0]-a[0])/best,w=(b[1]-a[1])/best,x=p.h[0]>66?20:100,y=Math.max(20,Math.min(74,(a[1]+b[1])/2)),q=Math.atan2(w,u),X1=x+u*e,Y1=y+w*e;return`<path d=\"M${x-u*e} ${y-w*e}L${X1} ${Y1}${[.55,-.55].map(z=>`M${X1} ${Y1}L${X1-7*Math.cos(q+z)} ${Y1-7*Math.sin(q+z)}`).join('')}\" fill=\"none\" stroke=\"var(--ink)\" stroke-width=\"2.2\" stroke-linecap=\"round\"/>`}\n"),
("ok:['Bras tendus',{h:[58,59],t:231","ok:['Bras tendus',{h:[53,65],t:226"),
('viewBox="-24 0 170 122"','viewBox="-12 0 146 122"')])
open('draw7.js','w').write(d)

p=open('plan2.js').read()
i=p.index("/* ---- vues ---- */"); gu0=p.index("const A=(u,t)=>"); gu1=p.index("const V={")
GU=p[gu0:gu1]; core=p[:i]; tail=p[i:gu0]
zz=tail[tail.index("const zz=i=>"):tail.index("return`<section class=\"blk\"><h3>Ce soir")]
core=rep(core,[
("const S=(c,sh,t,m,li,ex,n)=>({c,","const S=(c,sh,t,m,li,ex,n)=>({k:ex||(c==='calm'?'repos':c),c,"),
("'Pieds : à chaque fois qu’un pied coupe, repose-le sans élan, ventre serré'","'Bras : garde les bras tendus entre deux mouvements, pousse avec les jambes'"),
("else s.push(dev(),tir('tirA','Force dévers A'));f='bloc'}","else s.push(dev(),TW.includes(w)?tst():tir('tirA','Force dévers A'));if(w===14)s.splice(1,0,tst());f='bloc'}"),
(" const abA=()=>"," const tst=()=>S('renfo','Tests','Tests de force',15,['À la place du renfo dévers, bien échauffé.','Un seul essai propre par test. Arrête avant de te crisper.'],'tests',1);\n const abA=()=>"),
("const plan=(i,E)=>{","const TW=[2,6,10,14];\nconst plan=(i,E)=>{"),
("const ST={j:{},lv:{}};","const ST={j:{},lv:{},nv:{},te:{}};\nconst lo=(i,k)=>(sj(i).lo||{})[k];"),
("real.push(kOf(at)==='n'?0:","real.push(lo(at,'run')?lo(at,'run').d:kOf(at)==='n'?0:"),
("r.ok=load(a.filter((p,q)=>kOf(k*7+q)==='y')).tot;return r","r.ok=a.reduce((t,p,q)=>t+p.s.reduce((u,s)=>u+(lo(k*7+q,s.k)?lo(k*7+q,s.k).d:kOf(k*7+q)==='y'?s.m:0),0),0);return r"),
])
core=core.replace("const org=i=>","const org=i=>",1)
GU=rep(GU,[
("['oler','Ce que racontent","['grimp','Grimper en dévers',[]],\n['eff','À quel effort courir',[['La règle simple','Quatre sorties sur cinq en vert. Si tu hésites, ralentis : la séance facile sert à préparer la dure.']]],\n['oler','Ce que racontent"),
("['tri','Fatigué ? Enlève dans cet ordre'","['tri','Fatigue et douleur : que faire'"),
("['1. Jambes, rappel','Le mercredi.'],['2. Abdos B et bloc du dimanche','Remplace par de la marche.'],['3. La séance intense du mercredi','Transforme-la en footing facile.'],['4. Le bloc technique du jeudi',''],\n",""),
])
views=r"""/* ---- vues ---- */
const $=i=>document.getElementById(i);let cur=clamp(today+(nowD.getHours()>=20?1:0)),v='jour',mo=day(cur).getMonth(),ses=null,exo=null,grp='jambes',tw=0,SY='';
const phase=w=>w===15?'semaine de course':w>12?'affûtage':EASY.includes(w)?'semaine allégée':w<5?'base':w===12?'pic':'spécifique';
const rel=i=>i===today?'Aujourd’hui':i===today+1?'Demain':i===today-1?'Hier':'';
const NM={run:'Course',bloc:'Bloc',renfo:'Renfo et abdos',calm:'Étirements'};
const IC={run:'<path d="M2 19l6.5-11 4 6 2.5-4 7 9z" fill="currentColor"/>',bloc:'<path d="M6 4l9-1 6 7-3 9-10 2-5-8z" fill="currentColor"/><circle cx="12" cy="11" r="2" fill="var(--bg)"/>',renfo:'<path d="M2 9v6M6 6v12M18 6v12M22 9v6M6 12h12" stroke="currentColor" stroke-width="2.6" fill="none" stroke-linecap="round"/>',calm:'<path d="M2 10q5-6 10 0t10 0M2 17q5-6 10 0t10 0" stroke="currentColor" stroke-width="2.4" fill="none" stroke-linecap="round"/>'};
const ico=c=>`<span class="ic ${c}"><svg viewBox="0 0 24 24" aria-hidden="true">${IC[c]}</svg></span>`;
const go=(a,b)=>`<div class="go"><button data-s="-1" aria-label="Précédent">‹</button><div><h2>${a}</h2><p class="m">${b}</p></div><button data-s="1" aria-label="Suivant">›</button></div>`;
const stack=(x,mx)=>`<span class="stk">${['run','bloc','renfo','calm'].map(c=>x[c]?`<i class="${c}" style="width:${x[c]/mx*100}%"></i>`:'').join('')}</span>`;
const dayV=i=>load([P[i]]);
const tots=w=>{const x=W[w-1],b=Math.max(x.run,x.bloc);return`<div class="tot"><p><b>${hm(x.tot)}</b> de sport prévues${w===15?', plus les 100 km':''}</p>${x.ok?`<span class="stk big"><i class="run" style="width:${Math.min(100,x.ok/x.tot*100)}%"></i></span><p class="m">Déjà fait : <b style="color:var(--ink)">${hm(x.ok)}</b></p>`:''}${['run','bloc','renfo','calm'].map(c=>`<div><span>${NM[c]}</span><span class="stk"><i class="${c}" style="width:${x[c]/b*100}%"></i></span><b>${hm(x[c])}</b></div>`).join('')}<p class="m">Course : environ ${x.km} km${w===15?' avant la course':', dont la sortie longue de '+hm(x.lg)}.</p></div>`};
/* effort : 1 à 10, avec la zone visée */
const eff=(a,b,t)=>`<div class="eff"><p><b>Effort ${a===b?a:a+' à '+b} sur 10</b></p><div class="eb">${[1,2,3,4,5,6,7,8,9,10].map(n=>`<i class="z${n<5?1:n<8?2:3}${n>=a&&n<=b?' on':''}">${n}</i>`).join('')}</div><p class="m">${t}</p></div>`;
/* profil d'une séance de course : [minutes, intensité 0 marche, 1 facile, 2 soutenu, 3 côte] */
const prof=(s,w)=>{const Q=s.b,o=[];const li=s.li.join(' '),n=+(/(\d+) × /.exec(li)||[])[1],r=+(/× (\d+) min/.exec(li)||[])[1];
 if(n&&r&&(Q==='Côtes'||Q==='Allure soutenue')){const c=Q==='Côtes',a=+(/^(\d+) min/.exec(s.li[0])||[0,15])[1],z=+(/(\d+) min faciles/.exec(s.li[2]||'')||[0,10])[1];o.push([a,1,a+' min']);for(let q=0;q<n;q++){o.push([r,c?3:2]);if(q<n-1||c)o.push([2,1])}o.push([z,1,z+' min'])}
 else if(s.m>=110&&w>=5){let t=s.m;while(t>0){o.push([Math.min(25,t),1]);t-=25;if(t>0){o.push([Math.min(5,t),0]);t-=5}}}
 else o.push([s.m,1,hm(s.m)]);
 const T=o.reduce((a,x)=>a+x[0],0);
 const nm=n&&o.length>3&&s.m<110?`${n} × ${r} min ${Q==='Côtes'?'en côte':'soutenues'}`:s.m>=110&&w>=5?'25 min de course, 5 min de marche':'Tout en facile';
 const e=Q==='Côtes'?eff(7,8,'En côte : souffle court, mais tu finis chaque répétition à la même vitesse. Le reste est très facile.'):Q==='Allure soutenue'?eff(6,7,'Tu peux dire une phrase courte, pas tenir une conversation.'):s.m>=110?eff(3,4,'Tu dois pouvoir parler du début à la fin. Dans le doute, ralentis.'):eff(2,3,'Très facile : tu parles en phrases complètes, tu finis plus frais qu’au départ.');
 return`<div class="pf" role="img" aria-label="${nm}">${o.map(x=>`<i class="p${x[1]}" style="width:${x[0]/T*100}%">${x[2]&&x[0]/T>.14?`<span>${x[2]}</span>`:''}</i>`).join('')}</div><p class="pc"><b>${nm}</b></p>${e}`};
const fuel=m=>{const n=Math.floor(m/30);return`<div class="fu"><h3>Quoi avaler, et quand</h3><div class="ln">${[...Array(n)].map((_,q)=>`<span><i></i>${hm((q+1)*30).replace(' min','').replace(/^(\d+)$/,'0 h $1')}</span>`).join('')}</div><p>À chaque point : <b>30 g de glucides</b>. Une gorgée toutes les 10 à 15 min.</p><ul class="eq"><li>1 grosse banane</li><li>1 gel et une gorgée sucrée</li><li>2 pâtes de fruits</li><li>500 ml de boisson à 60 g par litre</li></ul></div>`};
const TI=w=>(w-1)%4;
const blocV=(s,w)=>{const L=s.b==='Bloc en dévers';return`<div class="pf" role="img" aria-label="Déroulé"><i class="p1" style="width:20%"><span>15 min</span></i><i class="p3" style="width:65%"><span>${L?'Blocs en dévers':'Blocs'}</span></i><i class="p0" style="width:15%"></i></div><p class="pc">Échauffement, blocs, retour au calme</p>`+(L||s.b==='Bloc technique'?tech(TE[(TI(w)+(L?0:2))%4],1):'')};
const tech=(t,h)=>`<div class="te">${h?'<p class="m">Le point technique du jour</p>':''}<h3>${t.t}</h3>${duo(t)}<p>${t.s}</p></div>`;
/* assiette : la part de féculents suit la séance */
const PL={1:[.5,.25,.25],2:[.34,.33,.33],3:[.25,.5,.25]};
const plate=(n,sm)=>{const q=PL[n],cs=['var(--veg)','var(--renfo)','var(--bloc)'],nm=['Légumes','Féculents','Protéines'],tc=['#fff','#231803','#fff'];let a=-Math.PI/2,h='';q.forEach((z,i)=>{const b=a+z*2*Math.PI,m=(a+b)/2,c=t=>[65+56*Math.cos(t),65+56*Math.sin(t)].map(x=>x.toFixed(1)).join(' ');h+=`<path d="M65 65L${c(a)}A56 56 0 ${z>.5?1:0} 1 ${c(b)}Z" fill="${cs[i]}" stroke="var(--bg)" stroke-width="2.5"/>${sm?'':`<text x="${65+31*Math.cos(m)}" y="${68+33*Math.sin(m)}" text-anchor="middle" font-size="10" font-weight="700" fill="${tc[i]}">${nm[i]}</text>`}`;a=b});return`<svg viewBox="0 0 130 130" role="img" aria-label="Assiette : ${q.map((z,i)=>Math.round(z*100)+' % '+nm[i].toLowerCase()).join(', ')}"><circle cx="65" cy="65" r="63" fill="var(--soft)" stroke="var(--rock)"/>${h}</svg>`};
const meal=i=>{const o=food(i);return`<section class="blk food"><h3>À manger : ${o[1].toLowerCase()}</h3><div class="two">${plate(o[0])}<ul>${o[2].map(x=>`<li>${x}</li>`).join('')}</ul></div></section>`};
@@ZZ@@return`<section class="blk"><h3>Ce soir : dormir</h3><p style="margin-top:8px"><b>${o[0]}.</b> ${o[1]}</p><button class="lnk" data-goto="zzz">Tous les conseils sommeil</button></section>`};
const seg=(n,on,o)=>`<div class="seg" role="group">${o.map(q=>`<button data-set="${n}" data-val="${q[0]}" aria-pressed="${on===q[0]}">${q[1]}</button>`).join('')}</div>`;
const hard=q=>{const l=sj(q).lo||{};return sj(q).m==='fatigue'||sj(q).m==='douleur'||Object.keys(l).some(z=>l[z].e>=9||l[z].p)};
const tired=()=>{let n=0;for(let q=today-3;q<=today;q++)if(hard(q))n++;return n>=3&&lvl(P[clamp(today)].w)===1};
const PN={genou:'Genou',tendon:'Tendon',dos:'Dos',epaule:'Épaule',doigts:'Doigts',autre:'Autre'};
const ache=i=>{const l=sj(i).lo||{},z=Object.keys(l).filter(q=>l[q].p)[0];return z?l[z].p:''};
const pilot=i=>{const p=P[i];if(p.f==='race')return'';const a=i>=today&&i<=today+1||sj(i).m,b=i<=today,c=i>=today&&i%7<6&&p.w<15&&!kOf(i),y=i===today&&!sj(i).m&&ache(i-1);
 return(y?`<section class="pil hot"><p><b>Hier, tu as noté une douleur : ${PN[y].toLowerCase()}.</b></p><p>Teste en marchant et dans l’escalier. Si ça fait encore mal, adapte la journée.</p><button class="lnk" data-set="m" data-val="douleur">Adapter aujourd’hui</button></section>`:'')+(a||b||c?`<section class="pil">${a?`<p><b>Tu te sens comment ?</b></p>${seg('m',sj(i).m,[['ok','En forme'],['fatigue','Fatigué'],['douleur','Douleur']])}`:''}${b?`<p><b>Journée</b></p>${seg('k',kOf(i),[['y','Tout fait'],['n','Pas fait']])}`:''}${c?`<button class="lnk" data-swap="${i}">Échanger avec ${i===today?'demain':'le lendemain'}</button>`:''}${tired()?`<p class="al">Trois jours durs sur quatre. <button class="lnk" data-set="lv" data-val="0.8">Passer en charge allégée</button></p>`:''}<p class="m" id="sync">${SY}</p></section>`:'')};
const GR=[['jambes','Jambes fortes','Le lundi. Peu de répétitions, mais dures.'],['jamB','Jambes, rappel','Le mercredi. Bonds en premier.'],['tirA','Dévers A','Le mardi à la salle, après le bloc.'],['tirB','Dévers B','Le jeudi, à la salle ou chez toi.'],['abA','Abdos A','Le mercredi.'],['abB','Abdos B','Le dimanche, ou la vidéo de 10 min d’Emil Abrahamsson.'],['etirR','Étirements jambes','Après la course et le vendredi.'],['etirB','Dos et hanches','Après la grimpe.'],['etirS','Du soir','Le vendredi, et chaque soir où tu en as envie.']];
const rest=k=>k==='jambes'?120:/tir/.test(k)?90:k==='jamB'?45:k==='abA'?30:k==='abB'?20:0;
const setsOf=s=>/etir/.test(s.k)?1:s.n||2;
const NV={f:'Plus facile','':'Normal',d:'Plus dur'};
const lv=k=>VA[k]&&VA[k][ST.nv[k]]?ST.nv[k]:'';
const row=(k,q,at,w)=>`<button class="ro" ${at}><span class="th">${thumb(k,lv(k))}</span><span><b>${X[k].n}</b><span class="m">${lv(k)?gx(k,lv(k)).t+'. ':''}${X[k].w}</span></span><strong>${q}</strong></button>`;
const vars=k=>VA[k]?`<div class="va">${['f','','d'].map(l=>l&&!VA[k][l]?'':`<button data-nv="${k}" data-l="${l}" aria-pressed="${lv(k)===l}">${thumb(k,l)}<b>${NV[l]}</b><span>${l?VA[k][l].t:'Version de base'}</span></button>`).join('')}</div>`:'';
const expl=k=>{const x=gx(k,lv(k));return`<dl class="xp"><dt>Comment</dt><dd>${x.s}</dd><dt>À sentir</dt><dd>${cap(x.w)}</dd><dt>Attention</dt><dd>${X[k].e}</dd><dt>Pourquoi</dt><dd>${WHY[k]}</dd></dl>`};
/* ---- séance guidée ---- */
const curS=()=>ses&&P[ses.i].s.filter(s=>s.k===ses.k)[0];
const dots=(n,d)=>`<div class="sets">${[...Array(n)].map((_,q)=>`<button data-tick="${q}" aria-pressed="${q<d}" aria-label="Série ${q+1}">${q<d?'✓':q+1}</button>`).join('')}</div>`;
const sesV=()=>{const s=curS();if(!s){v='jour';return V.jour()}const w=P[ses.i].w,L=SETS[s.k]||[],n=setsOf(s);
 const hd=`<div class="sh"><button data-ses="quit" aria-label="Fermer">✕</button><div class="pb">${L.map((_,q)=>`<i class="${ses.st==='fin'||q<ses.st?'y':q===ses.st?'c':''}"></i>`).join('')}</div></div>`;
 if(ses.st==='fin')return hd+finV(s);
 if(ses.st<0||!L.length){const o=/tir|abB|jamB|abA|jambes/.test(s.k);
  return hd+`<h2>${s.t}</h2>`+(s.c==='run'&&s.m?prof(s,w)+(s.m>=110?fuel(s.m):''):s.c==='bloc'?blocV(s,w):'')+(o?cyc(w):'')+`<ul class="li">${s.li.map(l=>`<li>${l}</li>`).join('')}</ul>`+(s.k==='tests'?tests():'')+(L.length?`<h3>Au programme</h3><div class="rw">${L.map((k,q)=>row(k,(o?n+' × ':'')+dose(k,w),`data-st="${q}"`,w)).join('')}</div>`:'')+(s.m?`<div class="bt"><button class="cta" data-ses="${L.length?'go':'fin'}">${L.length?'Commencer':'C’est fait'}</button></div>`:'')}
 const k=L[ses.st],q=dose(k,w),d=ses.dn[k]||0,t=secs(q),two=/côté|jambe|bras/.test(q);
 return hd+`<div class="bg">${big(k,lv(k))}</div><div class="hx"><h2>${X[k].n}</h2><strong>${n>1?n+' × ':''}${q}</strong></div>${n>1?dots(n,d):''}<div id="tm">${tmV()}</div>${t?`<button class="cta alt" data-hold="${t}" data-two="${two?1:''}">${d>=n&&n>1?'Refaire':'Lancer'} ${t<60?t+' s':t/60+' min'}${two?' par côté':''}</button>`:n>1&&d<n?`<p class="m hint">Touche un rond à la fin de chaque série : le repos démarre tout seul.</p>`:''}<h3>Trop dur, trop facile ?</h3>${vars(k)||'<p class="m">Pas de variante : va moins loin si ça tire trop.</p>'}${expl(k)}<div class="bt"><button data-st="${ses.st-1}">‹ Retour</button><button class="cta" data-st="${ses.st+1<L.length?ses.st+1:'fin'}">${ses.st+1<L.length?'Suivant':'Terminer'}</button></div>`};
const finV=s=>{const f=ses.f;return`<h2>C’était comment ?</h2><p class="m">${s.b}. Vingt secondes, et le plan s’ajuste.</p><h3>Durée réelle</h3><div class="stp"><button data-fd="-5" aria-label="Moins 5 minutes">−</button><b>${hm(f.d)}</b><button data-fd="5" aria-label="Plus 5 minutes">+</button></div><h3>Effort ressenti</h3><div class="eb tap">${[1,2,3,4,5,6,7,8,9,10].map(n=>`<button data-fe="${n}" class="z${n<5?1:n<8?2:3}${f.e===n?' on':''}" aria-pressed="${f.e===n}">${n}</button>`).join('')}</div><p class="m">${f.e?f.e<5?'Facile : tu aurais pu continuer longtemps.':f.e<8?'Soutenu : tu étais content de finir.':'Très dur : à garder rare.':'1 = promenade, 10 = tout donné.'}</p><h3>Une douleur ?</h3><div class="jump"><button data-fp="" aria-pressed="${!f.p}">Non</button>${Object.keys(PN).map(z=>`<button data-fp="${z}" aria-pressed="${f.p===z}">${PN[z]}</button>`).join('')}</div>${f.p?'<p class="m">Une douleur, pas des courbatures. Demain, la page te proposera d’adapter la journée.</p>':''}<div class="bt"><button data-st="-1">‹ Retour</button><button class="cta" data-ses="save">Enregistrer</button></div>`};
/* minuteur */
let T=null,AC=null;
const tmV=()=>{if(!T)return'';const r=Math.max(0,Math.ceil((T.end-Date.now())/1000)),a=T.q[0],f=1-(T.end-Date.now())/(a[0]*1000);return`<div class="tm ${a[2]||''}"><svg viewBox="0 0 80 80"><circle cx="40" cy="40" r="35" fill="none" stroke="var(--line)" stroke-width="7"/><circle cx="40" cy="40" r="35" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round" stroke-dasharray="220" stroke-dashoffset="${(220*Math.max(0,Math.min(1,f))).toFixed(1)}" transform="rotate(-90 40 40)"/><text x="40" y="48" text-anchor="middle" font-size="24" font-weight="800" fill="var(--ink)">${r>99?Math.floor(r/60)+':'+('0'+r%60).slice(-2):r}</text></svg><div><b>${a[1]}</b><br><button class="lnk" data-tm="skip">Passer</button></div></div>`};
const beep=(f,d)=>{try{if(!AC)return;const o=AC.createOscillator(),g=AC.createGain();o.frequency.value=f;g.gain.value=.15;o.connect(g);g.connect(AC.destination);o.start();o.stop(AC.currentTime+d)}catch(e){}};
const wake=()=>{try{AC=AC||new(window.AudioContext||window.webkitAudioContext)();AC.resume&&AC.resume()}catch(e){}};
const startT=q=>{T=q.length?{q,end:Date.now()+q[0][0]*1000}:null;const e=$('tm');if(e)e.innerHTML=tmV()};
const nextT=()=>{const a=T.q[0],b=T.q.slice(1);beep(b.length?660:990,.25);if(a[3])markSet();startT(b.length?b:T.after||[])};
setInterval(()=>{if(!T)return;if(Date.now()>=T.end)nextT();else{const e=$('tm');if(e){const r=T.end-Date.now();if(r<3300&&r%1000>740)beep(440,.08);e.innerHTML=tmV()}}},250);
const markSet=()=>{const s=curS(),k=SETS[s.k][ses.st],n=setsOf(s);ses.dn[k]=Math.min(n,(ses.dn[k]||0)+1);keep();const e=document.querySelector('.sets');if(e)e.outerHTML=dots(n,ses.dn[k])};
/* cycle de force */
const cyc=w=>{const b=bi(w);return`<div class="cy">${[['Apprendre','S1 à 4'],['Forcer','S5 à 11'],['Entretenir','S12 à 14']].map((x,i)=>`<span class="${i===b?'on':''}"><b>${x[0]}</b>${x[1]}</span>`).join('')}</div><p class="m">${['Des gestes propres, charge modérée. Arrête avec 3 répétitions en réserve.','Moins de répétitions, plus lourd. Si les 2 dernières sont faciles, passe à « Plus dur ».','Peu de volume, toujours lourd : tu gardes la force sans te fatiguer.'][b]}</p>`};
/* tests */
const TT=[['susp','Suspension active','s',5,'Bras tendus, épaules engagées. Arrête quand elles remontent.',0],['trac','Tractions','rép.',1,'Même élastique à chaque test. Menton à la barre.',0],['late','Planche latérale','s',5,'Côté le plus faible. Arrête quand le bassin tombe.',0],['moll','Mollet, une jambe','rép.',1,'Pied à plat, genou tendu, jusqu’à ne plus monter aussi haut.',0],['bloc','Bloc repère en dévers','essais',1,'Choisis un bloc dur mais faisable et garde le même. S’il disparaît, prends-en un de même niveau.',1]];
const tests=()=>{const w=TW[tw],x=ST.te[w]||{};return`<div class="seg">${TW.map((q,i)=>`<button data-tw="${i}" aria-pressed="${i===tw}">S${q}</button>`).join('')}</div>`+TT.map(t=>{const vs=TW.map(q=>(ST.te[q]||{})[t[0]]),mx=Math.max(1,...vs.map(z=>z||0));return`<div class="ts"><div><b>${t[1]}</b><p class="m">${t[4]}</p></div><div class="sp">${vs.map((z,i)=>`<i style="height:${z?Math.max(8,z/mx*100):4}%" class="${i===tw?'on':''}${z?'':' no'}"><span>${z||''}</span></i>`).join('')}</div><div class="stp"><button data-te="${t[0]}" data-dl="${-t[3]}" aria-label="Moins">−</button><b>${x[t[0]]?x[t[0]]+' '+t[2]:'à noter'}</b><button data-te="${t[0]}" data-dl="${t[3]}" aria-label="Plus">+</button></div>${t[5]?'<p class="m">Ici, moins il y a d’essais, mieux c’est.</p>':''}</div>`}).join('')};
const sub=()=>`<div class="sub">${[['sem','Semaine'],['mois','Mois'],['vol','Volume'],['prog','Progrès']].map(x=>`<button data-v="${x[0]}" ${v===x[0]?'aria-current="page"':''}>${x[1]}</button>`).join('')}</div>`;
@@GU@@
/* visuels du guide */
const zones=o=>`<div class="zo">${o.map(x=>`<div class="${x[0]}"><b>${x[1]}</b><span>${x[2]}</span></div>`).join('')}</div>`;
const steps=o=>`<ol class="st">${o.map(x=>`<li><b>${x[0]}</b><span>${x[1]}</span></li>`).join('')}</ol>`;
const GV={
tri:()=>`<p><b>Douleur pendant l’effort, de 0 à 10</b></p>`+zones([['a','0 à 2','Continue. Elle ne doit pas augmenter.'],['b','3 à 4','Raccourcis, plus de sauts ni de descentes.'],['c','5 et plus','Arrête la séance.']])+`<p class="m">Et le lendemain matin, elle ne doit pas être pire que la veille.</p><p style="margin-top:18px"><b>Fatigué : enlève dans cet ordre</b></p>`+steps([['Jambes, rappel','le mercredi'],['Abdos B et bloc du dimanche','remplace par de la marche'],['Séance intense du mercredi','devient un footing facile'],['Bloc technique du jeudi','en dernier']]),
eat:()=>`<div class="p3">${[[1,'Jour calme'],[2,'Jour de sport'],[3,'Veille et jour de longue']].map(x=>`<figure>${plate(x[0],1)}<figcaption>${x[1]}</figcaption></figure>`).join('')}</div><p class="lg" style="margin-top:12px"><span class="tag" style="background:var(--veg);color:#fff">Légumes</span> <span class="tag renfo">Féculents</span> <span class="tag bloc">Protéines</span></p>`,
zzz:()=>`<p><b>Une soirée type, pour un lever à 7 h</b></p>`+steps([['12 h','Dernier café'],['20 h','Fin de la grimpe, puis dîner'],['21 h 30','Lumière basse, écrans rangés'],['22 h','Étirements du soir, respiration lente'],['22 h 30','Au lit, chambre fraîche'],['7 h','Lever, même heure le week-end']]),
grimp:()=>TE.map(t=>tech(t)).join(''),
eff:()=>eff(1,10,'')+zones([['a','1 à 4 : facile','Tu parles en phrases complètes. Footings et sorties longues.'],['b','5 à 7 : soutenu','Une phrase courte à la fois. Allure soutenue du mercredi.'],['c','8 à 10 : dur','Quelques mots. Côtes seulement.']]),
oler:()=>`<div class="ra">${[['0 à 25 km','Marais, forêt, plages','sa',25.2,'Départ de nuit, frontale. Pars trop lentement.'],['25 à 48 km','Plages de sable mou, dunes, vignes','sb',22.7,'Marche dans le sable mou. Base de vie au km 48 : chaussettes, repas.'],['48 à 75 km','Sable, champs, route, phare de Chassiron','sc',28.5,'Le passage le plus dur au moral. Mange même sans faim.'],['75 à 100 km','Marais et surtout route','sd',24.5,'Ça roule : petits pas, marche régulière.']].map(x=>`<div><i class="${x[2]}" style="height:${x[3]*3.6}px"></i><p><b>${x[0]}</b><br>${x[1]}<br><span class="m">${x[4]}</span></p></div>`).join('')}</div><p class="m">D’après le parcours 2026. Barrières 2026 : 14 h au km 48, 18 h au km 75.</p>`};
const GN=['Risques','Fatigue et douleur','Manger','Dormir','Dévers','Effort','Oléron','Pourquoi'];
const V={
jour(){const p=P[cur],d=day(cur),r=rel(cur),x=dayV(cur),nx=p.s.filter(s=>s.m&&!lo(cur,s.k))[0];
 return go(cap(J[d.getDay()])+' '+d.getDate()+' '+M[d.getMonth()].replace('décembre','déc.').replace('janvier','janv.').replace('février','févr.'),(r?r+', ':'')+'semaine '+p.w+', '+phase(p.w))+`<div class="day">${p.s.map(s=>{const l=lo(cur,s.k);return`<button class="se" data-open="${s.k}">${ico(s.c)}<span><b>${s.b}</b><span class="m">${l?`Fait en ${hm(l.d)}, effort ${l.e||'?'}`:SETS[s.k]?SETS[s.k].length+' exercices guidés':s.c==='run'&&s.m?{'Côtes':'Souffle court en côte','Allure soutenue':'Effort 6 à 7 sur 10'}[s.b]||'Facile, tu peux parler':s.k==='tests'?'Cinq mesures à noter':s.c==='bloc'?'Avec un point technique':'Touche pour les consignes'}</span></span><strong>${l||kOf(cur)==='y'&&s.m?'✓':s.m?hm(s.m):''}</strong></button>`}).join('')}${nx&&cur<=today&&kOf(cur)!=='y'?`<button class="cta" data-open="${nx.k}">Commencer : ${nx.b.toLowerCase()}</button>`:''}${x.tot?`<p class="m">${hm(x.tot)} au total</p>`:''}</div>`+(p.note?`<p class="no">${p.note}</p>`:'')+pilot(cur)+meal(cur)+zz(cur)},
seance:sesV,
exo(){const k=exo;return`<div class="sh"><button data-ses="quit" aria-label="Fermer">✕</button></div><div class="bg">${big(k,lv(k))}</div><div class="hx"><h2>${X[k].n}</h2><strong>${dose(k,P[clamp(today)].w)}</strong></div>${VA[k]?'<h3>Les variantes</h3><p class="m">Celle que tu choisis sera utilisée dans tes séances.</p>'+vars(k):''}${expl(k)}<div class="bt"><button data-ses="quit">‹ Retour</button></div>`},
sem(){const w=P[cur].w,a=(w-1)*7,A=day(a),B=day(a+6);return sub()+go('Semaine '+w,`${A.getDate()} ${M[A.getMonth()]} au ${B.getDate()} ${M[B.getMonth()]}, ${phase(w)}`)+tots(w)+'<div class="wk">'+[0,1,2,3,4,5,6].map(k=>{const i=a+k,p=P[i],d=day(i),x=dayV(i);return`<button data-d="${i}" class="${i===today?'now':''}"><span class="d">${J[d.getDay()].slice(0,3)}.<b>${d.getDate()}</b></span><span>${p.s.map(s=>`<span class="s">${ico(s.c)}${s.t}</span>`).join('')}</span><span class="r">${x.tot?hm(x.tot):''}${kOf(i)==='y'?'<em>fait</em>':kOf(i)==='n'?'<em class="no">pas fait</em>':''}</span></button>`}).join('')+'</div><p class="leg m">Le dimanche, écris « bilan » à Claude : il lit tes durées, tes efforts et tes douleurs, et ajuste la semaine suivante. Vélo du trajet non compté.</p>'},
vol(){return sub()+`<h2>Ton volume</h2><p class="m" style="margin:6px 0 12px">Tu montes par paliers, tu récupères aux semaines allégées, puis tu baisses avant la course.</p><section class="pil"><p><b>Charge à partir de cette semaine</b></p>${seg('lv',String(lvl(P[clamp(today)].w)),[['1','Normale'],['0.8','Allégée, −20 %']])}<p class="m">Si tu rates ou raccourcis plusieurs sorties longues, les suivantes baissent toutes seules, pour ne pas dépasser d’environ 10 % la plus longue du mois.</p>${Math.max(...E)<180?'<p class="al">Ta plus longue sortie prévue fait moins de 3 h : les 100 km deviennent risqués. Parles-en avec Claude pour revoir l’objectif.</p>':''}</section><p class="lg">${['run','bloc','renfo','calm'].map(c=>`<span class="tag ${c}">${NM[c]}</span>`).join(' ')}</p><div class="vol">`+W.map((x,k)=>{const A=day(k*7),w=k+1;return`<button data-w="${k}" class="${P[clamp(today)].w===w?'now':''}"><span><b>S${w}</b><br><span class="m">${A.getDate()} ${['janv.','févr.','mars','avril','mai','juin','juil.','août','sept.','oct.','nov.','déc.'][A.getMonth()]}</span></span><span>${stack(x,MX)}<span class="m">${w===15?'Course : 100 km samedi':`${x.km} km, longue ${hm(x.lg)}`}${x.ok?`, fait ${hm(x.ok)}`:''}${EASY.includes(w)?', allégée':w===12?', pic':w===13||w===14?', affûtage':''}</span></span><b>${hm(x.tot)}</b></button>`}).join('')+'</div><p class="leg m">Kilomètres estimés à partir de tes allures.</p>'},
mois(){const y=mo===11?2026:2027,n=new Date(y,mo+1,0).getDate(),o=(new Date(y,mo,1).getDay()+6)%7;let h=sub()+go(cap(M[mo])+' '+y,'Touche un jour pour l’ouvrir')+'<div class="cal">'+['L','M','M','J','V','S','D'].map(x=>`<span>${x}</span>`).join('')+'<span></span>'.repeat(o);for(let k=1;k<=n;k++){const i=Math.round((new Date(y,mo,k,12)-day(0))/864e5),p=P[i];h+=p?`<button data-d="${i}" class="${i===today?'now':''}"><b>${k}${kOf(i)==='y'?' ✓':''}</b>${p.s.filter((s,j)=>s.c!=='calm'||!j).map(s=>`<i class="${s.c}">${s.sh==='Course'?'Run':s.sh}</i>`).join('')}</button>`:`<span style="padding-top:4px">${k}</span>`}return h+'</div><p class="leg m">Une durée (2h, 3h30), c’est la sortie longue. Run : footing, côtes ou allure soutenue.</p>'},
prog(){const L=[];for(let i=today;i>=0&&L.length<8;i--){const l=sj(i).lo||{};Object.keys(l).forEach(k=>{const s=P[clamp(i)].s.filter(z=>z.k===k)[0];L.push([i,s?s.b:'Séance',l[k]])})}
 return sub()+`<h2>Tes progrès</h2><h3>Ton cycle de force</h3>${cyc(P[clamp(today)].w)}<h3>Tests, toutes les 4 semaines</h3><p class="m">Le mardi des semaines 2, 6, 10 et 14, à la place du renfo dévers.</p>${tests()}<h3>Dernières séances</h3>${L.length?`<div class="lo">${L.map(x=>`<div><span>${day(x[0]).getDate()}/${day(x[0]).getMonth()+1}</span><span><b>${x[1]}</b>${x[2].p?`<br><span class="pn">Douleur : ${PN[x[2].p].toLowerCase()}</span>`:''}</span><span>${hm(x[2].d)}</span><i class="z${x[2].e<5?1:x[2].e<8?2:3}">${x[2].e||'?'}</i></div>`).join('')}</div>`:'<p class="m">Rien pour l’instant. Termine une séance et note l’effort : elle apparaîtra ici.</p>'}`},
guide(){return`<h2>Guide</h2><div class="jump">${GU.map((x,i)=>`<button data-j="${x[0]}">${GN[i]}</button>`).join('')}</div>`+GU.map(x=>`<section class="sec why" id="s-${x[0]}"><h3>${x[1]}</h3>${GV[x[0]]?`<div class="gv">${GV[x[0]]()}</div>`:''}<dl>${x[2].map(q=>`<dt>${q[0]}</dt><dd>${q[1]}</dd>`).join('')}</dl></section>`).join('')},
exos(){const g=GR.filter(x=>x[0]===grp)[0],w=P[clamp(today)].w;return`<h2>Exercices</h2>${play?'':'<button class="lnk" data-play="1">Animer les exercices</button>'}<div class="jump">${GR.map(x=>`<button data-grp="${x[0]}" aria-pressed="${x[0]===grp}">${x[1]}</button>`).join('')}</div><p class="m">${g[2]} Touche un exercice pour voir le geste, les variantes et l’utilité.</p>${/etir/.test(grp)?'':cyc(w)}<div class="rw">${SETS[grp].map(k=>row(k,(/etir/.test(grp)?'':'3 × ')+dose(k,w),`data-exo="${k}"`)).join('')}</div>`}};
const PV=['sem','mois','vol','prog'];
const draw=()=>{const f=v==='seance'||v==='exo';$('main').innerHTML=V[v]();document.body.className=v==='seance'||v==='exo'?'focus':'';$('anim').textContent=play?'Arrêter les animations':'Animer les exercices';document.querySelectorAll('#nav button').forEach(b=>b.dataset.v===v||b.dataset.v==='sem'&&PV.indexOf(v)>=0?b.setAttribute('aria-current','page'):b.removeAttribute('aria-current'))};
"""
views=views.replace("@@ZZ@@",zz).replace("@@GU@@",GU)
open('plan7.js','w').write(core+views)

h=open('shell.html').read()
i=h.index("const l=RACE-today;"); j=h.index("addEventListener('claude:export'")
h=h[:i]+r"""const l=RACE-today;$('left').innerHTML=l>0?`J-${l}`:l===0?'Jour J':'Course passée';
const top=(a)=>{const y=$('nav').parentNode.previousElementSibling.offsetHeight;if(a)scrollTo(0,0);else if(scrollY>y)scrollTo(0,y)};
const LSS='cap-oleron-seance';const keep=()=>{try{ses?localStorage.setItem(LSS,JSON.stringify(ses)):localStorage.removeItem(LSS)}catch(e){}};
let back='jour';
const open1=k=>{const s=P[cur].s.filter(z=>z.k===k)[0];if(!s)return;const o=lo(cur,k);if(!(ses&&ses.i===cur&&ses.k===k))ses={i:cur,k,st:-1,dn:{},f:o?Object.assign({},o):{d:s.m||0,e:0,p:''}};T=null;if(k==='tests')tw=Math.max(0,TW.indexOf(P[cur].w));v='seance';keep()};
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const t=b.dataset;
 if(t.set||t.swap){act(t);return}
 if(t.goto){v='guide';draw();$('s-'+t.goto).scrollIntoView();return}
 if(b.id==='anim'||t.play){play=!play;draw();return}
 if(t.j){$('s-'+t.j).scrollIntoView();return}
 if(t.tm){if(T)nextT();return}
 if(t.tick!==undefined){wake();const s=curS(),k=SETS[s.k][ses.st],n=setsOf(s),q=+t.tick,d=ses.dn[k]||0;ses.dn[k]=q<d?q:q+1;keep();document.querySelector('.sets').outerHTML=dots(n,ses.dn[k]);const r=rest(s.k);startT(q>=d&&q+1<n&&r?[[r,'Repos']]:[]);return}
 if(t.hold){wake();const h=+t.hold,s=curS(),n=setsOf(s),k=SETS[s.k][ses.st],d=ses.dn[k]||0,r=rest(s.k);if(d>=n)ses.dn[k]=0;const q=[[4,'Prépare-toi','pre']];if(t.two)q.push([h,'Premier côté','hold'],[5,'Change de côté','pre'],[h,'Deuxième côté','hold',1]);else q.push([h,'Tiens, respire','hold',1]);if(n>1&&d%n+1<n&&r)q.push([r,'Repos']);startT(q);return}
 if(t.nv){const n=Object.assign({},ST.nv);if(t.l)n[t.nv]=t.l;else delete n[t.nv];ST.nv=n;save1('nv');const y=scrollY;draw();scrollTo(0,y);return}
 if(t.te){const w=TW[tw],x=Object.assign({},ST.te[w]),z=Math.max(0,Math.min(300,(x[t.te]||0)+(+t.dl)));if(z)x[t.te]=z;else delete x[t.te];ST.te=Object.assign({},ST.te);ST.te[w]=x;save1('te');const y=scrollY;draw();scrollTo(0,y);return}
 if(t.tw){tw=+t.tw;const y=scrollY;draw();scrollTo(0,y);return}
 if(t.fd||t.fe||t.fp!==undefined){const f=ses.f;if(t.fd)f.d=Math.max(5,Math.min(1200,f.d+(+t.fd)));if(t.fe)f.e=+t.fe;if(t.fp!==undefined)f.p=t.fp;keep();draw();return}
 if(t.ses){if(t.ses==='quit'){T=null;v=back;if(back==='jour')cur=ses?ses.i:cur;draw();return}
  if(t.ses==='go')ses.st=0;if(t.ses==='fin')ses.st='fin';
  if(t.ses==='save'){const i=ses.i,n=Object.assign({},sj(i)),L=Object.assign({},n.lo);L[ses.k]={d:ses.f.d,e:ses.f.e,p:ses.f.p};n.lo=L;if(P[i].s.filter(s=>s.m&&s.c!=='calm').every(s=>L[s.k]))n.k='y';ST.j[i]=n;touch(i);ses=null;T=null;keep();v='jour';cur=i;done();top(1);return}
  T=null;keep();draw();top(1);return}
 if(t.st!==undefined&&t.st!==''){ses.st=t.st==='fin'?'fin':+t.st;T=null;keep();draw();top(1);return}
 if(t.open){back='jour';open1(t.open);draw();top(1);return}
 if(t.exo){back='exos';exo=t.exo;v='exo';draw();top(1);return}
 if(t.grp){grp=t.grp;draw();return}
 if(t.v){v=t.v;if(v==='mois')mo=day(cur).getMonth()}
 else if(t.d){cur=+t.d;v='jour'}
 else if(t.w){cur=t.w*7;v='sem'}
 else if(t.s){const s=+t.s;if(v==='jour')cur=clamp(cur+s);else if(v==='sem')cur=clamp((P[cur].w-1+s)*7);else{const a=[11,0,1,2,3],k=Math.max(0,Math.min(4,a.indexOf(mo)+s));mo=a[k]}}
 else return;
 draw();top()});
"""+h[j:]
h=rep(h,[
("""k=u<.5?ease((u-.1)/.34):1-ease((u-.6)/.34);g.innerHTML=man(mix(x.p[0][1],x.p[1][1],k),x.m)})}""","""k=u<.5?ease((u-.1)/.34):1-ease((u-.6)/.34);g.innerHTML=man(mix(x.p[0][1],x.p[1][1],k),x.m);const n=g.ownerSVGElement.querySelector('[data-lab]'),z=k<.5?0:1;if(n){const q=(z+1)+'. '+x.p[z][0];if(n.textContent!==q)n.textContent=q}})}"""),
("const x=X[g.dataset.k],","const x=gx(g.dataset.k,g.dataset.l),"),
("JSON.stringify({j:ST.j,lv:ST.lv,pend})","JSON.stringify({j:ST.j,lv:ST.lv,nv:ST.nv,te:ST.te,pend})"),
("if(typeof d.o==='number')r.o=d.o;return r};","if(typeof d.o==='number')r.o=d.o;if(d.lo&&typeof d.lo==='object'){const L={};Object.keys(d.lo).sort().forEach(k=>{const x=d.lo[k];if(/^[a-zA-Z]{2,8}$/.test(k)&&x&&x.d>=0&&x.d<=1200)L[k]={d:Math.round(x.d),e:x.e>=1&&x.e<=10?Math.round(x.e):0,p:PN[x.p]?x.p:''}});if(Object.keys(L).length)r.lo=L}return r};\nconst okN=d=>{const r={};Object.keys(d||{}).sort().forEach(k=>{if(VA[k]&&(d[k]==='f'||d[k]==='d')&&VA[k][d[k]])r[k]=d[k]});return r};\nconst okT=d=>{const r={};TW.forEach(w=>{const x=d&&d[w];if(!x)return;const o={};TT.forEach(t=>{const n=+x[t[0]];if(n>0&&n<=300)o[t[0]]=n});r[w]=o});return r};\nconst RG={lv:['charge',d=>okL(d)],nv:['niveaux',okN],te:['tests',okT]};"),
("body=q==='lv'?{lv:ST.lv}:","body=RG[q]?{[q]:ST[q]}:"),
("db.doc(q==='lv'?'reglages/charge':'jours/j'+q)","db.doc(RG[q]?'reglages/'+RG[q][0]:'jours/j'+q)"),
(" SY=db?'Enregistrement…':'Enregistré sur cet appareil.';store();again();push()};"," done()};\nconst done=()=>{SY=db?'Enregistrement…':'Enregistré sur cet appareil.';store();again();push()};\nconst save1=q=>{touch(q);store();push()};"),
("ST.lv=okL(s.lv);","ST.lv=okL(s.lv);ST.nv=okN(s.nv);ST.te=okT(s.te);"),
("let r1=false,r2=false;const go2=()=>{if(r1&&r2){db=d;push()}};","let r1=false,r2=0;const go2=()=>{if(r1&&r2>=3){db=d;push()}};"),
("draw();ridge();link()","try{const s=JSON.parse(localStorage.getItem(LSS)||'null');if(s&&s.i===today&&P[s.i]&&P[s.i].s.some(z=>z.k===s.k)&&s.dn&&s.f)ses=s}catch(e){}\ntw=Math.max(0,TW.filter(w=>w<=P[clamp(today)].w).length-1);\ndraw();ridge();link()"),
("const okL=d=>","const okL=d=>"),
])
a=h.index(" d.doc('reglages/charge').onSnapshot("); b=h.index("\n",a)
h=h[:a]+""" Object.keys(RG).forEach(q=>{let f=0;d.doc('reglages/'+RG[q][0]).onSnapshot(s=>{if(s.metadata&&s.metadata.fromCache)return;if(s.exists&&!pend[q]){const n=RG[q][1](s.data()[q]);if(JSON.stringify(n)!==JSON.stringify(ST[q])){ST[q]=n;store();again()}}if(!f){f=1;r2++}go2()},()=>{})})};"""+h[b:]
# export : durée prévue et réalisée
h=rep(h,[("Repas:food(i)[1]","'Fait':Object.keys(sj(i).lo||{}).map(k=>hm(lo(i,k).d)+' effort '+lo(i,k).e).join(', ')||(kOf(i)==='y'?'oui':''),Repas:food(i)[1]"),
("h=220,x0=-10","h=220,x0=-10"),("180-W[k].tot/MX*78","190-W[k].tot/MX*58"),("`0 0 ${w} ${h}`","`0 62 ${w} 158`"),('cy="92" r="24"','cy="112" r="17"'),
("header svg{display:block;width:100%;height:220px}","header svg{display:block;width:100%;height:158px}"),
("top:0;padding:20px 16px;","top:0;padding:14px 16px;"),
("<h1>Cap sur<br>Oléron</h1>","<h1>Cap sur Oléron</h1>"),
(".top p b{font-size:28px;font-weight:800;display:block}",".top p{font-size:20px!important;font-weight:800;padding-top:3px}.top h1{font-size:26px}"),
('<button data-v="jour">Jour</button><button data-v="sem">Semaine</button><button data-v="vol">Volume</button><button data-v="mois">Mois</button><button data-v="exos">Exos</button><button data-v="guide">Guide</button>','<button data-v="jour">Aujourd’hui</button><button data-v="sem">Plan</button><button data-v="exos">Exos</button><button data-v="guide">Guide</button>'),
("padding:0 3px;min-height:52px;font-size:14px","padding:0 3px;min-height:52px;font-size:15px"),
("Version du 22 décembre, 15 h 50","Version du 22 décembre, 16 h 50"),
("--calm:#cfe2db;","--calm:#cfe2db;--veg:#3f7d4e;"),
(".leg{margin-top:16px","@@CSS@@\n.leg{margin-top:16px"),
])
h=h.replace("M[A.getMonth()].slice","M[A.getMonth()].slice")
css=""".tot>.m>b{font-size:16px}.li+.seg,.m+.seg{margin-top:14px}.focus header,.focus nav,.focus footer{display:none}.focus main{max-width:560px;padding-top:12px;padding-bottom:110px}main h3{margin-top:26px}.blk h3,.why h3,.te h3{margin-top:0}
.ic{display:inline-flex;align-items:center;justify-content:center;width:40px;height:40px;border-radius:12px;flex:none}.ic svg{width:22px;height:22px;display:block}
.day{margin-bottom:22px}.se{display:grid;grid-template-columns:40px minmax(0,1fr) auto;grid-gap:14px;gap:14px;align-items:center;width:100%;text-align:left;padding:12px 0;border-bottom:1px solid var(--line)}.se b,.ro b{display:block;font-weight:800;line-height:1.25}.se .m,.ro .m{font-size:14px;line-height:1.35;display:block}.se strong{font-weight:800;white-space:nowrap}
.cta{display:block;width:100%;min-height:54px;margin:16px 0 8px;padding:0 16px;background:var(--hot);background:var(--bloc);color:#fff;font-weight:800;font-size:17px;border-radius:14px}.cta.alt{background:none;border:2px solid var(--ink);color:var(--ink);margin-top:14px}
.no{margin-bottom:18px;max-width:66ch}.pil.hot{border:2px solid var(--hot);background:none}
.two{display:grid;grid-template-columns:132px minmax(0,1fr);grid-gap:16px;gap:16px;align-items:center;margin-top:12px}.two svg{width:100%}.two ul{margin:0;padding-left:18px;font-size:15px}
.sub{display:flex;border-bottom:1px solid var(--line);margin:-12px 0 20px}.sub button{flex:1 1 auto;padding:0 2px;font-size:15px;font-weight:600;color:var(--mut)}.sub [aria-current]{color:var(--ink);font-weight:800;box-shadow:inset 0 -3px 0 var(--ink)}
.stk.big{height:16px;background:var(--line);margin:10px 0 4px}
.wk .s{display:flex;align-items:center;font-size:15px;line-height:1.3}.wk .ic{width:26px;height:26px;border-radius:8px;margin-right:9px}.wk .ic svg{width:15px;height:15px}.wk button{grid-template-columns:44px minmax(0,1fr) auto}.wk .r{font-size:14px;font-weight:600;text-align:right;white-space:nowrap}
.sh{display:flex;align-items:center;margin-bottom:12px}.sh button{width:44px;height:44px;border:1px solid var(--line);border-radius:50%;flex:none;padding:0;font-size:17px}.pb{display:flex;flex:1;margin-left:14px}.pb i{flex:1;height:6px;border-radius:3px;background:var(--line);margin-right:4px}.pb .y{background:var(--run)}.pb .c{background:var(--hot)}
.bg{background:var(--soft);border-radius:16px;overflow:hidden}.bg svg{display:block;width:100%;max-height:300px}.hx{display:flex;align-items:baseline;justify-content:space-between;flex-wrap:wrap;margin:16px 0 4px}.hx h2{margin-right:12px}.hx strong{color:var(--bloc);font-size:19px;font-weight:800}
.sets{display:flex;margin-top:10px}.sets button{width:58px;height:58px;border-radius:50%;border:2px solid var(--rock);font-weight:800;font-size:20px;margin-right:12px;padding:0}.sets [aria-pressed=true]{background:var(--run);border-color:var(--run);color:#fff}.hint{margin-top:10px;font-size:15px}
.tm{display:flex;align-items:center;margin-top:14px;padding:12px;border-radius:14px;background:var(--soft);color:var(--run);font-size:18px}.tm b{color:var(--ink)}.tm svg{width:92px;height:92px;margin-right:16px;flex:none}.tm.hold{color:var(--hot)}.tm .lnk{color:var(--ink);font-size:15px}
.va{display:grid;grid-template-columns:repeat(auto-fit,minmax(92px,1fr));grid-gap:8px;gap:8px;margin-top:10px}.va button{border:2px solid var(--line);border-radius:12px;padding:0 0 8px;overflow:hidden;display:flex;flex-direction:column;text-align:center;line-height:1.25}.va svg{width:100%;background:var(--soft);display:block;margin-bottom:7px}.va b{font-size:14px;font-weight:800;padding:0 4px}.va span{font-size:13px;color:var(--mut);padding:2px 5px 0}.va [aria-pressed=true]{border-color:var(--run)}.va [aria-pressed=true] b{text-decoration:underline}
.xp{margin-top:20px}.xp dt{font-weight:800;margin-top:12px}.li{padding-left:20px;margin:16px 0 0}.li li{margin:7px 0}
.rw{margin-top:8px}.ro{display:grid;grid-template-columns:84px minmax(0,1fr) auto;grid-gap:12px;gap:12px;align-items:center;width:100%;text-align:left;padding:9px 0;border-bottom:1px solid var(--line)}.th{background:var(--soft);border-radius:10px;overflow:hidden}.th svg{display:block;width:100%}.ro strong{font-size:14px;font-weight:800;color:var(--bloc);text-align:right;max-width:84px;line-height:1.25}
.bt{display:flex;align-items:center;margin-top:26px}.bt button{min-height:54px;font-weight:700}.bt button:first-child:not(.cta){padding:0 18px 0 0;white-space:nowrap}.bt .cta{margin:0;flex:1}
.pf{display:flex;align-items:flex-end;height:96px;margin-top:16px;background:var(--soft);border-radius:12px;overflow:hidden;padding:0 6px}.pf i{display:flex;align-items:flex-end;justify-content:center;border-right:1px solid var(--soft);font-style:normal;font-size:13px;font-weight:700;border-radius:4px 4px 0 0}.pf span{padding-bottom:5px;white-space:nowrap}.p0{height:16%;background:var(--far,#9db0b5);background:var(--rock)}.p1{height:38%;background:var(--run);color:#fff}.p2{height:68%;background:var(--renfo);color:#231803}.p3{height:88%;background:var(--bloc);color:#fff}.pc{margin-top:8px}
.eff{margin-top:16px}.eb{display:flex;margin:8px 0}.eb>*{flex:1;height:34px;min-height:34px;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:14px;font-weight:700;margin-right:3px;border-radius:6px;padding:0;opacity:.32}.eb .on{opacity:1}.z1{background:var(--run);color:#fff}.z2{background:var(--renfo);color:#231803}.z3{background:var(--bloc);color:#fff}.eb.tap>*{height:48px;font-size:16px;opacity:.45}.eb.tap .on{opacity:1;box-shadow:0 0 0 3px var(--bg),0 0 0 6px var(--ink);z-index:1}
.fu .ln{display:flex;flex-wrap:wrap;margin:12px 0 6px}.fu .ln span{width:20%;font-size:13px;text-align:center;border-top:4px solid var(--renfo);padding-top:0;margin-bottom:10px}.fu .ln i{display:block;width:16px;height:16px;border-radius:50%;background:var(--hot);margin:-10px auto 4px}.eq{padding:0;margin:10px 0 0;list-style:none;display:flex;flex-wrap:wrap}.eq li{border:1px solid var(--line);border-radius:18px;padding:5px 12px;margin:0 6px 6px 0;font-size:14px}
.te{margin-top:24px}.te svg{display:block;width:100%;background:var(--soft);border-radius:12px;margin:10px 0}.gv .te:first-child{margin-top:12px}
.stp{display:flex;align-items:center;margin-top:8px}.stp button{width:52px;height:48px;border:1px solid var(--rock);border-radius:12px;font-size:22px;font-weight:700;padding:0}.stp b{min-width:112px;text-align:center;font-size:19px}
.jump [aria-pressed=true]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.cy{display:flex;margin:14px 0 8px}.cy span{flex:1;background:var(--soft);padding:9px 10px;font-size:13px;line-height:1.3;color:var(--mut);margin-right:3px}.cy span:first-child{border-radius:10px 0 0 10px}.cy span:last-child{border-radius:0 10px 10px 0;margin:0}.cy b{display:block;font-size:15px;color:var(--ink)}.cy .on{background:var(--renfo);color:#231803}.cy .on b{color:#231803}
.ts{display:grid;grid-template-columns:minmax(0,1fr) 116px;grid-gap:6px 14px;gap:6px 14px;padding:16px 0;border-bottom:1px solid var(--line);align-items:end}.ts .m{font-size:14px}.ts .stp,.ts>p{grid-column:1/-1}.sp{display:flex;align-items:flex-end;height:64px;padding-top:16px}.sp i{flex:1;background:var(--run);margin-right:5px;border-radius:4px 4px 0 0;position:relative;font-style:normal}.sp i.on{background:var(--hot)}.sp i.no{background:var(--rock)}.sp span{position:absolute;top:-19px;left:-6px;right:-6px;text-align:center;font-size:13px;font-weight:700}
.lo div{display:grid;grid-template-columns:44px minmax(0,1fr) auto 32px;grid-gap:10px;gap:10px;align-items:center;padding:10px 0;border-bottom:1px solid var(--line);font-size:15px}.lo i{font-style:normal;font-weight:800;height:32px;border-radius:8px;display:flex;align-items:center;justify-content:center}.pn{color:var(--bloc);font-weight:600;font-size:14px}
.gv{margin:14px 0 8px}.zo div{display:grid;grid-template-columns:112px minmax(0,1fr);margin-bottom:4px;border-radius:10px;overflow:hidden;background:var(--soft)}.zo b,.zo span{padding:10px 12px;font-size:15px;line-height:1.35}.zo .a b{background:var(--run);color:#fff}.zo .b b{background:var(--renfo);color:#231803}.zo .c b{background:var(--bloc);color:#fff}
.st{list-style:none;padding:0;margin:12px 0 0}.st li{position:relative;padding:0 0 16px 26px;border-left:3px solid var(--rock);margin-left:8px;line-height:1.35}.st li:last-child{border-color:transparent}.st li:before{content:"";position:absolute;left:-9px;top:3px;width:15px;height:15px;border-radius:50%;background:var(--run)}.st b{display:block}.st span{color:var(--mut)}
.p3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-gap:10px;gap:10px}.p3 figure{margin:0;text-align:center;font-size:14px;font-weight:600;line-height:1.25}.p3 svg{display:block;width:100%;margin-bottom:6px}
.pf.p3{display:flex}.ra>div{display:grid;grid-template-columns:34px minmax(0,1fr);grid-gap:16px;gap:16px}.ra i{display:block;border-radius:0}.ra p{line-height:1.4;padding-top:2px}.sa{background:var(--veg)}.sb{background:var(--renfo)}.sc{background:var(--bloc)}.sd{background:var(--sh)}"""
css=css.replace(".p3{height:88%",".pf .p3{height:88%").replace(".p3{display:grid;grid",".pp{display:grid;grid").replace(".p3 figure",".pp figure").replace(".p3 svg",".pp svg").replace(".pf.p3{display:flex}","")
h=h.replace("@@CSS@@",css)
open('shell7.html','w').write(h)
q=open('plan7.js').read().replace('<div class="p3">','<div class="pp">');open('plan7.js','w').write(q)
b=open('b3.py').read().replace("'shell.html'","'shell7.html'").replace("'draw.js'","'draw7.js'").replace("'plan2.js'","'plan7.js'")
open('b8.py','w').write(b)
