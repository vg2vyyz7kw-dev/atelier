import re,subprocess
s=open('src.html').read() if not __import__('os').path.exists('src0.html') else open('src0.html').read()
open('src0.html','w').write(s)
def r(a,b):
    global s
    assert a in s,a[:60]; s=s.replace(a,b,1)
# poses
i=s.index("Détend les avant-bras après le bloc.'}};"); j=s.index("const one=")
s=s[:i]+"Détend les avant-bras après le bloc.'},\n"+open('poses.js').read()+s[j:]
i=s.index("/* ---- plan ---- */"); j=s.index("const l=RACE-today")
s=s[:i]+open('plan.js').read()+s[j:]
r("else if(t.w){cur=t.w*7;v='sem'}","else if(t.w){cur=t.w*7;v='sem'}")
i=s.index("Repas:F[p.f]"); j=s.index("}))));",i); s=s[:i]+"Repas:food(i).r.map(f=>f[0]+' : '+f[1]).join(' ; ')"+s[j:]
r('<div class="bars" id="bars"></div>\n<p class="cap">Sortie longue du samedi, semaine par semaine. Touche une barre pour ouvrir la semaine.</p>\n','')
r('<button data-v="mois">Mois</button>','<button data-v="vol">Volume</button><button data-v="mois">Mois</button>')
s=re.sub(r"\.bars\{.*\n\.bars i.*\n\.cap\{.*\n","",s)
r("nav button{flex:1;","nav button{flex:1 1 auto;padding:0 4px;font-size:15px;")
r("header{background:var(--sea);color:#fff;padding:22px 16px 16px}","header{background:var(--sea);color:#fff;padding:18px 16px}")
r(".cal{display:grid",""".stk{display:flex;height:14px;background:var(--soft);border-radius:2px;overflow:hidden}.stk i{display:block;height:100%}
.tot{background:var(--soft);margin:0 -16px 18px;padding:16px}.tot>p>b{font-size:30px;font-weight:800}.tot .stk{background:none;height:20px}
.tot div{display:grid;grid-template-columns:112px minmax(0,1fr) 70px;grid-gap:8px;gap:8px;align-items:center;margin:6px 0;font-size:15px}.tot div>b{text-align:right}
.vol button{display:grid;grid-template-columns:58px minmax(0,1fr) 62px;grid-gap:10px;gap:10px;width:100%;text-align:left;padding:10px 0;border-top:1px solid var(--line);align-items:center;font-size:14px;line-height:1.3}
.vol .stk{height:24px;margin-bottom:4px}.vol button>b{text-align:right;font-size:15px}.vol .now{background:var(--soft)}.lg .tag{margin-right:4px}
.wk .stk{height:10px;margin:4px 0 8px;background:none}
.fi{display:inline-block;width:18px;height:18px;border-radius:50%;border:2px solid var(--renfo);vertical-align:-4px;margin-right:3px}.fi.y{background:var(--renfo)}.fst{margin-top:8px}
.cal{display:grid""")
s=re.sub(r'(<meta name="claude:search" content=")[^"]*',r"\1Calendrier d'entraînement en français du 21 décembre 2026 au 4 avril 2027 pour un trail de 100 km : course, bloc en dévers, renfo, abdos, étirements et menus végétariens. Vues jour, semaine, mois et un graphique du volume hebdomadaire ; chaque exercice a son schéma dessiné. Plan d'entraînement, training plan, fiches d'exercices.",s)
open('src.html','w').write(s)
i=s.rindex('<script>')+8;j=s.rindex('</script>')
open('a.js','w').write(s[i:j])
subprocess.run('npx esbuild a.js --target=safari11 --charset=utf8 --outfile=o.js',shell=True,check=True)
open('../cap/index.html','w').write(s[:i]+'\n'+open('o.js').read()+s[j:])
k=s[i:j].rindex('draw();')
h=s[:i]+s[i:j][:k]+r'''
document.documentElement.dataset.theme='light';
const mois=[11,0,1,2,3].map(m=>{mo=m;return`<section class="pg">${V.mois()}</section>`}).join('');
const sem=LONG.map((_,k)=>{const a=k*7,A=day(a),B=day(a+6);return`<section class="pg" id="w${k}"><h2>Semaine ${k+1}</h2><p class="m" style="margin-bottom:10px">${A.getDate()} ${M[A.getMonth()]} au ${B.getDate()} ${M[B.getMonth()]}, ${phase(k+1)}</p>`+tots(k+1)+[0,1,2,3,4,5,6].map(q=>{const i=a+q,p=P[i],d=day(i),o=food(i);return`<div class="dy"><h3>${cap(J[d.getDay()])} ${d.getDate()}</h3>${p.note?`<p>${p.note}</p>`:''}${p.s.map(s=>`<div class="it"><span class="tag ${s.c}">${s.t}</span>${/etir/.test(s.ex)?` <a href="#x-${s.ex}">Schémas</a>`:`<ul>${s.li.map(l=>`<li>${l}</li>`).join('')}</ul>`}${s.ex&&!/etir/.test(s.ex)?`<p class="xs"><b>${s.n} séries :</b> ${SETS[s.ex].map(e=>X[e].n.toLowerCase()+' ('+X[e].q+')').join(', ')}. <a href="#x-${s.ex}">Schémas</a></p>`:''}</div>`).join('')}<div class="xs" style="margin-top:8px"><b>À manger</b> <span>${fists(o.st)}</span> ${prot(o)?'environ '+prot(o)+' g de protéines':''}<br>${o.r.map(f=>`<b>${f[0]}</b> : ${f[1]}`).join('<br>')}</div></div>`}).join('')+'</section>'}).join('');
const ex=GR.map(g=>`<section class="pg" id="x-${g[0]}"><h2>${g[1]}</h2><p class="m">${g[2]}</p><div class="ex">${SETS[g[0]].map(e=>card(e,/etir/.test(g[0])?0:g[0]==='jamB'?2:3)).join('')}</div></section>`).join('');
document.querySelectorAll('body style').forEach(e=>document.head.appendChild(e));
document.body.innerHTML='<h1>Cap sur Oléron</h1><p class="m">Du 21 décembre 2026 à la course, samedi 3 avril 2027</p><h3 style="margin-top:18px">Aller à une semaine</h3><p class="ix">'+LONG.map((_,k)=>`<a href="#w${k}">${k+1}</a>`).join('')+'</p><h3 style="margin-top:18px">Voir les exercices</h3><p class="ix">'+GR.map(g=>`<a href="#x-${g[0]}">${g[1]}</a>`).join('')+`</p><section class="pg vp">${V.vol()}</section>`+mois+sem+ex;
document.head.insertAdjacentHTML('beforeend','<style>@page{size:390px 844px;margin:14px 16px}body{-webkit-print-color-adjust:exact;font-size:14px;line-height:1.4}.pg{break-before:page}.go button,.go .m{display:none}.go{justify-content:flex-start}.leg{display:none}.dy{padding:10px 0;border-top:1px solid var(--line)}.dy h3{break-after:avoid}.it{margin-top:8px;break-inside:avoid}.ex>div{break-inside:avoid}.it ul{margin:0;padding-left:20px}.tag{margin-bottom:4px}.xs{font-size:14px;margin-top:4px}a{color:var(--bloc)}.ix a{display:inline-block;padding:10px 14px;margin:8px 8px 0 0;background:var(--soft);font-weight:600;text-decoration:none}.now{outline:0!important;background:none}.cal .now{background:var(--soft)}.ex{display:block}.ex>div{margin-bottom:14px}.ex svg{width:74%;margin:auto}.tot{margin:0 0 12px}.vol button{padding:3px 0;min-height:0}.vol .stk{height:14px;margin-bottom:2px}.vp h2{font-size:22px}</style>');
}
'''+s[j:]
open('pdf.html','w').write(h)
