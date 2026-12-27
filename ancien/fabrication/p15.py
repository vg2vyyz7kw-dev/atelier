# --- veille reliée aux tâches : plus d'exemple figé, format d'apprentissage ---
p=R(p,[
("VE=Object.assign({},VE0);","VE={};let DBOK=false;"),
("const VC=[['energie','Énergie et bâtiment'],['actu','Actualité générale'],['culture','Culture générale'],['travail','Travail']];",
 "const VC=[['actu','Actualité'],['energie','Métier : énergie et bâtiment'],['culture','Culture générale'],['travail','Travail : data, carrière, offres']];"),
("x:typeof x.x==='string'?x.x.slice(0,900):'',","x:typeof x.x==='string'?x.x.slice(0,1400):'',g:typeof x.g==='string'?x.g.slice(0,40):'',r:typeof x.r==='string'?x.r.slice(0,320):'',"),
("`<div class=\"vi\"><b>${esc(x.t)}</b>${x.x?`<p>${esc(x.x)}</p>`:''}","`<div class=\"vi\">${x.g?`<span class=\"vg\">${esc(x.g)}</span>`:''}<b>${esc(x.t)}</b>${x.x?`<p>${esc(x.x)}</p>`:''}${x.r?`<p class=\"vr\"><b>À retenir.</b> ${esc(x.r)}</p>`:''}"),
("const veToday=i=>{const k=fmtD(i),L=veK().filter(x=>x<=k)[0];if(!L)return'<p class=\"m\">Pas encore de veille ici. Elle s’affichera quand tes tâches programmées l’écriront dans la page.</p>';return(L!==k?`<p class=\"m\">Dernière veille reçue : ${frD(L)}.</p>`:'')",
 "const VOFF='<p class=\"m\">La veille quotidienne arrive seulement dans la page en ligne, le lien claude.ai ouvert dans Safari. Le fichier .html téléchargé ne peut pas la recevoir.</p>';\nconst veToday=i=>{const k=fmtD(i),L=veK().filter(x=>x<=k)[0];if(!L)return DBOK?'<p class=\"m\">La veille de ce matin n’est pas encore arrivée. Elle est écrite chaque jour entre 6 h 15 et 7 h 45.</p>':VOFF;return(L!==k?(DBOK?`<p class=\"m\">Celle de ce matin n’est pas encore arrivée. Voici la dernière, du ${frD(L)}.</p>`:VOFF):'')"),
("<p class=\"m\">Énergie et bâtiment, actualité, culture générale, travail. Écrite ici par tes tâches programmées.</p>`+",
 "<p class=\"m\">Chaque matin, trois tâches programmées l’écrivent ici : actualité, culture générale et une notion data vers 6 h 15 ; ton métier, énergie et bâtiment, vers 6 h 45 ; les offres d’emploi vers 7 h 45.</p>${DBOK?'':VOFF}`+"),
])
h=h.replace("const d=await claude.use('db');if(!d)return;","const d=await claude.use('db');if(!d)return;DBOK=true;",1)
h=R(h,[("const m=Object.assign({},VE0,n);","const m=Object.assign({},n);"),(".jump{display:flex;",".vg{display:inline-block;font-size:14px;font-style:italic;color:var(--bloc);margin-bottom:2px}.vi .vg+b{display:block}.vr{background:var(--soft);padding:6px 10px;border-left:3px solid var(--run);font-size:16px}\n.jump{display:flex;")])
open('plan9.js','w').write(p)
open('shell9.html','w').write(h)
