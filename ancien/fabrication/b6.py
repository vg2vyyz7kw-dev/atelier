def R(f,rs):
    s=open(f).read()
    for a,b in rs:
        assert a in s,a[:80]; s=s.replace(a,b,1)
    open(f,'w').write(s)
R('plan2.js',[
("const meal=i=>",r"""const zz=i=>{const f=P[i].f,m=sj(i).m,w=P[i].w;const o=m==='fatigue'||m==='douleur'?['9 h au lit','Couche-toi 30 à 60 min plus tôt. Sieste de moins de 30 min possible entre 13 h et 16 h.']:f==='race'?['Repose-toi','Après 100 km, la nuit est souvent agitée. La suivante sera la bonne.']:w===15&&i%7<5?['9 h au lit','Fais des réserves cette semaine. La nuit avant la course sera courte, c’est normal.']:f==='veille'?['8 à 9 h','La sortie longue est demain : étirements du soir, puis au lit tôt.']:f==='longue'?['9 h au lit','C’est cette nuit que ton corps encaisse la sortie longue.']:f==='bloc'?['8 h','Finis de grimper avant 20 h si possible, puis douche, dîner, lumière basse.']:f==='run'?['8 h','Dernier café avant midi, téléphone hors de la chambre.']:['8 h','Garde la même heure de lever, week-end compris.'];return`<section class="blk"><h3>Ce soir : dormir</h3><p style="margin-top:8px"><b>${o[0]}.</b> ${o[1]}</p><button class="lnk" data-goto="zzz">Tous les conseils sommeil</button></section>`};
const meal=i=>"""),
(".join('')+meal(cur)}",".join('')+meal(cur)+zz(cur)}"),
])
R('shell.html',[
("if(t.set||t.swap){act(t);return}","if(t.set||t.swap){act(t);return}if(t.goto){v='guide';draw();$('s-'+t.goto).scrollIntoView();return}if(b.id==='anim'){play=!play;draw();return}"),
("</main>\n","</main>\n<footer><button id=\"anim\"></button><p>Version du 22 décembre, 15 h 50</p></footer>\n"),
(".leg{margin-top","footer{max-width:1012px;margin:0 auto;padding:0 16px 40px;color:var(--mut);font-size:14px}footer button{border:1px solid var(--line);border-radius:22px;padding:0 16px;font-weight:600;color:var(--ink);margin-bottom:8px}\n.leg{margin-top"),
("const still=matchMedia('(prefers-reduced-motion:reduce)').matches;let last=0;","let last=0;"),
("if(t-last>45&&","if(play&&t-last>45&&"),
("if(!still)requestAnimationFrame(tick);","requestAnimationFrame(tick);"),
("const l=RACE-today;","/* réglage « réduire les animations » du téléphone : schémas fixes, mais on peut les lancer */\nlet play=!matchMedia('(prefers-reduced-motion:reduce)').matches;\nconst l=RACE-today;"),
])
s=open('plan2.js').read()
a="const draw=()=>{$('main').innerHTML=V[v]();"; assert a in s
s=s.replace(a,a+"$('anim').textContent=play?'Arrêter les animations':'Animer les exercices';")
a="return`<h2>Tous les exercices</h2>"; assert a in s
s=s.replace(a,a+"${play?'':'<button class=\"lnk\" id=\"anim2\" data-play=\"1\">Animer les exercices</button>'}")
open('plan2.js','w').write(s)
R('shell.html',[("if(b.id==='anim')","if(b.id==='anim'||t.play)")])
