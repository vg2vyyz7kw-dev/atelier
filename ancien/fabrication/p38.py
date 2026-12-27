# --- rendre visibles les parcours et les listes : cartes sur l'accueil, adresses directes #listes et #parcours ---
p=RA(p,"v=({sport:'jour',veille:'veille',offres:'job'})[(location.hash||'').slice(1)]||'fil'","v=({sport:'jour',veille:'veille',offres:'job',listes:'veille',parcours:'veille',biblio:'veille',quiz:'veille'})[(location.hash||'').slice(1)]||'fil'")
p=RA(p,"VM='lecture',VS='ed',","VM='lecture',VS=({listes:'kp',parcours:'arch',biblio:'arch',quiz:'quiz'})[(location.hash||'').slice(1)]||'ed',")
p=RA(p," {let c='';try{if(DFJ){",r""" if(PRC&&Array.isArray(PRC.parcours)&&PRC.pistes){const rows=Object.keys(PRC.pistes).map(ps=>{const A=PRC.parcours.filter(q=>q&&q.piste===ps&&Array.isArray(q.lecons)&&q.lecons.length),cur=A.filter(q=>q.lecons[q.lecons.length-1].date>=T)[0];if(!cur)return'';const l=cur.lecons.filter(z=>z&&z.date>=T)[0];if(!l)return'';return`<span class="fpl"><i class="k-${ps==='corps'?'dessin':'veille'}">${esc(PRC.pistes[ps].nom)} · ${esc(cur.nom)}</i><b>${esc(l.titre)}</b><span class="m">Leçon ${+l.n||1} sur ${cur.lecons.length} · ${l.date===T?'aujourd’hui':frDL(l.date).toLowerCase()}</span></span>`}).join('');
  if(rows)o+=`<p class="titre-m">Apprendre · tes parcours</p><button class="fil" data-vgo2="arch"><span class="vk"><span class="vg k-veille">Parcours</span><span>une leçon par semaine</span></span>${rows}</button>`}
 {let c='';try{if(DFJ){""")
p=RA(p,"sur 100</span>`:''}</button>`}\n return o};",r"""sur 100</span>`:''}</button>`}
 {const L=ST.es.li,ec=L.filter(z=>z.s==='c')[0],nb=L.filter(z=>z.s!=='f').length,nn=Object.keys(ST.es.no).length;
  o+=`<p class="titre-m">Tes listes</p><button class="fil" data-vgo2="kp"><span class="vk"><span class="vg k-offres">Listes</span><span>${L.length?nb+' à lire ou à voir':'livres, films, séries'}${nn?' · '+nn+' note'+(nn>1?'s':''):''}</span></span><b>${ec?'En cours : '+esc(ec.t):L.length?esc(L[L.length-1].t):'Ta liste est vide'}</b><span class="m">${L.length?'Livres, films, séries, podcasts, et tes notes de lecture.':'Ajoute un livre ou un film, ou pioche dans « Pour aller plus loin » à la fin d’un article.'}</span></button>`}
 return o};""")
open('plan9.js','w').write(p)
h=RA(h," if(t.lkf!==undefined){"," if(t.vgo2){v='veille';VS=t.vgo2;VAR9=null;VBT='';VBQ='';draw();scrollTo(0,0);return}\n if(t.lkf!==undefined){")
h=RA(h,"PRC=d;if(v==='veille'&&VS==='arch'){","PRC=d;if(v==='fil'||v==='veille'&&VS==='arch'){")
CSS="""
.fpl{display:block;margin-top:12px;padding-top:11px;border-top:1px solid var(--line)}.vk+.fpl{border-top:0;padding-top:0;margin-top:8px}.fpl i{display:block;font:700 11.5px/1.2 var(--sans);letter-spacing:.08em;text-transform:uppercase;font-style:normal}.fil .fpl b{margin-top:3px;font-size:19px;line-height:1.2}.fil .fpl .m{margin-top:2px;font:500 13.5px/1.3 var(--sans);color:var(--mut)}
"""
i=h.rindex('</style>');h=h[:i]+CSS+h[i:]
open('shell9.html','w').write(h)
