# --- Exos : mobilité en mouvement et séances toutes prêtes ; Cuisine : écran dans Sport et carte « à table » sur l'accueil ---
JS=r"""/* ---- mobilité en mouvement, séances toutes prêtes ---- */
Object.assign(SETS,{etirM1:['chaa','chien','ehan','leza','yogi','fili'],etirM2:['yogi','leza','ehan','pinc','pige','papi'],etirM3:['eepa','chaa','fili','chio','pecp','dors'],etirM4:['enfa','sphi','tors','bebe','papi','jamu'],
 mxGE:['plan','late2','dead','shtp'],mxDT:['bird','dead','pont','supe','ours'],mxHE:['pomp','efac','epre','ebrt','dips'],mxPC:['pogo','moll','step','etke','abdu'],mxSM:['pogo','glis','pont','pomp','plan','bird']});
Object.assign(SEQ,{etirM1:['Réveil en mouvement',['Une fois, sans pause : chaque posture s’enchaîne avec la suivante.','Bouge doucement dans chaque position plutôt que de rester figé.']],
 etirM2:['Hanches mobiles',['Avant une course ou après une journée assis.','Respire dans chaque posture, sans forcer l’amplitude.']],
 etirM3:['Épaules et dos du grimpeur',['Avant ou après le bloc. L’élastique d’abord, pour réveiller les épaules.']],
 etirM4:['Le soir, au sol',['Avant de dormir : lumière basse, respiration longue.','Tout se fait allongé ou à genoux.']],
 mxGE:['Gainage express',['Sans matériel. 2 tours, 45 s de repos entre les tours.']],
 mxDT:['Dos tranquille',['Lent et contrôlé : un dos qui travaille est un dos qui va mieux.','Douleur qui irradie dans la jambe : arrête et parles-en à un médecin.']],
 mxHE:['Haut du corps à l’élastique',['2 tours. Équilibre la grimpe : on pousse autant qu’on tire.']],
 mxPC:['Pieds, chevilles et genoux du coureur',['2 tours. Les bonds en premier, frais.']],
 mxSM:['Sans matériel, n’importe où',['Pour les jours de voyage : un tapis ou une serviette suffit. 2 tours.']]});
FAMS.splice(4,0,['Mobilité en mouvement',['etirM1','etirM2','etirM3','etirM4']],['Séances toutes prêtes',['mxGE','mxDT','mxPC','mxHE','mxSM']]);
/* ---- cuisine ---- */
RCP.push(
['midi','Buddha bowl pois chiches rôtis, boulgour, carottes',30,'environ 22 g','150 g de pois chiches cuits, 60 g de boulgour cru, 1 carotte, 1/2 avocat, 1 c. à s. de tahini, citron, paprika',['Rôtis les pois chiches 20 min à 200 °C avec huile et paprika.','Cuis le boulgour 10 min.','Râpe la carotte, coupe l’avocat, arrose de tahini allongé au citron.']],
['midi','Pâtes complètes aux lentilles, tomate et basilic',20,'environ 28 g','80 g de pâtes complètes crues, 100 g de lentilles vertes cuites, 200 g de coulis de tomate, ail, basilic, parmesan ou levure maltée',['Cuis les pâtes.','Chauffe coulis, ail et lentilles 8 min.','Mélange, basilic et parmesan au moment de servir.']],
['soir','Shakshuka aux pois chiches',25,'environ 24 g','2 œufs, 100 g de pois chiches cuits, 1/2 poivron, 1/2 oignon, 200 g de tomates concassées, cumin, pain complet',['Fais revenir oignon et poivron 5 min, ajoute tomates, pois chiches et cumin, laisse 8 min.','Creuse deux puits, casse les œufs, couvre 6 min.','Sers avec le pain.']],
['soir','Gratin de chou-fleur, haricots blancs et emmental',35,'environ 26 g','1/2 chou-fleur, 150 g de haricots blancs cuits, 40 g d’emmental râpé, 100 ml de lait, muscade',['Cuis le chou-fleur 10 min à la vapeur.','Mets-le dans un plat avec les haricots, le lait et la muscade, couvre de fromage.','20 min au four à 200 °C.']],
['soir','Soupe miso, tofu, nouilles et légumes',15,'environ 20 g','1 c. à s. de miso, 100 g de tofu ferme, 50 g de nouilles de riz, 1 poignée d’épinards, 1 carotte, 1 oignon nouveau',['Chauffe 500 ml d’eau avec la carotte en fines rondelles 5 min.','Ajoute nouilles, tofu en dés et épinards 3 min.','Hors du feu, délaie le miso dans un peu de bouillon puis verse.']],
['coll','Pain complet, beurre de cacahuète et banane',3,'environ 10 g','2 tranches de pain complet, 1 c. à s. de beurre de cacahuète, 1 banane',['Tartine, ajoute la banane en rondelles.']],
['coll','Fromage blanc, fruits rouges et noix',3,'environ 15 g','200 g de fromage blanc ou de skyr, 1 poignée de fruits rouges surgelés, quelques noix',['Mélange. Les fruits surgelés décongèlent en 10 min.']]);
const MKEY=['midi','coll','soir','veil','long'];
const recPick=i=>{const f=P[i].f,m=RD[f]||['midi','soir'];return m.map((k,q)=>{const L=RCP.filter(r=>r[0]===k);return[k,L[(i+q)%L.length]]})};
V.cuisine=()=>{const c=clamp(today),R=recPick(c);let o=`<h2>Cuisine</h2><p class="vst">Végétarien, sans poudre. Quantités pour une personne, protéines approximatives.</p><h3 class="lih">Aujourd’hui · ${esc(P[c].s.filter(s=>s.m)[0]?P[c].s.filter(s=>s.m).map(s=>s.b.toLowerCase()).join(', '):'repos')}</h3>`+R.map(z=>`<p class="m cmo">${RM[z[0]]}</p>`+recV(z[1])).join('');
 o+=`<div class="xfr vrf"><div class="xsc">${[['','Tout']].concat(MKEY.map(k=>[k,RM[k]])).map(z=>`<button data-cuf="${z[0]}" aria-pressed="${CUF===z[0]}">${z[1]}</button>`).join('')}</div></div>`+MKEY.filter(k=>!CUF||CUF===k).map(k=>`<h3 class="lih">${RM[k]} · ${RCP.filter(r=>r[0]===k).length}</h3>`+RCP.filter(r=>r[0]===k).map(recV).join('')).join('');
 return o};
let CUF='';
"""
p=RA(p,"const PV=['sem','mois','vol','prog'];\n",JS+"const PV=['sem','mois','vol','prog'];\n")
# barre de Sport : Cuisine à la place de Guide ; le guide passe dans les onglets du Plan
p=RA(p,"+NB('data-v=\"guide\"',NV0.guide,'Guide',v==='guide');","+NB('data-v=\"cuisine\"',QI.cuisine,'Cuisine',v==='cuisine');")
p=RA(p,"NB('data-v=\"sem\"',NV0.sem,'Plan',PV.indexOf(v)>=0)","NB('data-v=\"sem\"',NV0.sem,'Plan',PV.indexOf(v)>=0||v==='guide')")
p=RA(p,"[['sem','Semaine'],['mois','Mois'],['vol','Volume'],['prog','Progrès']].map(","[['sem','Semaine'],['mois','Mois'],['vol','Volume'],['prog','Progrès'],['guide','Guide']].map(")
p=RA(p,"v=({sport:'jour',veille:'veille',offres:'job',","v=({sport:'jour',cuisine:'cuisine',veille:'veille',offres:'job',")
p=RA(p,"const APP=()=>v==='fil'?'fil'","const APP=()=>v==='fil'?'fil'")
# carte « À table » sur l'accueil, après la séance
p=RA(p,"  o+='</div>'}\n if(PRC&&","""  o+='</div>'}
 {const R=recPick(cur);if(R.length)o+=`<p class="titre-m">À table</p><button class="fil" data-v="cuisine"><span class="vk"><span class="vg k-cuisine">Cuisine</span><span>${R.length} repas · végétarien</span></span>${R.map(z=>`<span class="fpl"><i>${RM[z[0]]}</i><b>${esc(z[1][1])}</b><span class="m">${z[1][2]} min · protéines ${esc(z[1][3])}</span></span>`).join('')}</button>`}
 if(PRC&&""")
p=RA(p,"`<button class=\"lnk\" data-goto=\"eat\">Toutes les recettes</button>`","`<button class=\"lnk\" data-v=\"cuisine\">Toutes les recettes</button>`")
open('plan9.js','w').write(p)
h=RA(h," if(t.vgo2){"," if(t.cuf!==undefined){CUF=t.cuf;const y=scrollY;draw();scrollTo(0,y);return}\n if(t.vgo2){")
CSS="""
.k-cuisine{color:#7f8a5a}html[data-th=dark] .k-cuisine{color:#b9c48f}.cmo{margin:16px 2px 0;font:700 12px/1 var(--sans);letter-spacing:.08em;text-transform:uppercase}
"""
i=h.rindex('</style>');h=h[:i]+CSS+h[i:]
open('shell9.html','w').write(h)
