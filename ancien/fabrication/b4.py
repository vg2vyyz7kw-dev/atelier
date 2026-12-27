import re
def load(f): return open(f).read()
d=load('draw.js'); p=load('plan2.js'); h=load('shell.html')
def R(s,rs):
    for a,b in rs:
        assert a in s,a[:80]; s=s.replace(a,b)
    return s
d=R(d,[("const man=(p,mu,ref)=>{\n","const man=(p0,mu)=>{const p=Object.assign({},p0);\n"),
("const lA=ik(","if(p.aa!==undefined){const q=dir(p.aa,23.8);p.a=[n[0]+q[0],n[1]+2+q[1],1]}\n const lA=ik("),
("const band=(p.bd","const band=(p.bl?pl([lA[2],lB[2]],HOT,1.8):'')+(p.bd"),
("(p.bf||p.bd||p.bp?band","(p.bf||p.bd||p.bp||p.bl?band"),
(":pl([h,n],'var(--te)',10);",":p.cv?`<path d=\"M${h[0]} ${h[1]}Q${(h[0]+n[0])/2+fc[0]*p.cv} ${(h[1]+n[1])/2+fc[1]*p.cv} ${n[0]} ${n[1]}\" fill=\"none\" stroke=\"var(--te)\" stroke-width=\"10\" stroke-linecap=\"round\"/>`:pl([h,n],'var(--te)',10);"),
("const DEV=","const POL=pl([[4,4],[4,92]],'var(--wood)',5);\nconst DEV=")])
new=r"""
glis:{n:'Talons glissés',q:'8',w:'arrière des cuisses, fessiers',m:['cu','fe'],bg:G,p:[['Jambes longues',{h:[41,81],t:-78,hd:-90,A:[74,88,1,150],B:[73,88,1,150],a:[38,89,1]}],['Ramène les talons',{h:[41,74],t:-64,hd:-90,A:[60,88,1,150],B:[59,88,1,150],a:[38,89,-1]}]],s:'Sur le dos, talons sur une serviette ou en chaussettes, bassin décollé. Éloigne les talons en 4 s, ramène-les.',e:'Trop dur : fais seulement l’aller. Trop facile : une jambe.'},
abdu:{n:'Jambe levée sur le côté',q:'12 par jambe',w:'côté des hanches',m:['fe'],bg:G,p:[['Allongé de côté',{h:[48,85],t:-91,A:[81,84,1,60],B:[81,88,1,60],a:[34,89,1],bl:1}],['Lève',{h:[48,85],t:-91,A:[77,64,1,60],B:[81,88,1,60],a:[34,89,1],bl:1}]],s:'Élastique aux chevilles, jambes tendues. Lève la jambe du dessus, redescends en 3 s.',e:'Le bassin ne bascule pas en arrière. Ça stabilise le genou.'},
supe:{n:'Superman',q:'10',w:'bas du dos, fessiers, épaules',m:['do','fe'],bg:G,p:[['À plat ventre',{h:[46,87],t:91,A:[12,88,1,-70],B:[12,89,1,-70],a:[91,89,1]}],['Décolle, tiens 2 s',{h:[46,87],t:106,A:[13,79,1,-70],B:[13,81,1,-70],a:[91,73,1]}]],s:'Décolle bras, poitrine et jambes. Regarde le sol.',e:'Monte peu, sans pincer le bas du dos.'},
rowa:{n:'Rowing assis',q:'10',w:'dos, bras',m:['do'],bg:G,p:[['Bras tendus',{h:[34,84],t:162,A:[67,87,1,165],B:[67,88,1,165],a:[63,70,-1],bf:1}],['Tire',{h:[34,84],t:186,A:[67,87,1,165],B:[67,88,1,165],a:[37,73,-1],bf:1}]],s:'Assis au sol, élastique autour des pieds. Tire les mains vers les côtes, coudes en arrière.',e:'Dos droit, serre les omoplates 1 s.'},
pull:{n:'Pull-over élastique',q:'10',w:'dos, abdos',m:['ab','ep'],bg:G+POL,p:[['Bras derrière',{h:[57,86],t:-90,A:[82,88,1],B:[80,88,1],aa:247,bd:[6,84]}],['Mains aux cuisses',{h:[57,86],t:-90,A:[82,88,1],B:[80,88,1],aa:100,bd:[6,84]}]],s:'Sur le dos, élastique accroché en bas du poteau derrière toi. Bras tendus, ramène les mains vers les cuisses.',e:'Bas du dos collé au sol. C’est le tirage du dévers, version sol.'},
chaa:{n:'Chat-vache',q:'1 min',w:'dos',m:[],bg:G,p:[['Creuse, regarde devant',{h:[34,71],t:101,hd:140,cv:9,A:[17,88,1,-90],B:[18,88,1,-90],a:[59,89,1]}],['Arrondis',{h:[34,71],t:101,hd:50,cv:-13,A:[17,88,1,-90],B:[18,88,1,-90],a:[59,89,1]}]],s:'À quatre pattes. Creuse le dos en inspirant, arrondis en soufflant.',e:'Lent, au rythme de la respiration.'},
fili:{n:'Bras sous le corps',q:'45 s par côté',w:'épaules, haut du dos',m:['do'],bg:G,p:[['Tiens',{h:[34,70],t:62,hd:88,A:[17,88,1,-90],B:[18,88,1,-90],a:[38,89,-1],b:[80,88,1]}]],s:'À quatre pattes, glisse un bras sous l’autre, pose l’épaule et la tête au sol.',e:'Les hanches restent au-dessus des genoux.'},
chio:{n:'Posture du chiot',q:'45 s',w:'épaules, dos',m:['ep','do'],bg:G,p:[['Tiens',{h:[36,70],t:66,hd:84,A:[19,88,1,-90],B:[20,88,1,-90],a:[82,89,1]}]],s:'Hanches au-dessus des genoux, avance les mains, laisse descendre la poitrine.',e:'Idéal après le bloc. Arrête si l’épaule pince.'},
sphi:{n:'Sphinx',q:'45 s',w:'avant du ventre et des hanches',m:['ab'],bg:G,p:[['Tiens',{h:[42,87],t:116,hd:165,A:[9,89,1,-80],B:[9,90,1,-80],a:[82,89,-1]}]],s:'À plat ventre, avant-bras au sol, ouvre la poitrine.',e:'Fesses relâchées. Rien ne doit pincer dans le bas du dos.'},
pinc:{n:'Flexion sur une jambe',q:'45 s par côté',w:'arrière de la cuisse',m:['cu'],bg:G,p:[['Grandis-toi',{h:[34,84],t:176,A:[67,87,1,170],B:[48,88,1],a:[52,72,-1]}],['Penche-toi',{h:[34,84],t:131,hd:112,A:[67,87,1,170],B:[48,88,1],a:[68,79,-1]}]],s:'Assis, une jambe tendue, l’autre repliée. Penche-toi depuis les hanches, dos long.',e:'Genou un peu plié si ça tire trop.'},
pige:{n:'Pigeon',q:'45 s par côté',w:'fessiers',m:['fe'],bg:G,p:[['Installe-toi',{h:[45,80],t:152,A:[50,90,1,120],B:[12,88,1,-90],a:[66,80,-1]}],['Allonge-toi devant',{h:[45,80],t:104,A:[50,90,1,120],B:[12,88,1,-90],a:[91,88,1]}]],s:'Une jambe repliée devant, l’autre tendue derrière. Penche le buste vers l’avant.',e:'Coussin sous la fesse. Gêne au genou : fais les fessiers sur le dos à la place.'},
papi:{n:'Papillon',q:'1 min',w:'intérieur des cuisses',m:['cu','cb'],bg:G,p:[['Tiens, de face',{h:[50,84],t:180,sw:7,sd:2,face:1,A:[47,89,-1,90],B:[53,89,1,-90],a:[47,84,-1],b:[53,84,1]}]],s:'Assis, plantes de pieds collées, genoux qui tombent sur les côtés. Penche-toi un peu.',e:'N’appuie pas sur les genoux.'},
tors:{n:'Torsion allongée',q:'45 s par côté',w:'dos, côtés',m:['ab'],bg:'<rect x="8" y="6" width="84" height="88" rx="6" fill="var(--rock)" opacity=".45"/>',p:[['Vu de dessus',{h:[50,58],t:180,sw:7,sd:2,face:1,A:[64,84,1,30],B:[70,79,1,30],a:[20,38,1],b:[80,38,1]}]],s:'Sur le dos, bras en croix. Laisse tomber les deux genoux d’un côté.',e:'Les deux épaules restent au sol.'},
bebe:{n:'Bébé heureux',q:'1 min',w:'hanches, bas du dos',m:['fe'],bg:G,p:[['Tiens',{h:[52,83],t:-93,A:[47,56,1,-90],B:[50,55,1,-90],a:[43,70,1]}]],s:'Sur le dos, genoux ouverts vers les aisselles, attrape tibias ou pieds.',e:'Balance doucement de gauche à droite.'},
jamu:{n:'Jambes au mur',q:'3 min',w:'relâchement complet',m:[],bg:G+MUR,p:[['Respire',{h:[70,86],t:-90,A:[76,54,1,170],B:[77,55,1,170],a:[48,89,1]}]],s:'Fesses près du mur, jambes en l’air. Inspire 4 s, souffle 6 s.',e:'À faire juste avant de dormir.'}};
"""
d=d.replace("e:'Sans douleur dans le poignet.'}};","e:'Sans douleur dans le poignet.'},"+new)
d=re.sub(r"const SETS=\{.*?\};","const SETS={jambes:['bulg','moll','pont','glis'],jamB:['pogo','step','abdu'],tirA:['mpied','mlock','susp','assi'],tirB:['mpied','tuck','rowa','pull'],abA:['plan','late2','creu','dead'],abB:['gcou','rele','supe'],etirR:['chien','ehan','leza','pinc','pige'],etirB:['chaa','fili','chio','sphi','yogi','eava'],etirS:['papi','tors','bebe','jamu']};",d,flags=re.S)
for k in ['sdt','saut','stup','rowi','tbra','pall','emol','eisc','efes','edos']:
    d,n=re.subn(r"\n"+k+r":\{n:.*?\}(,?)(?=\n)",lambda m:"",d); assert n==1,k
# plan
i=p.index("const LU=["); j=p.index("const prot=")
p=p[:i]+"""const FO={
repos:[1,'Jour calme',['Féculents : petite part. C’est ici que se crée le petit déficit.','Protéines : autant que les autres jours.','Légumes à volonté.']],
bloc:[2,'Jour de bloc',['Un vrai repas à midi, une collation vers 16 h avec glucides et protéines.','Protéines et féculents dans les 2 h après la séance.']],
run:[2,'Jour de course',['Avant une séance intense : mange un peu, même si tu sautes le petit-déjeuner.','Les féculents surtout au repas qui suit.']],
veille:[3,'Veille de sortie longue',['Grosse part de féculents le soir.','Peu de fibres au dîner : garde les légumineuses pour un autre jour.','Bois régulièrement.']],
longue:[3,'Sortie longue',['Petit-déjeuner obligatoire, 2 h avant.','Pendant : 60 g de glucides par heure dès 30 min, avec du sel.','Après : protéines et féculents dans l’heure.','Aucune restriction aujourd’hui.']],
affut:[3,'Tu remplis les réserves',['Féculents à chaque repas, peu de fibres.','Rien de nouveau dans l’assiette. Aucun déficit.']],
race:[3,'Jour de course',['Le petit-déjeuner testé à l’entraînement, 2 à 3 h avant.','60 g de glucides par heure et du salé, dès la première demi-heure.','Entre deux gros ravitos il y a environ 25 km : porte ta nourriture.']]};
const food=i=>FO[P[i].f];
"""+p[j:]
p=re.sub(r"const prot=.*\n","",p)
p=re.sub(r"const meal=i=>.*\n","const meal=i=>{const o=food(i);return`<section class=\"blk food\"><h3>À manger</h3><p class=\"fst\">${o[1]}. Féculents par repas <span>${fists(o[0])}</span> <b>${o[0]} poing${o[0]>1?'s':''}</b></p><ul>${o[2].map(x=>`<li>${x}</li>`).join('')}</ul></section>`};\n",p)
p=re.sub(r",o=food\(i\),q=z=>.*?\[1\];return",",o=food(i);return",p)
p=re.sub(r'<span class="f m">\$\{q\(.*?\}</span>','<span class="f m">Féculents ${fists(o[0])} ${o[1].toLowerCase()}</span>',p,flags=re.S)
p=R(p,[("},'etirB');" if 0 else "const QM=","const eSoir=()=>S('calm','Étir.','Étirements du soir',7,['Juste avant de dormir, lumière basse, téléphone loin.'],'etirS');\nconst QM="),
("'Étirements jambes',7","'Étirements jambes',8"),("'Étirements hanches et dos',5","'Étirements dos et hanches',7"),
("'2 min de repos entre les séries dures.","'Idéalement à 3 h ou plus du footing. Sinon, fais le renfo juste avant.','2 min de repos entre les séries dures."),
("['2 séries. Les sauts d’abord, bien récupéré.']","['2 séries. Les bonds d’abord, tant que tu es frais.']"),
("'Rowing et tirage bras tendus : possibles chez toi, au poteau.'","'Rowing et pull-over : au sol, chez toi si tu préfères.'"),
("(k==='tirB'?","(k==='tirB'?"),
("Allure où tu peux parler. Avant le renfo.","Allure où tu peux parler."),
("['Vise 8 h de sommeil'" if 0 else "'Vise 8 h de sommeil']),eRun());","'Vise 8 h de sommeil']),eRun(),eSoir());"),
("['Profite de Noël.']),eRun());","['Profite de Noël.']),eRun(),eSoir());"),
("sortie longue utile.']),eRun());","sortie longue utile.']),eRun(),eSoir());"),
("Garde des jambes pour les 5 h de samedi.","Garde des jambes pour samedi."),
("li.push('Terrain plat, chemins ou sable si possible : Oléron est peu vallonné')","if(w===6||w===9||w===12)li.push('Objectif sable : va à Fontainebleau (Trois Pignons), cherche les chemins de sable, marche quand ça enfonce');else li.push('Chemins souples et plats si possible')"),
("w!==14&&w!==12)s.push(abB())","w!==14)s.push(abB())"),
("'Marche 5 min toutes les 25 à 30 min, dès le début'","'Marche 5 min toutes les 25 à 30 min, et dans tout le sable mou','Le plus dur vient après 35 à 50 km : garde de l’énergie','Change de chaussettes à la base de vie du km 48'"),
("Peu de répétitions, lourd, plus des bonds.","Peu de répétitions, mais dures."),
("'Le mercredi, après la course. 2 séries.'","'Le mercredi. 2 séries, bonds en premier.'"),
("['etirB','Étirements hanches et dos','Après la grimpe.']","['etirB','Étirements dos et hanches','Après la grimpe.'],['etirS','Étirements du soir','Le vendredi, et chaque soir où tu en as envie.']"),
("+WHY",""),
])
i=p.index("const WHY="); j=p.index("const V={")
p=p[:i]+r"""const A=(u,t)=>`<a href="${u}">${t}</a>`;
const GU=[
['risk','Ce qui peut faire rater ce plan',[
['Trop de choses en même temps','Trois séances de bloc, quatre ou cinq courses et du renfo : c’est beaucoup. La fatigue est le premier risque, avant le manque de kilomètres.'],
['La sortie longue qui grimpe trop vite','Chez 5 200 coureurs, une sortie dépassant de plus de 10 % la plus longue des 30 derniers jours augmentait les blessures. J’ai lissé la progression : la plus longue fait 4 h 10 au lieu de 5 h, avec trois week-ends de deux courses de suite. '+A('https://pmc.ncbi.nlm.nih.gov/articles/PMC12421110','Étude')],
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
"""+p[j:]
p=R(p,[("exos(){return","guide(){return`<h2>Guide</h2><p class=\"m\" style=\"margin-top:6px\">Les points faibles du plan, et comment les gérer.</p><div class=\"jump\">${GU.map((x,i)=>`<button data-j=\"${x[0]}\">${['Risques','Fatigue','Manger','Dormir','Oléron','Exercices'][i]}</button>`).join('')}</div>`+GU.map(x=>`<section class=\"sec why\" id=\"s-${x[0]}\"><h3>${x[1]}</h3><dl>${x[2].map(q=>`<dt>${q[0]}</dt><dd>${q[1]}</dd>`).join('')}</dl></section>`).join('')},\nexos(){return")])
h=R(h,[("LONG=[120,135,150,120,165,180,210,150,240,270,180,300,180,120,0]","LONG=[120,130,145,120,160,175,190,150,210,230,170,250,170,110,0]"),
("SUN={7:35,9:60,10:75}","SUN={7:35,9:60,10:70,12:60}"),
('<button data-v="exos">Exos</button>','<button data-v="exos">Exos</button><button data-v="guide">Guide</button>'),
("Sport:p.s.map(s=>s.t).join(' + '),Repas:food(i).r.map(f=>f[0]+' : '+f[1]).join(' ; ')","Sport:p.s.map(s=>s.t).join(' + '),Repas:food(i)[1]+' : '+food(i)[2].join(' ')") if "food(i).r.map" in h else ("claude:export","claude:export"),
("padding:0 4px;min-height:52px;font-size:15px","padding:0 3px;min-height:52px;font-size:14px"),
("menus végétariens. Vues jour, semaine, volume, mois ;","repères de repas végétariens et sommeil. Vues jour, semaine, volume, mois et guide ;"),
])
h=re.sub(r"Repas:F\[p\.f\]\.map.*?join\(' ; '\)","Repas:food(i)[1]+' : '+food(i)[2].join(' ')",h)
open('draw.js','w').write(d);open('plan2.js','w').write(p);open('shell.html','w').write(h)
