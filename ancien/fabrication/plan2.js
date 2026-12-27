/* ---- plan ---- */
const S=(c,sh,t,m,li,ex,n)=>({c,sh,b:t,t:m&&!/\d (h|min)/.test(t)?t+', '+hm(m):t,m,li,ex,n});
const eRun=()=>S('calm','Étir.','Étirements jambes',8,['Au calme. Respire, ne force pas.'],'etirR');
const eBloc=()=>S('calm','Étir.','Étirements dos et hanches',7,['Des hanches souples te collent au mur en dévers.'],'etirB');
const eSoir=()=>S('calm','Étir.','Étirements du soir',7,['Juste avant de dormir, lumière basse, téléphone loin.'],'etirS');
const QM=[0,50,45,50,45,55,55,60,50,60,60,50,50,50,40,25];
const QUAL=[0,['Footing facile',['Tu dois pouvoir parler en phrases complètes.']],['Côtes',['15 min faciles','6 × 1 min en côte, descente en trottinant','10 min faciles']],['Côtes',['15 min faciles','8 × 1 min en côte, descente en trottinant','10 min faciles']],['Footing facile',['Semaine allégée : tranquille.']],['Allure soutenue',['15 min faciles','3 × 8 min soutenues, 2 min de trot entre chaque','10 min faciles']],['Côtes',['15 min faciles','10 × 1 min en côte, descente en trottinant','10 min faciles']],['Allure soutenue',['15 min faciles','3 × 10 min soutenues, 2 min de trot','10 min faciles']],['Footing facile',['Semaine allégée : tranquille.']],['Allure soutenue',['12 min faciles','4 × 8 min soutenues, 2 min de trot','10 min faciles']],['Allure soutenue',['15 min faciles','3 × 10 min soutenues, 2 min de trot','10 min faciles']],['Footing facile',['Semaine allégée : tranquille.']],['Footing facile',['Garde des jambes pour samedi.']],['Allure soutenue',['12 min faciles','3 × 8 min soutenues, 2 min de trot','8 min faciles']],['Allure soutenue',['12 min faciles','2 × 8 min soutenues, 2 min de trot','8 min faciles']],['Footing réveil',['20 min faciles','4 accélérations de 15 s, sans forcer']]];
const TH=[0,0,30,35,30,40,45,45,30,45,45,30,40,35,25,0];
const DRILL=['Tension : sur 3 blocs, marque 2 s d’arrêt à chaque prise avant de repartir','Pieds : à chaque fois qu’un pied coupe, repose-le sans élan, ventre serré','Hanches : sur 3 blocs, tourne un genou vers l’intérieur (lolotte) pour coller la hanche au mur','Crochets : place un talon ou une pointe de pied sur chaque bloc où c’est possible'];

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

const plan=(i,E)=>{
 const w=Math.floor(i/7)+1,d=i%7,L=EASY.includes(w),light=L||w>12,n=w===1||light?2:3,lg=E[w-1],s=[];let f='repos',note='';
 const dev=()=>S('bloc','Bloc','Bloc en dévers',light?70:90,['Échauffement 15 min : mobilité puis blocs faciles',(light?'4':'6')+' blocs en dévers, un niveau sous ton maximum, 3 essais chacun, 3 min de repos',DRILL[(w-1)%4],'Arrête avant d’être cuit']);
 const tir=(k,t)=>S('renfo','Renfo',t,n===3?20:15,['À la salle, juste après le bloc. 1 min 30 à 2 min de repos entre les séries.'].concat(k==='tirB'?['Rowing et pull-over : au sol, chez toi si tu préfères.']:[]),k,n);
 const jam=()=>S('renfo','Renfo','Jambes, séance forte',n===3?35:25,['Idéalement à 3 h ou plus du footing. Sinon, fais le renfo juste avant.','2 min de repos entre les séries dures. Arrête quand il te reste 1 ou 2 répétitions propres.','La charge compte plus que le nombre : élastique plus dur et sac à dos chargé (bouteilles d’eau), jusqu’à ce que les 2 dernières répétitions soient dures.','Gêne au genou qui dépasse 3 sur 10 : arrête l’exercice.'],'jambes',n);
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
 if(d===1){if(w===14)s.push(S('bloc','Bloc','Bloc léger',60,['Blocs faciles et techniques. Aucun essai maximal.']),eBloc());else s.push(dev(),tir('tirA','Force dévers A'));f='bloc'}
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
const ST={j:{},lv:{}};
const sj=i=>ST.j[i]||{};
const org=i=>{const o=sj(i).o;return o>=0&&o<N&&Math.floor(o/7)===Math.floor(i/7)?o:i};
const kOf=i=>sj(i).k||(i===0?'y':'');
const lvl=w=>{let f=1;for(let q=1;q<=w;q++)if(ST.lv[q])f=ST.lv[q];return f};
const r5=x=>Math.max(5,Math.round(x/5)*5);
const redo=(s,m)=>Object.assign(s,{m,t:s.b+', '+hm(m)});
const longs=()=>{const E=[],real=[];LONG.forEach((lg,k)=>{if(!lg){E.push(0);return}
 const last=Math.max(...[120].concat(real).slice(k?-4:0)),cap2=Math.floor(Math.max(last,90)*1.12/5)*5;let m=Math.min(lvl(k+1)<1?r5(lg*.8):lg,cap2);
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

/* ---- vues ---- */
const $=i=>document.getElementById(i);let cur=clamp(today+(nowD.getHours()>=20?1:0)),v='jour',mo=day(cur).getMonth();
const phase=w=>w===15?'semaine de course':w>12?'affûtage':EASY.includes(w)?'semaine allégée':w<5?'base':w===12?'pic':'spécifique';
const rel=i=>i===today?'Aujourd’hui':i===today+1?'Demain':i===today-1?'Hier':'';
const NM={run:'Course',bloc:'Bloc',renfo:'Renfo et abdos',calm:'Étirements'};
const go=(a,b)=>`<div class="go"><button data-s="-1" aria-label="Précédent">‹</button><div><h2>${a}</h2><p class="m">${b}</p></div><button data-s="1" aria-label="Suivant">›</button></div>`;
const stack=(x,mx)=>`<span class="stk">${['run','bloc','renfo','calm'].map(c=>x[c]?`<i class="${c}" style="width:${x[c]/mx*100}%"></i>`:'').join('')}</span>`;
const dayV=i=>load([P[i]]);
const tots=w=>{const x=W[w-1],b=Math.max(x.run,x.bloc);return`<div class="tot"><p><b>${hm(x.tot)}</b> de sport prévues${w===15?', plus les 100 km':''}</p>${x.ok?`<p class="m">Déjà fait : <b style="color:var(--ink)">${hm(x.ok)}</b></p>`:''}${['run','bloc','renfo','calm'].map(c=>`<div><span>${NM[c]}</span><span class="stk"><i class="${c}" style="width:${x[c]/b*100}%"></i></span><b>${hm(x[c])}</b></div>`).join('')}<p class="m">Course : environ ${x.km} km${w===15?' avant la course':', dont la sortie longue de '+hm(x.lg)}.</p></div>`};
const zz=i=>{const f=P[i].f,m=sj(i).m,w=P[i].w;const o=m==='fatigue'||m==='douleur'?['9 h au lit','Couche-toi 30 à 60 min plus tôt. Sieste de moins de 30 min possible entre 13 h et 16 h.']:f==='race'?['Repose-toi','Après 100 km, la nuit est souvent agitée. La suivante sera la bonne.']:w===15&&i%7<5?['9 h au lit','Fais des réserves cette semaine. La nuit avant la course sera courte, c’est normal.']:f==='veille'?['8 à 9 h','La sortie longue est demain : étirements du soir, puis au lit tôt.']:f==='longue'?['9 h au lit','C’est cette nuit que ton corps encaisse la sortie longue.']:f==='bloc'?['8 h','Finis de grimper avant 20 h si possible, puis douche, dîner, lumière basse.']:f==='run'?['8 h','Dernier café avant midi, téléphone hors de la chambre.']:['8 h','Garde la même heure de lever, week-end compris.'];return`<section class="blk"><h3>Ce soir : dormir</h3><p style="margin-top:8px"><b>${o[0]}.</b> ${o[1]}</p><button class="lnk" data-goto="zzz">Tous les conseils sommeil</button></section>`};
const meal=i=>{const o=food(i);return`<section class="blk food"><h3>À manger</h3><p class="fst">${o[1]}. Féculents par repas <span>${fists(o[0])}</span> <b>${o[0]} poing${o[0]>1?'s':''}</b></p><ul>${o[2].map(x=>`<li>${x}</li>`).join('')}</ul></section>`};
const seg=(n,on,o)=>`<div class="seg" role="group">${o.map(q=>`<button data-set="${n}" data-val="${q[0]}" aria-pressed="${on===q[0]}">${q[1]}</button>`).join('')}</div>`;
const tired=()=>{let n=0;for(let q=today-3;q<=today;q++)if(sj(q).m==='fatigue'||sj(q).m==='douleur')n++;return n>=3&&lvl(P[clamp(today)].w)===1};
const pilot=i=>{const p=P[i],r=p.f==='race';if(r)return'';const a=i>=today&&i<=today+1||sj(i).m,b=i<=today,c=i>=today&&i%7<6&&p.w<15&&!kOf(i);
 return a||b||c?`<section class="pil">${a?`<p><b>Tu te sens comment ?</b></p>${seg('m',sj(i).m,[['ok','En forme'],['fatigue','Fatigué'],['douleur','Douleur']])}`:''}${b?`<p><b>Séance du jour</b></p>${seg('k',kOf(i),[['y','Fait'],['n','Pas fait']])}`:''}${c?`<button class="lnk" data-swap="${i}">Échanger avec ${i===today?'demain':'le lendemain'}</button>`:''}${tired()?`<p class="al">Trois jours de fatigue ou de douleur sur quatre. <button class="lnk" data-set="lv" data-val="0.8">Passer en charge allégée</button></p>`:''}<p class="m" id="sync">${SY}</p></section>`:''};
let SY='';
const GR=[['jambes','Jambes fortes','Le lundi. Peu de répétitions, mais dures.'],['jamB','Jambes, rappel','Le mercredi. 2 séries, bonds en premier.'],['tirA','Dévers A','Le mardi à la salle, après le bloc.'],['tirB','Dévers B','Le jeudi à la salle, après le bloc.'],['abA','Abdos et gainage A','Le mercredi.'],['abB','Abdos et gainage B','Le dimanche, ou la vidéo de 10 min d’Emil Abrahamsson.'],['etirR','Étirements jambes','Après la course et le vendredi. En orange : là où ça doit tirer.'],['etirB','Étirements dos et hanches','Après la grimpe.'],['etirS','Étirements du soir','Le vendredi, et chaque soir où tu en as envie.']];
const A=(u,t)=>`<a href="${u}">${t}</a>`;
const GU=[
['risk','Ce qui peut faire rater ce plan',[
['Trop de choses en même temps','Trois séances de bloc, quatre ou cinq courses et du renfo : c’est beaucoup. La fatigue est le premier risque, avant le manque de kilomètres.'],
['La sortie longue qui grimpe trop vite','Chez 5 200 coureurs, une sortie dépassant de plus de 10 % la plus longue des 30 derniers jours augmentait les blessures. J’ai lissé la progression : la plus longue fait 4 h 10 au lieu de 5 h, avec quatre week-ends de deux courses de suite. '+A('https://pmc.ncbi.nlm.nih.gov/articles/PMC12421110','Étude')],
['Perdre du poids en pleine charge','Léger déficit jusqu’à fin janvier seulement. À partir de la semaine 7, mange à ta faim : la récupération passe avant la balance.'],
['Le sable','Les coureurs d’Oléron parlent tous du sable mou. Trois sorties longues sont prévues sur sol sableux.'],
['Attendre trop des étirements','Ils détendent et assouplissent, mais ne réduisent pas les blessures dans les études. '+A('https://pubmed.ncbi.nlm.nih.gov/24100287/','Étude')],
['Attendre trop du renfo','Il aide à courir plus économique. Pour les blessures, les résultats sont bons tous sports confondus, mais pas démontrés chez les coureurs d’endurance. '+A('https://pmc.ncbi.nlm.nih.gov/articles/PMC11127851/','Étude')]]],
['tri','Fatigué ? Enlève dans cet ordre',[
['1. Jambes, rappel','Le mercredi.'],['2. Abdos B et bloc du dimanche','Remplace par de la marche.'],['3. La séance intense du mercredi','Transforme-la en footing facile.'],['4. Le bloc technique du jeudi',''],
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
const V={
jour(){const p=P[cur],d=day(cur),r=rel(cur),x=dayV(cur);return go(cap(J[d.getDay()])+' '+d.getDate()+' '+M[d.getMonth()],(r?r+', ':'')+'semaine '+p.w+' sur 15, '+phase(p.w))+pilot(cur)+(p.note?`<p style="margin-bottom:14px;max-width:68ch">${p.note}</p>`:'')+(x.tot?`<p style="margin-bottom:14px"><b>${hm(x.tot)}</b> au total${x.tot>7?' : '+p.s.filter(s=>s.m).map(s=>s.t.toLowerCase()).join(' + '):''}</p>`:'')+p.s.map(s=>`<section class="blk"><span class="tag ${s.c}">${{run:'Course',bloc:'Bloc',renfo:'Renfo',calm:'Récup'}[s.c]}</span><h3>${s.t}</h3><ul>${s.li.map(l=>`<li>${l}</li>`).join('')}</ul>${s.ex?`<div class="ex">${SETS[s.ex].map(k=>card(k,s.n)).join('')}</div>`:''}</section>`).join('')+meal(cur)+zz(cur)},
sem(){const w=P[cur].w,a=(w-1)*7,A=day(a),B=day(a+6);return go('Semaine '+w,`${A.getDate()} ${M[A.getMonth()]} au ${B.getDate()} ${M[B.getMonth()]}, ${phase(w)}`)+tots(w)+'<div class="wk">'+[0,1,2,3,4,5,6].map(k=>{const i=a+k,p=P[i],d=day(i),x=dayV(i),o=food(i);return`<button data-d="${i}" class="${i===today?'now':''}"><span class="d">${J[d.getDay()].slice(0,3)}.<b>${d.getDate()}</b>${x.tot?hm(x.tot):''}${kOf(i)==='y'?'<em>fait</em>':kOf(i)==='n'?'<em class="no">pas fait</em>':''}</span><span>${x.tot?stack(x,300):''}${p.s.map(s=>`<span class="s"><span class="tag ${s.c}">${s.c==='run'?'Course':s.c==='calm'?'Récup':s.sh}</span>${s.t}</span>`).join('')}<span class="f m">Féculents ${fists(o[0])} ${o[1].toLowerCase()}</span></span></button>`}).join('')+'</div><p class="leg m">Vélo pour aller au travail : non compté ici. Place-le le mardi ou le jeudi, tranquille.</p>'},
vol(){return`<h2>Ton volume, semaine par semaine</h2><p class="m" style="margin:6px 0 12px">Tu montes par paliers, avec une semaine allégée pour récupérer, puis tu baisses avant la course. Touche une semaine pour l’ouvrir.</p><section class="pil"><p><b>Charge à partir de cette semaine</b></p>${seg('lv',String(lvl(P[clamp(today)].w)),[['1','Normale'],['0.8','Allégée, −20 %']])}<p class="m">Si tu rates ou raccourcis plusieurs sorties longues, les suivantes baissent toutes seules, pour ne pas dépasser d’environ 10 % la plus longue du mois.</p>${Math.max(...E)<180?'<p class="al">Ta plus longue sortie prévue fait moins de 3 h : les 100 km deviennent risqués. Parles-en avec Claude pour revoir l’objectif.</p>':''}</section><p class="lg">${['run','bloc','renfo','calm'].map(c=>`<span class="tag ${c}">${NM[c]}</span>`).join(' ')}</p><div class="vol">`+W.map((x,k)=>{const A=day(k*7),w=k+1;return`<button data-w="${k}" class="${P[clamp(today)].w===w?'now':''}"><span><b>S${w}</b><br><span class="m">${A.getDate()} ${M[A.getMonth()].slice(0,A.getMonth()===6?5:4).replace('janv','janv.').replace('févr','févr.').replace('déce','déc.')}</span></span><span>${stack(x,MX)}<span class="m">${w===15?'Course : 100 km samedi':`${x.km} km, longue ${hm(x.lg)}`}${x.ok?`, fait ${hm(x.ok)}`:''}${EASY.includes(w)?', allégée':w===12?', pic':w===13||w===14?', affûtage':''}</span></span><b>${hm(x.tot)}</b></button>`}).join('')+'</div><p class="leg m">Kilomètres estimés à partir de tes allures. Vélo du trajet non compté.</p>'},
mois(){const y=mo===11?2026:2027,n=new Date(y,mo+1,0).getDate(),o=(new Date(y,mo,1).getDay()+6)%7;let h=go(cap(M[mo])+' '+y,'Touche un jour pour voir le détail')+'<div class="cal">'+['L','M','M','J','V','S','D'].map(x=>`<span>${x}</span>`).join('')+'<span></span>'.repeat(o);for(let k=1;k<=n;k++){const i=Math.round((new Date(y,mo,k,12)-day(0))/864e5),p=P[i];h+=p?`<button data-d="${i}" class="${i===today?'now':''}"><b>${k}${kOf(i)==='y'?' ✓':''}</b>${p.s.filter((s,j)=>s.c!=='calm'||!j).map(s=>`<i class="${s.c}">${s.sh==='Course'?'Run':s.sh}</i>`).join('')}</button>`:`<span style="padding-top:4px">${k}</span>`}return h+'</div><p class="leg m">Une durée (2h, 3h30), c’est la sortie longue du samedi. Run : footing, côtes ou allure soutenue.</p>'},
guide(){return`<h2>Guide</h2><p class="m" style="margin-top:6px">Les points faibles du plan, et comment les gérer.</p><div class="jump">${GU.map((x,i)=>`<button data-j="${x[0]}">${['Risques','Fatigue','Manger','Dormir','Oléron','Exercices'][i]}</button>`).join('')}</div>`+GU.map(x=>`<section class="sec why" id="s-${x[0]}"><h3>${x[1]}</h3><dl>${x[2].map(q=>`<dt>${q[0]}</dt><dd>${q[1]}</dd>`).join('')}</dl></section>`).join('')},
exos(){return`<h2>Tous les exercices</h2>${play?'':'<button class="lnk" id="anim2" data-play="1">Animer les exercices</button>'}<p class="m" style="margin-top:6px">En orange : le muscle qui doit travailler, et l’élastique. Séries : 3, ou 2 en semaine 1, allégée et avant la course.</p><div class="jump">${GR.map(x=>`<button data-j="${x[0]}">${x[1]}</button>`).join('')}</div>`+GR.map(x=>`<section class="sec" id="s-${x[0]}"><h3>${x[1]}</h3><p class="m">${x[2]}</p><div class="ex">${SETS[x[0]].map(k=>card(k,/etir/.test(x[0])?0:x[0]==='jamB'?2:3)).join('')}</div></section>`).join('')}};
const draw=()=>{$('main').innerHTML=V[v]();$('anim').textContent=play?'Arrêter les animations':'Animer les exercices';document.querySelectorAll('#nav button').forEach(b=>b.dataset.v===v?b.setAttribute('aria-current','page'):b.removeAttribute('aria-current'))};
