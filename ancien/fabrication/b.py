import re,subprocess
s=open('../cap/index.html').read()
for a,b in [("Étirements, 6 min","Étirements, 8 min"),("'6 min, au calme.","'8 min, au calme."),
 ("align-items:flex-end;gap:16px}","align-items:flex-end}.top h1{margin-right:16px}"),
 (".bars{display:flex;gap:4px;",".bars{display:flex;margin-left:-2px;margin-right:-2px;"),(".bars button{flex:1;padding:0;",".bars button{flex:1;padding:0;margin:0 2px;"),
 ("justify-content:space-between;gap:8px;margin-bottom:18px}","justify-content:space-between;margin-bottom:18px}.go div{padding:0 8px}"),
 ("gap:0 10px;line-height:1.25}","line-height:1.25}.ex h4 span{margin-left:auto;padding-left:10px}"),
 ("flex-wrap:wrap;gap:8px;margin:12px 0 6px}.jump button{","flex-wrap:wrap;margin:12px 0 6px}.jump button{margin:0 8px 8px 0;"),
 ("minmax(min(100%,300px),1fr));gap:22px 20px","minmax(270px,1fr));grid-gap:22px 20px;gap:22px 20px"),
 ("minmax(0,1fr);gap:6px 14px","minmax(0,1fr);grid-gap:6px 14px;gap:6px 14px"),("minmax(0,1fr);gap:12px;width","minmax(0,1fr);grid-gap:12px;gap:12px;width"),
 ("minmax(0,1fr));gap:3px}","minmax(0,1fr));grid-gap:3px;gap:3px}"),
 ("flex-direction:column;gap:2px;","flex-direction:column;"),(".cal i{",".cal i{display:block;margin-top:2px;"),
 ("nav{position:sticky;","nav{position:-webkit-sticky;position:sticky;"),("margin-inline:auto","margin-left:auto;margin-right:auto")]:
    assert a in s,a; s=s.replace(a,b)
open('src.html','w').write(s)
i=s.rindex('<script>')+8;j=s.rindex('</script>')
open('a.js','w').write(s[i:j])
subprocess.run('npx esbuild a.js --target=safari11 --charset=utf8 --outfile=o.js',shell=True,check=True)
o=open('o.js').read()
open('../cap/index.html','w').write(s[:i]+'\n'+o+s[j:])
# version PDF
k=s[i:j].rindex('draw();')
h=s[:i]+s[i:j][:k]+r'''
document.documentElement.dataset.theme='light';
const mois=[11,0,1,2,3].map(m=>{mo=m;return`<section class="pg">${V.mois()}</section>`}).join('');
const sem=LONG.map((_,k)=>{const a=k*7,A=day(a),B=day(a+6);return`<section class="pg" id="w${k}"><h2>Semaine ${k+1}</h2><p class="m">${A.getDate()} ${M[A.getMonth()]} au ${B.getDate()} ${M[B.getMonth()]}, ${phase(k+1)}</p>`+[0,1,2,3,4,5,6].map(q=>{const i=a+q,p=P[i],d=day(i);return`<div class="dy"><h3>${cap(J[d.getDay()])} ${d.getDate()}</h3>${p.note?`<p>${p.note}</p>`:''}${p.s.map(s=>`<div class="it"><span class="tag ${s.c}">${s.t}</span>${s.ex==='etir'?' <a href="#x-etir">Voir les schémas</a>':`<ul>${s.li.map(l=>`<li>${l}</li>`).join('')}</ul>`}${s.ex&&s.ex!=='etir'?`<p class="xs"><b>${s.n} séries :</b> ${SETS[s.ex].map(e=>X[e].n.toLowerCase()+' ('+X[e].q+')').join(', ')}. <a href="#x-${s.ex.slice(0,3)}">Voir les schémas</a></p>`:''}</div>`).join('')}<p class="xs"><b>À manger.</b> ${F[p.f].map(f=>f[0]+' : '+f[1]).join('. ')}.</p></div>`}).join('')+'</section>'}).join('');
const ex=[['jam','Jambes',SETS.jambes],['tir','Tirage',['susp','scap','nega','rowi','geno']],['gai','Gainage',SETS.gain],['etir','Étirements',SETS.etir]].map(g=>`<section class="pg" id="x-${g[0]}"><h2>${g[1]}</h2><div class="ex">${g[2].map(e=>card(e,g[0]==='etir'?0:3)).join('')}</div></section>`).join('');
document.body.innerHTML='<h1>Cap sur Oléron</h1><p class="m">Du 21 décembre 2026 à la course, samedi 3 avril 2027</p><h3 style="margin-top:18px">Aller à une semaine</h3><p class="ix">'+LONG.map((_,k)=>`<a href="#w${k}">${k+1}</a>`).join('')+'</p><h3 style="margin-top:18px">Voir les exercices</h3><p class="ix"><a href="#x-jam">Jambes</a><a href="#x-tir">Tirage</a><a href="#x-gai">Gainage</a><a href="#x-etir">Étirements</a></p>'+mois+sem+ex;
document.head.insertAdjacentHTML('beforeend','<style>@page{size:390px 780px;margin:18px 16px}body{-webkit-print-color-adjust:exact;font-size:15px}.pg{break-before:page}.go button,.go .m{display:none}.go{justify-content:flex-start}.leg{display:none}.dy{padding:10px 0;border-top:1px solid var(--line);break-inside:avoid}.it{margin-top:8px}.blk,.ex>div{break-inside:avoid}.it ul{margin:0;padding-left:20px}.tag{margin-bottom:4px}.xs{font-size:14px;margin-top:4px}a{color:var(--bloc)}.ix a{display:inline-block;padding:10px 14px;margin:8px 8px 0 0;background:var(--soft);font-weight:600;text-decoration:none}.cal .now{outline:0}.ex{display:block}.ex>div{margin-bottom:22px}</style>');
}
'''+s[j:]
open('pdf.html','w').write(h)
