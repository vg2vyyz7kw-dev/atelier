/* ---- plan ---- */
const S=(c,sh,t,m,li,ex,n)=>({k:ex||(c==='calm'?'repos':c),c,sh,b:t,t:m&&!/\d (h|min)/.test(t)?t+', '+hm(m):t,m,li,ex,n});
const eRun=()=>S('calm','Étir.','Étirements jambes',8,['Au calme. Respire, ne force pas.'],'etirR');
const eBloc=()=>S('calm','Étir.','Étirements dos et hanches',7,['Des hanches souples te collent au mur en dévers.'],'etirB');
const eSoir=()=>S('calm','Étir.','Étirements du soir',7,['Juste avant de dormir, lumière basse, téléphone loin.'],'etirS');
const QM=[0,50,45,50,45,55,55,60,50,60,60,50,50,50,40,25];
const QUAL=[0,['Footing facile',['Tu dois pouvoir parler en phrases complètes.']],['Côtes',['15 min faciles','6 × 1 min en côte, descente en trottinant','10 min faciles']],['Côtes',['15 min faciles','8 × 1 min en côte, descente en trottinant','10 min faciles']],['Footing facile',['Semaine allégée : tranquille.']],['Allure soutenue',['15 min faciles','3 × 8 min soutenues, 2 min de trot entre chaque','10 min faciles']],['Côtes',['15 min faciles','10 × 1 min en côte, descente en trottinant','10 min faciles']],['Allure soutenue',['15 min faciles','3 × 10 min soutenues, 2 min de trot','10 min faciles']],['Footing facile',['Semaine allégée : tranquille.']],['Allure soutenue',['12 min faciles','4 × 8 min soutenues, 2 min de trot','10 min faciles']],['Allure soutenue',['15 min faciles','3 × 10 min soutenues, 2 min de trot','10 min faciles']],['Footing facile',['Semaine allégée : tranquille.']],['Footing facile',['Garde des jambes pour samedi.']],['Allure soutenue',['12 min faciles','3 × 8 min soutenues, 2 min de trot','8 min faciles']],['Allure soutenue',['12 min faciles','2 × 8 min soutenues, 2 min de trot','8 min faciles']],['Footing réveil',['20 min faciles','4 accélérations de 15 s, sans forcer']]];
const TH=[0,0,30,35,30,40,45,45,30,45,45,30,40,35,25,0];
const DRILL=['Tension : sur 3 blocs, marque 2 s d’arrêt à chaque prise avant de repartir','Bras : garde les bras tendus entre deux mouvements, pousse avec les jambes','Hanches : sur 3 blocs, tourne un genou vers l’intérieur (lolotte) pour coller la hanche au mur','Crochets : place un talon ou une pointe de pied sur chaque bloc où c’est possible'];

/* ---- repas : [plat, protéines en g environ] ---- */
const FO={
repos:[1,'Jour calme',['Féculents : petite part. C’est ici que se crée le petit déficit.','Protéines : autant que les autres jours.','Légumes à volonté.']],
bloc:[2,'Jour de bloc',['Un vrai repas à midi, une collation vers 16 h avec glucides et protéines.','Protéines et féculents dans les 2 h après la séance.']],
run:[2,'Jour de course',['Avant une séance intense : mange un peu, même si tu sautes le petit-déjeuner.','Les féculents surtout au repas qui suit.']],
veille:[3,'Veille de sortie longue',['Grosse part de féculents le soir.','Peu de fibres au dîner : garde les légumineuses pour un autre jour.','Bois régulièrement.']],
longue:[3,'Sortie longue',['Petit-déjeuner obligatoire, 2 h avant.','Pendant : 60 g de glucides par heure dès 30 min, avec du sel.','Après : protéines et féculents dans l’heure.','Aucune restriction aujourd’hui.']],
affut:[3,'Tu remplis les réserves',['Féculents à chaque repas, peu de fibres.','Rien de nouveau dans l’assiette. Aucun déficit.']],
race:[3,'Jour de course',['Le petit-déjeuner testé à l’entraînement, 2 à 3 h avant.','60 g de glucides par heure et du salé, dès la première demi-heure.','Entre deux gros ravitos il y a environ 25 km : porte ta nourriture.']]};
const food=i=>FO[P[i].f];
const fists=n=>[1,2,3].map(k=>`<i class="fi${k<=n?' y':''}"></i>`).join('');

const TW=[2,6,10,14];
const plan=(i,E)=>{
 const w=Math.floor(i/7)+1,d=i%7,L=EASY.includes(w),light=L||w>12,n=w===1||light?2:3,lg=E[w-1],s=[];let f='repos',note='';
 const dev=()=>S('bloc','Bloc','Bloc en dévers',light?70:90,['Échauffement 15 min : mobilité puis blocs faciles',(light?'4':'6')+' blocs en dévers, un niveau sous ton maximum, 3 essais chacun, 3 min de repos',DRILL[(w-1)%4],'Arrête avant d’être cuit']);
 const tir=(k,t)=>S('renfo','Renfo',t,n===3?20:15,['À la salle, juste après le bloc. 1 min 30 à 2 min de repos entre les séries.'].concat(k==='tirB'?['Rowing et pull-over : au sol, chez toi si tu préfères.']:[]),k,n);
 const jam=()=>S('renfo','Renfo','Jambes, séance forte',n===3?35:25,['Idéalement à 3 h ou plus du footing. Sinon, fais le renfo juste avant.','2 min de repos entre les séries dures. Arrête quand il te reste 1 ou 2 répétitions propres.','La charge compte plus que le nombre : élastique plus dur et sac à dos chargé (bouteilles d’eau), jusqu’à ce que les 2 dernières répétitions soient dures.','Gêne au genou qui dépasse 3 sur 10 : arrête l’exercice.'],'jambes',n);
 const tst=()=>S('renfo','Tests','Tests de force',15,['À la place du renfo dévers, bien échauffé.','Un seul essai propre par test. Arrête avant de te crisper.'],'tests',1);
 const abA=()=>S('renfo','Abdos','Abdos et gainage A',n===3?15:10,['30 s de repos entre les séries. Le bas du dos ne creuse jamais.'],'abA',n);
 const abB=()=>S('renfo','Abdos','Abdos et gainage B',10,['En circuit : enchaîne les 3 exercices, puis 45 s de repos.','Ou à la place : la vidéo abdos de 10 min d’Emil Abrahamsson, au niveau que tu veux.'],'abB',n);
 if(w===15){
  if(d===0)s.push(S('run','Course','Footing facile',30,['Très tranquille.']),eRun());
  if(d===1)s.push(S('bloc','Bloc','Bloc très léger',45,['Uniquement des blocs faciles. Pas de saut, pas d’essai maximal.']),eBloc());
  if(d===2)s.push(S('run','Course',QUAL[15][0],25,QUAL[15][1]),eRun());
  if(d===3)s.push(S('calm','Repos','Repos',0,['Prépare ton sac : chaussures déjà rodées, frontale, veste, ravitos testés.']));
  if(d===4)s.push(S('calm','Repos','Repos et trajet',0,['Marche 15 min pour te dégourdir','Récupère ton dossard','Dîner tôt, coucher tôt']));
  if(d===5)s.push(S('run','100 km','100 km d’Oléron',0,['Départ annoncé à 5 h 30 : vérifie l’horaire auprès de l’organisateur','Pars plus lentement que ce que tu voudrais','Marche 5 min toutes les 25 à 30 min, et dans tout le sable mou','Le plus dur vient après 35 à 50 km : garde de l’énergie','Change de chaussettes à la base de vie du km 48','Mange dès la première demi-heure']));
  if(d===6)s.push(S('calm','Repos','Repos',0,['Marche tranquille. Pas de course ni de bloc cette semaine.']));
  return{w,s,f:d===5?'race':d===6?'repos':d>1?'affut':d===1?'bloc':'run'}}
 if(w===1&&d<5){
  if(d===0){s.push(S('bloc','Bloc','Bloc',120,['Séance faite.']));f='bloc'}
  if(d===1){s.push(S('calm','Repos','Récupération',0,['Pas de bloc, pas de course, pas de renfo','Marche ou vélo tranquille, 30 à 45 min, si tu en as envie','Vise 8 h de sommeil']),eRun(),eSoir());note='Dimanche tu as fait 11 km, pilates et abdos, puis 2 h de bloc lundi. Tes muscles se renforcent maintenant, au repos.'}
  if(d===2){s.push(S('run','Course',QUAL[1][0],50,QUAL[1][1]),jam());f='run'}
  if(d===3){s.push(dev(),tir('tirA','Force dévers A'),abA());f='bloc';note='Veille de Noël : si la salle est fermée, garde seulement le tirage et les abdos.'}
  if(d===4){s.push(S('calm','Repos','Repos',0,['Profite de Noël.']),eRun(),eSoir());f='veille';note='Noël : mange ce qui te fait plaisir, le menu est là si tu cherches une idée. La sortie longue est demain.'}
  return{w,s,f,note}}
 if(d===0){s.push(S('run','Course','Footing facile',L||w===14?30:w>4?50:45,['Allure où tu peux parler.']),jam());f='run'}
 if(d===1){if(w===14)s.push(S('bloc','Bloc','Bloc léger',60,['Blocs faciles et techniques. Aucun essai maximal.']),eBloc());else s.push(dev(),TW.includes(w)?tst():tir('tirA','Force dévers A'));if(w===14)s.splice(1,0,tst());f='bloc'}
 if(d===2){s.push(S('run','Course',QUAL[w][0],QM[w],QUAL[w][1]));if(!light)s.push(S('renfo','Renfo','Jambes, séance courte',12,['2 séries. Les bonds d’abord, tant que tu es frais.'],'jamB',2));s.push(abA());f='run'}
 if(d===3){s.push(S('bloc','Bloc','Bloc technique',light?50:60,['Échauffement 15 min','10 blocs faciles à moyens, dont 4 en dévers facile','Consigne : pieds silencieux, bras tendus, un crochet de talon dès que possible']));if(w>1)s.unshift(S('run','Course','Petit footing',TH[w],['Le matin, le midi ou en rentrant du travail. Très facile.','C’est lui qui fait monter ton volume sans te fatiguer.']));s.push(w===14?eBloc():tir('tirB','Force dévers B'));f='bloc'}
 if(d===4){s.push(S('calm','Repos','Repos',0,['Vrai jour off : c’est lui qui rend la sortie longue utile.']),eRun(),eSoir());f='veille'}
 if(d===5){const li=['Allure 5 min 45 à 6 min 15 par km, facile du début à la fin'];if(w>=5){li[0]='Allure de course : 6 min 30 à 7 min par km, plus lente que tes sorties actuelles';li.push('Alterne 25 min de course et 5 min de marche, comme le jour J')}if(w===6||w===9||w===12)li.push('Objectif sable : va à Fontainebleau (Trois Pignons), cherche les chemins de sable, marche quand ça enfonce');else li.push('Chemins souples et plats si possible');if(w>=7)li.push('Avec le sac, les chaussures et les ravitos de la course');s.push(S('run',hm(lg).replace(' h ','h').replace(' h','h'),'Sortie longue',lg,li));f='longue';if(w===12)note='La plus longue du plan. Ensuite, tu récupères jusqu’à la course.'}
 if(d===6){if(SUN[w]){s.push(S('run','Course','Course sur jambes fatiguées',SUN[w],['Lendemain de longue : très lentement. Remplace le bloc cette semaine.','Douleur (pas simple fatigue) : remplace par de la marche.']));f='run'}else{s.push(S('bloc','Bloc','Bloc facile',60,['Plaisir et mouvement, loin de ton maximum','Ou 30 min de nage si les jambes sont lourdes']));f='bloc'}if(w!==14)s.push(abB());s.push(SUN[w]?eRun():eBloc())}
 if(L&&d===0)note='Semaine allégée : tu fais moins, exprès. C’est là que tu progresses.';
 if((w===13||w===14)&&d===0)note='Affûtage : le volume baisse pour arriver frais. Pas de séance de rattrapage.';
 return{w,s,f,note}};
/* ---- suivi : ce que tu coches fait bouger le plan ----
   ST.j[i] = {m:'ok'|'fatigue'|'douleur', k:'y'|'n', o:jour du plan placé ici}   ST.lv = {semaine: 1 ou 0.8} */
const ST={j:{},lv:{},nv:{},te:{}};
const lo=(i,k)=>(sj(i).lo||{})[k];
const sj=i=>ST.j[i]||{};
const org=i=>{const o=sj(i).o;return o>=0&&o<N&&Math.floor(o/7)===Math.floor(i/7)?o:i};
const kOf=i=>sj(i).k||(i===0?'y':'');
const lvl=w=>{let f=1;for(let q=1;q<=w;q++)if(ST.lv[q])f=ST.lv[q];return f};
const r5=x=>Math.max(5,Math.round(x/5)*5);
const redo=(s,m)=>Object.assign(s,{m,t:s.b+', '+hm(m)});
const longs=()=>{const E=[],real=[];LONG.forEach((lg,k)=>{if(!lg){E.push(0);return}
 const last=Math.max(...[120].concat(real).slice(k?-4:0)),cap2=Math.floor(Math.max(last,90)*1.12/5)*5;let m=Math.min(lvl(k+1)<1?r5(lg*.8):lg,cap2);
 const base=k*7+5;let at=base;for(let q=k*7;q<k*7+7;q++)if(org(q)===base)at=q;
 E.push(m);real.push(lo(at,'run')?lo(at,'run').d:kOf(at)==='n'?0:sj(at).m==='douleur'?0:sj(at).m==='fatigue'?r5(m*.6):m)});return E};
const build=(i,E)=>{const o=org(i),p=plan(o,E),mood=sj(i).m,race=p.f==='race';p.lg=o%7===5&&p.w<15;p.o=o;
 if(lvl(p.w)<1&&!race&&p.w<15)p.s.forEach(s=>{if((s.c==='run'||s.c==='bloc')&&s.m&&!p.lg){redo(s,r5(s.m*.8));s.li=s.li.concat(['Charge allégée : enlève une ou deux répétitions, ou un ou deux blocs.'])}});
 if(race)return p;
 if(mood==='fatigue'){p.s=p.s.filter(s=>s.c!=='renfo');p.s.forEach(s=>{if(s.c==='run'&&s.m){if(p.lg){redo(s,r5(s.m*.6));s.li=['Raccourcie de 40 %. Très facile, marche quand tu veux.','Mange et bois comme prévu.']}else{s.b='Footing facile';redo(s,Math.min(30,s.m));s.li=['Très tranquille, ou marche 30 min.']}}if(s.c==='bloc'&&s.m){s.b='Bloc facile';redo(s,Math.min(60,s.m));s.li=['Loin de ton maximum. Rentre dès que tu sens que ça tire.']}});p.note='Jour allégé parce que tu es fatigué : pas de renfo, tout en facile. Couche-toi 30 min plus tôt.'}
 if(mood==='douleur'){p.s=[S('calm','Repos','Repos adapté',0,['Pas de course, pas de saut, pas de bloc aujourd’hui.','Si ça ne fait pas mal : vélo doux, nage ou marche, 30 min.','Demain, reprends seulement si la marche et les escaliers sont sans douleur.','Tu boites, ça gonfle, ou ça dure plus d’une semaine : vois un kiné ou un médecin.'])];p.f='repos';p.note='Journée remplacée à cause de la douleur.'}
 return p};
let P=[],W=[],E=[];
const sum=(a,c)=>a.reduce((t,p)=>t+p.s.filter(s=>s.c===c).reduce((u,s)=>u+s.m,0),0);
const load=a=>{const r={run:sum(a,'run'),bloc:sum(a,'bloc'),renfo:sum(a,'renfo'),calm:sum(a,'calm')};r.tot=r.run+r.bloc+r.renfo+r.calm;return r};
const rebuild=()=>{E=longs();P=[...Array(N)].map((_,i)=>build(i,E));W=LONG.map((_,k)=>{const a=P.slice(k*7,k*7+7),r=load(a);r.lg=a.reduce((t,p)=>t+(p.lg?sum([p],'run'):0),0);r.km=Math.round((r.run-r.lg)/6+r.lg/(k<4?6:7.2));r.ok=a.reduce((t,p,q)=>t+p.s.reduce((u,s)=>u+(lo(k*7+q,s.k)?lo(k*7+q,s.k).d:kOf(k*7+q)==='y'?s.m:0),0),0);return r})};
rebuild();
const MX=770;

/* ---- vues ---- */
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
const zz=i=>{const f=P[i].f,m=sj(i).m,w=P[i].w;const o=m==='fatigue'||m==='douleur'?['9 h au lit','Couche-toi 30 à 60 min plus tôt. Sieste de moins de 30 min possible entre 13 h et 16 h.']:f==='race'?['Repose-toi','Après 100 km, la nuit est souvent agitée. La suivante sera la bonne.']:w===15&&i%7<5?['9 h au lit','Fais des réserves cette semaine. La nuit avant la course sera courte, c’est normal.']:f==='veille'?['8 à 9 h','La sortie longue est demain : étirements du soir, puis au lit tôt.']:f==='longue'?['9 h au lit','C’est cette nuit que ton corps encaisse la sortie longue.']:f==='bloc'?['8 h','Finis de grimper avant 20 h si possible, puis douche, dîner, lumière basse.']:f==='run'?['8 h','Dernier café avant midi, téléphone hors de la chambre.']:['8 h','Garde la même heure de lever, week-end compris.'];return`<section class="blk"><h3>Ce soir : dormir</h3><p style="margin-top:8px"><b>${o[0]}.</b> ${o[1]}</p><button class="lnk" data-goto="zzz">Tous les conseils sommeil</button></section>`};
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
const A=(u,t)=>`<a href="${u}">${t}</a>`;
const GU=[
['risk','Ce qui peut faire rater ce plan',[
['Trop de choses en même temps','Trois séances de bloc, quatre ou cinq courses et du renfo : c’est beaucoup. La fatigue est le premier risque, avant le manque de kilomètres.'],
['La sortie longue qui grimpe trop vite','Chez 5 200 coureurs, une sortie dépassant de plus de 10 % la plus longue des 30 derniers jours augmentait les blessures. J’ai lissé la progression : la plus longue fait 4 h 10 au lieu de 5 h, avec quatre week-ends de deux courses de suite. '+A('https://pmc.ncbi.nlm.nih.gov/articles/PMC12421110','Étude')],
['Perdre du poids en pleine charge','Léger déficit jusqu’à fin janvier seulement. À partir de la semaine 7, mange à ta faim : la récupération passe avant la balance.'],
['Le sable','Les coureurs d’Oléron parlent tous du sable mou. Trois sorties longues sont prévues sur sol sableux.'],
['Attendre trop des étirements','Ils détendent et assouplissent, mais ne réduisent pas les blessures dans les études. '+A('https://pubmed.ncbi.nlm.nih.gov/24100287/','Étude')],
['Attendre trop du renfo','Il aide à courir plus économique. Pour les blessures, les résultats sont bons tous sports confondus, mais pas démontrés chez les coureurs d’endurance. '+A('https://pmc.ncbi.nlm.nih.gov/articles/PMC11127851/','Étude')]]],
['tri','Fatigue et douleur : que faire',[
['À garder','Le sommeil, le repos du vendredi, la sortie longue (raccourcie si besoin).'],
['Arrête et repose-toi 2 ou 3 jours','Si une douleur te fait boiter, si elle augmente en courant, ou si tu dors mal et te traînes 3 jours de suite. Si ça ne passe pas en une semaine, vois un kiné ou un médecin.']]],
['eat','Manger : les grandes lignes',[
['Protéines à chaque prise','Environ 125 g par jour, soit 3 prises de 35 à 45 g sans petit-déjeuner. Œufs, laitages, tofu, tempeh, seitan, légumineuses.'],
['Féculents selon la séance','1 poing par repas jour calme, 2 jour de sport, 3 la veille et le jour de la longue.'],
['Légumes et fruits à chaque repas','Moins de fibres la veille au soir et le matin des longues.'],
['Végétarien : fer et B12','Légumineuses avec une source de vitamine C, café et thé loin des repas. Fais doser ferritine et B12, et parle d’un complément de B12 avec ton médecin.'],
['Poids','Pas plus de 0,3 à 0,5 kg par semaine.']]],
['zzz','Mieux dormir',[
['Vise 8 h, et 9 h au lit les grosses semaines','Les experts parlent de 7 à 9 h pour un adulte, souvent plus pour un sportif. '+A('https://pubmed.ncbi.nlm.nih.gov/33144349/','Consensus 2021')],
['Même heure de lever','Week-end compris, à 30 min près. C’est le levier le plus simple.'],
['Finis de grimper tôt','Les séances entre 18 h et 21 h retardent le sommeil. Vise une fin avant 20 h, puis douche, dîner, lumière basse.'],
['Dernier café avant midi','La caféine reste active longtemps.'],
['Chambre fraîche, noire, silencieuse','17 à 22 °C. Téléphone hors de la chambre.'],
['Rituel de 15 min','Étirements du soir, puis respiration lente : inspire 4 s, souffle 6 s, pendant 5 min.'],
['Pas endormi après 20 à 30 min ?','Lève-toi, lis quelque chose de calme, recouche-toi quand le sommeil vient.'],
['Sieste','Moins de 30 min, entre 13 h et 16 h. À éviter si tu t’endors mal le soir.'],
['Semaine de la course','Dors plus les 7 nuits d’avant. La nuit de la veille sera courte, c’est normal.']]],
['grimp','Grimper en dévers',[]],
['eff','À quel effort courir',[['La règle simple','Quatre sorties sur cinq en vert. Si tu hésites, ralentis : la séance facile sert à préparer la dure.']]],
['oler','Ce que racontent les coureurs d’Oléron',[
['Ça durcit après 35 à 50 km','Chemins sableux, dunes, puis chaleur. Presque tous conseillent de partir plus lentement. '+A('https://jean-mimi-aventure.over-blog.fr/2026/04/ultra-trail-de-l-ile-d-oleron_100km_4-avril-2026.html','Récit 2026')],
['Des temps réels','12 h 15, 12 h 26, 13 h 49 et 14 h 40 dans les récits lus.'],
['Fin très roulante','Le dernier quart se court surtout sur route : garde des jambes et des chaussures confortables.'],
['Barrières 2026','14 h au km 48 et 18 h au km 75, pour un départ à 5 h 30. Vise le km 48 vers midi. '+A('https://www.rrunningathletisme.com/evenements/2026/04/04/ultra-trail-doleron-2409532','Détail')],
['Ravitos 2026','Liquide tous les 12 km, solide tous les 25 km. Teste ton sac avec 1 L d’eau et ta nourriture.'],
['À préparer','Frontale, guêtres légères contre le sable, chaussettes de rechange, anti-frottement. Vérifie le règlement 2027.']]],
['why','Pourquoi ces exercices',[
['Le volume passe avant l’allure','Sur 100 km, les kilomètres par semaine comptent plus que la vitesse d’entraînement. '+A('https://www.dovepress.com/effects-of-training-and-anthropometric-factors-on-marathon-and-100-km--peer-reviewed-fulltext-article-OAJSM','Étude')],
['Renfo dur et bonds','Charges lourdes et sauts améliorent l’économie de course. Les charges moyennes et l’isométrie seules, non. '+A('https://pmc.ncbi.nlm.nih.gov/articles/PMC11052887','Étude')],
['Pourquoi pas 100 % au sol','Squat bulgare, mollets et descente de marche restent debout : au sol, on ne charge pas assez cuisses et mollets.'],
['Le gainage du grimpeur, aussi sur le mur','Testé 2 fois par semaine pendant 10 semaines chez 19 grimpeurs. '+A('https://pmc.ncbi.nlm.nih.gov/articles/PMC6179192','Étude')],
['Renfo loin de la course','Les gains d’explosivité baissent quand tout est dans la même séance. '+A('https://link.springer.com/article/10.1007/s40279-021-01587-7','Étude')]]]];

/* visuels du guide */
const zones=o=>`<div class="zo">${o.map(x=>`<div class="${x[0]}"><b>${x[1]}</b><span>${x[2]}</span></div>`).join('')}</div>`;
const steps=o=>`<ol class="st">${o.map(x=>`<li><b>${x[0]}</b><span>${x[1]}</span></li>`).join('')}</ol>`;
const GV={
tri:()=>`<p><b>Douleur pendant l’effort, de 0 à 10</b></p>`+zones([['a','0 à 2','Continue. Elle ne doit pas augmenter.'],['b','3 à 4','Raccourcis, plus de sauts ni de descentes.'],['c','5 et plus','Arrête la séance.']])+`<p class="m">Et le lendemain matin, elle ne doit pas être pire que la veille.</p><p style="margin-top:18px"><b>Fatigué : enlève dans cet ordre</b></p>`+steps([['Jambes, rappel','le mercredi'],['Abdos B et bloc du dimanche','remplace par de la marche'],['Séance intense du mercredi','devient un footing facile'],['Bloc technique du jeudi','en dernier']]),
eat:()=>`<div class="pp">${[[1,'Jour calme'],[2,'Jour de sport'],[3,'Veille et jour de longue']].map(x=>`<figure>${plate(x[0],1)}<figcaption>${x[1]}</figcaption></figure>`).join('')}</div><p class="lg" style="margin-top:12px"><span class="tag" style="background:var(--veg);color:#fff">Légumes</span> <span class="tag renfo">Féculents</span> <span class="tag bloc">Protéines</span></p>`,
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
