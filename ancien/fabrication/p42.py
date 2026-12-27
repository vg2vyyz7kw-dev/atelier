# --- Apprendre (ex-Veille) : leçons à venir ouvrables ; listes avec image, « recommandé par » et notes libres ---
# 1. nom de la mini-appli
p=p.replace('<span class="vg k-veille">Veille</span>','<span class="vg k-veille">Édition</span>')
p=RA(p,"<h2>Veille</h2>","<h2>Édition du jour</h2>")
h=h.replace('<span class="mp">','<span class="mp">',1)
# 2. état : image, recommandé par, notes libres
p=RA(p,"n:typeof z.n==='string'?z.n.slice(0,280):'',","n:typeof z.n==='string'?z.n.slice(0,1500):'',r:typeof z.r==='string'?z.r.slice(0,80):'',im:typeof z.im==='string'&&/^https:\\/\\/(covers\\.openlibrary\\.org|upload\\.wikimedia\\.org)\\/[^\\s\"'<>]+$/.test(z.im)?z.im:'',")
# 3. carte de liste
i=p.index("const liCard=z=>");j=p.index("\n",i)
p=p[:i]+r"""const liCard=z=>`<div class="lic ls-${z.s}${z.im?' lim':''}">${z.im?`<img class="lcv" src="${esc(z.im)}" alt="" loading="lazy" onerror="this.remove()">`:''}<p class="lik"><span>${LKN[z.k]}</span>${z.s==='f'?'<i>✓ fini</i>':z.s==='c'?'<i>en cours</i>':''}</p><h3>${esc(z.t)}</h3>${z.a||z.y?`<p class="m">${esc(z.a)}${z.a&&z.y?' · ':''}${z.y||''}</p>`:''}${z.w?`<p class="liw">${esc(z.w)}</p>`:''}<div class="seg lis">${['e','c','f'].map(s=>`<button data-lst="${z.i}" data-ls="${s}" aria-pressed="${z.s===s}">${LST[s]}</button>`).join('')}</div><label class="llb">Recommandé par</label><input class="lav" data-lre="${z.i}" maxlength="80" placeholder="Recommandé par…" value="${esc(z.r)}"><label class="llb">Tes notes</label><textarea class="lav lno" data-lav="${z.i}" rows="3" maxlength="1500" placeholder="Tes notes : ce que tu en penses, une citation, où tu l’as vu…">${esc(z.n)}</textarea><div class="lif">${lArt(z.o)?`<button class="lnk" data-lop="${z.o}">D’où ça vient</button>`:z.im?'<span></span>':`<button class="lnk" data-lim="${z.i}">Chercher une image</button>`}<button class="lnk" data-ldel="${z.i}">Retirer</button></div></div>`;
/* image libre ou publique : couverture Open Library pour un livre, image de Wikipédia sinon */
const lImg=id=>{const z=ST.es.li.filter(y=>y.i===id)[0];if(!z||z.im)return;const put=u=>{if(u)liSave(e=>{e.li.forEach(y=>{if(y.i===id)y.im=u})});if(v==='veille'&&VS==='kp'){const y=scrollY;draw();scrollTo(0,y)}};
 const wiki=(lang,t)=>fetch('https://'+lang+'.wikipedia.org/api/rest_v1/page/summary/'+encodeURIComponent(t.replace(/ /g,'_'))).then(r=>r.ok?r.json():null).then(d=>d&&d.thumbnail&&/^https:\/\/upload\.wikimedia\.org\//.test(d.thumbnail.source)?d.thumbnail.source:'').catch(()=>'');
 const wk=()=>wiki('fr',z.t).then(u=>u||wiki('en',z.t));
 if(z.k==='livre')fetch('https://openlibrary.org/search.json?limit=1&fields=cover_i&title='+encodeURIComponent(z.t)+(z.a?'&author='+encodeURIComponent(z.a):'')).then(r=>r.ok?r.json():null).then(d=>{const c=d&&d.docs&&d.docs[0]&&d.docs[0].cover_i;return c?'https://covers.openlibrary.org/b/id/'+(+c)+'-M.jpg':wk()}).catch(()=>wk()).then(put);
 else wk().then(put)};
"""+p[j+1:]
p=RA(p,"""<input id="ln-a" maxlength="80" placeholder="Auteur ou réalisateur (facultatif)" aria-label="Auteur ou réalisateur">""","""<input id="ln-a" maxlength="80" placeholder="Auteur ou réalisateur (facultatif)" aria-label="Auteur ou réalisateur"><input id="ln-r" maxlength="80" placeholder="Recommandé par (facultatif)" aria-label="Recommandé par">""")
p=RA(p,"else if(t.dataset.lav){const id=t.dataset.lav,val=t.value;liSave(e=>{e.li.forEach(z=>{if(z.i===id)z.n=val})})}","else if(t.dataset.lav){const id=t.dataset.lav,val=t.value;liSave(e=>{e.li.forEach(z=>{if(z.i===id)z.n=val})})}else if(t.dataset.lre){const id=t.dataset.lre,val=t.value;liSave(e=>{e.li.forEach(z=>{if(z.i===id)z.r=val})})}")
# 4. leçons à venir : ouvrables
p=RA(p,"""`<div class="prl at"><i>${+l.n||''}</i><span><b>${esc(l.titre)}</b><span class="m">${DK.test(l.date)?(l.date<T?'parue le '+frD(l.date):frDL(l.date)):''}</span></span></div>`""",
"""`<details class="prl at"><summary><i>${+l.n||''}</i><span><b>${esc(l.titre)}</b><span class="m">${DK.test(l.date)?(l.date<T?'parue le '+frD(l.date):frDL(l.date)):''}</span></span></summary><p class="prd">${l.date<T?'Cette leçon est parue avant les éditions gardées sur ce téléphone. Tu la retrouves dans la bibliothèque, étagère du thème.':'Elle arrivera dans l’édition du '+frDL(l.date).toLowerCase()+' : environ 7 minutes de lecture, un schéma, deux notions à réviser, une observation à faire et une référence pour aller plus loin.'}</p></details>`""")
open('plan9.js','w').write(p)
h=RA(h," if(t.lnew){const K9=$('ln-k'),T8=$('ln-t'),A9=$('ln-a'),tt=T8?T8.value.trim():'';if(!tt){if(T8)T8.focus();return}const r9={k:K9?K9.value:'livre',t:tt,a:A9?A9.value.trim():''},id9=lId(r9),T9=fmtD(today);vSet(e=>{if(!e.li.some(z=>z.i===id9))e.li.push({i:id9,k:r9.k,t:r9.t,a:r9.a,y:0,w:'',u:'',s:'e',n:'',o:'',d:T9})});return}",
" if(t.lim){lImg(t.lim);return}\n if(t.lnew){const K9=$('ln-k'),T8=$('ln-t'),A9=$('ln-a'),R9=$('ln-r'),tt=T8?T8.value.trim():'';if(!tt){if(T8)T8.focus();return}const r9={k:K9?K9.value:'livre',t:tt,a:A9?A9.value.trim():''},id9=lId(r9),T9=fmtD(today),rc=R9?R9.value.trim():'';vSet(e=>{if(!e.li.some(z=>z.i===id9))e.li.push({i:id9,k:r9.k,t:r9.t,a:r9.a,y:0,w:'',u:'',s:'e',n:'',r:rc,o:'',d:T9})});lImg(id9);return}")
h=RA(h,"vSet(e=>{if(!e.li.some(z=>z.i===id9))e.li.push({i:id9,k:r9.k,t:r9.t,a:r9.a,y:r9.y,w:r9.w,u:r9.u,s:'e',n:'',o:o9,d:T9})})}return}","vSet(e=>{if(!e.li.some(z=>z.i===id9))e.li.push({i:id9,k:r9.k,t:r9.t,a:r9.a,y:r9.y,w:r9.w,u:r9.u,s:'e',n:'',o:o9,d:T9})});lImg(id9)}return}")
CSS="""
.lcv{float:left;width:68px;height:100px;margin:0 14px 6px 0;object-fit:cover;border-radius:6px;box-shadow:var(--sh1);background:var(--soft)}.lim .lis{clear:both}
.llb{display:block;margin:12px 2px 0;font:700 11.5px/1 var(--sans);letter-spacing:.08em;text-transform:uppercase;color:var(--mut)}.llb+.lav{margin-top:6px}.lno{min-height:78px;resize:vertical;line-height:1.4}
details.prl{display:block;padding:0}details.prl>summary{display:flex;align-items:center;padding:10px 0;list-style:none;cursor:pointer}details.prl>summary::-webkit-details-marker{display:none}details.prl[open]{opacity:1}.prd{margin:0 0 12px 42px;font-size:15.5px;line-height:1.45;color:var(--mut)}
"""
i=h.rindex('</style>');h=h[:i]+CSS+h[i:]
open('shell9.html','w').write(h)
p=RA(p,"(a==='fil'?'':'#'+a)","(a==='fil'?'':'#'+(a==='veille'?({kp:'listes',arch:'biblio',quiz:'quiz'})[VS]||'veille':a==='sport'&&v==='cuisine'?'cuisine':a))")
open('plan9.js','w').write(p)
