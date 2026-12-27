# --- page Exos en deux onglets, en-tête compact, lecteur sans voix ---
i=p.index("exos(){favSeq()");j=p.index("};\nconst PV=")
p=p[:i]+r"""exos(){favSeq();const seg=`<div class="seg xms"><button data-xm="seq" aria-pressed="${XM==='seq'}">Enchaînements</button><button data-xm="ex" aria-pressed="${XM==='ex'}">Exercices</button></div>`;
 if(XM==='seq')return`<h2>Exercices</h2>${seg}<p class="m xhint">Touche une carte : tu vois le détail, puis tu lances.</p>${seqRows()}`;
 const all=Object.keys(X).filter(k=>TG[k]),L=all.filter(k=>(!FQ||(FQ==='fav'?ST.fv[k]:TG[k].o.includes(FQ)))&&(!FW||TG[k].m.includes(FW))&&(!XS||(SETS[XS]||[]).includes(k)));
 const row=(t,A,key,val)=>`<div class="xfr"><span>${t}</span><div class="xsc">${A.map(o=>`<button data-${key}="${o[0]}" aria-pressed="${val===o[0]}">${o[1]}</button>`).join('')}</div></div>`;
 const head=`<h2>Exercices</h2>${seg}${row('Objectif',OBJ,'fo',FQ)}${row('Matériel',MAT,'fm',FW)}`;
 if(FQ||FW||XS){if(XS&&SETS[XS])L.sort((a,b)=>SETS[XS].indexOf(a)-SETS[XS].indexOf(b));return head+`<p class="m xcnt">${XS&&SETS[XS]?`<b>${plN(XS)}</b> · `:''}${L.length} exercice${L.length>1?'s':''} · <button class="lnk" data-fo="" data-fm="">Tout afficher</button></p><div class="xll">${L.map(xlRow).join('')||'<p class="m">Aucun exercice avec ces critères.</p>'}</div>`}
 const F={};all.forEach(k=>{const f=xFam(k);(F[f]=F[f]||[]).push(k)});
 return head+FAMS.slice(1).map(f=>f[0]).concat(['Autres exercices']).filter(f=>F[f]).map(f=>`<button class="xgh" data-xg="${f}" aria-expanded="${XG===f}"><b>${f}</b><span>${F[f].length}</span><i class="cv"></i></button>${XG===f?`<div class="xll">${F[f].map(xlRow).join('')}</div>`:''}`).join('')}"""+p[j:]
a="const seqRows=()=>";i=p.index(a);j=p.index("\n",i)
p=p[:i]+r"""const seqRows=()=>FAMS.map((f,fi)=>{const K=f[1].filter(k=>SETS[k]);return K.length?`<p class="fam">${f[0]}</p><div class="sqr">${K.map(k=>`<button class="sqc f${fi}" data-pl="${k}" data-plf="1"><i class="sqi">${thumb(SETS[k][0],lv(SETS[k][0]))}<em class="sqp"></em></i><b>${plN(k)}</b><span>${seqEst(k)} min · ${seqMat(k)}</span><span class="sqe">${SETS[k].map(x=>X[x].n).join(' · ')}</span></button>`).join('')}</div>`:''}).join('');
let XM='seq',XS='',XG='';
const xFam=k=>{for(let i=1;i<FAMS.length;i++)if(FAMS[i][1].some(s=>SETS[s]&&SETS[s].includes(k)))return FAMS[i][0];return STR[k]||/^r(mol|qua|fes|tho)$/.test(k)?'Étirements et rouleau':'Autres exercices'};
const xlBody=k=>{const x=gx(k,lv(k)),w=P[clamp(today)].w,inS=GR.filter(g=>SETS[g[0]]&&g[0]!=='fav'&&SETS[g[0]].includes(k)).map(g=>plN(g[0]));
 return`<div class="bg">${big(k,lv(k))}</div>${legend(k)}<p class="how">${lv(k)?`<i>${x.t}.</i> `:''}${x.s}</p><p class="xlm"><b>${dose(k,w)}</b>${inS.length?' · dans '+inS.slice(0,3).join(', '):''}</p><button class="xfv" data-fv="${k}" aria-pressed="${!!ST.fv[k]}">${ST.fv[k]?'♥ Dans mes préférés':'♡ Ajouter à mes préférés'}</button><details data-dk="XA${k}"${OP['XA'+k]?' open':''}><summary>Anatomie, variantes</summary>${fiche(k)}${vseg(k)}</details>`};
const xlRow=k=>{const o=!!OP['XL'+k],N={ela:'élastique',pot:'poteau',cha:'chaise',rou:'rouleau',sal:'barre',sol:'sans matériel'};
 return`<details class="xl" data-dk="XL${k}" data-xk="${k}"${o?' open':''}><summary><span class="pth">${thumb(k,lv(k))}</span><span class="xln"><b>${X[k].n}${ST.fv[k]?' <i class="xh">♥</i>':''}</b><span>${((TG[k]||{}).m||[]).map(z=>N[z]||z).join(', ')}</span></span><i class="cv"></i></summary><div class="xlb">${o?xlBody(k):''}</div></details>`};"""+p[j:]
p=R(p,[
("const draw=()=>{const f=v==='seance'||v==='exo';$('main').innerHTML=V[v]();","const draw=()=>{const f=v==='seance'||v==='exo';document.documentElement.setAttribute('data-v',v);$('main').innerHTML=V[v]();"),
("const vox=t=>{if(!PO.v)return;","const vox=t=>{return;"),
("${ob('b','Bips')}${ob('v','Voix')}${ob('k','Écran allumé')}","${ob('b','Bips')}${ob('k','Écran allumé')}"),
("</ol><div class=\"pop\">","</ol><button class=\"lnk pfi\" data-pl=\"fiches\">Voir les fiches de ces exercices</button><div class=\"pop\">"),
(" if(PY.ph==='intro'){if(a==='go')plBegin();"," if(PY.ph==='intro'){if(a==='fiches'){const k=PY.sk;plClose();XM='ex';XS=k;FQ='';FW='';v='exos';draw();scrollTo(0,0);return}if(a==='go')plBegin();"),
("<p class=\"m pli\">En plein écran : décompte, bips, voix et aperçu de l’exercice suivant.</p>","<p class=\"m pli\">En plein écran : décompte, bips et aperçu de l’exercice suivant.</p>"),
])
open('plan9.js','w').write(p)
h=R(h,[
(" if(t.fo!==undefined||t.fm!==undefined){if(t.fo!==undefined&&t.fm!==undefined){FQ='';FW=''}else"," if(t.xm){XM=t.xm;XS='';draw();return}\n if(t.xg){const y=scrollY;XG=XG===t.xg?'':t.xg;draw();scrollTo(0,y);return}\n if(t.fo!==undefined||t.fm!==undefined){const SL=[].map.call(document.querySelectorAll('.xsc'),e=>e.scrollLeft);setTimeout(()=>[].forEach.call(document.querySelectorAll('.xsc'),(e,i)=>{e.scrollLeft=SL[i]||0}),0);if(t.fo!==undefined&&t.fm!==undefined){FQ='';FW='';XS=''}else"),
("addEventListener('toggle',e=>{const k=e.target.dataset&&e.target.dataset.dk;if(k)OP[k]=e.target.open},true);","addEventListener('toggle',e=>{const d=e.target.dataset,k=d&&d.dk;if(k)OP[k]=e.target.open;if(d&&d.xk&&e.target.open){const b=e.target.querySelector('.xlb');if(b&&!b.innerHTML)b.innerHTML=xlBody(d.xk)}},true);"),
])
CSS=r"""
/* en-tête compact, page Exos en deux onglets */
header{overflow:hidden}#ridge{display:none!important}html[data-v=jour] #ridge{display:block!important;margin:-12px 0 -30px}
.top{padding-bottom:10px}html[data-v=jour] .top{padding-bottom:0}
.xms{margin:12px 0 2px;max-width:none}.xms button{min-height:42px}.xhint{font-size:14px;margin-top:12px}
.sqc{display:block;text-align:left;padding:0 0 14px;-webkit-appearance:none}.sqi{position:relative}.sqi svg{-webkit-transform:scale(1.45);transform:scale(1.45)}
.sqp{position:absolute;right:10px;bottom:10px;width:36px;height:36px;border-radius:50%;background:var(--ink);display:flex;align-items:center;justify-content:center;box-shadow:0 4px 10px rgba(30,36,34,.25)}.sqp::after{content:'';border-left:11px solid #fff;border-top:7px solid transparent;border-bottom:7px solid transparent;margin-left:3px}
.sqc b{display:block;font:600 16px/1.25 var(--sans);padding:11px 14px 0}.sqc>span{display:block;font:13px/1.4 var(--sans);color:var(--mut);padding:3px 14px 0}.sqc>.sqe{font-size:12.5px;color:#7d8078}
.xfr{display:flex;align-items:center;margin:10px -16px 0;padding-left:16px}.xfr>span{flex:none;width:72px;font:600 13px var(--sans);color:var(--mut)}
.xsc{display:flex;overflow-x:auto;-webkit-overflow-scrolling:touch;padding:2px 16px 2px 0;flex:1 1 auto}.xsc::-webkit-scrollbar{display:none}
.xsc button{flex:none;white-space:nowrap;font:500 14px var(--sans);border:1px solid var(--line);background:var(--card);border-radius:20px;min-height:38px;padding:0 13px;margin-right:6px}.xsc [aria-pressed=true]{background:var(--ink);color:#fff;border-color:var(--ink)}
.xcnt{margin:16px 2px 4px;font-size:14px}.xcnt b{color:var(--ink)}
.xgh{display:flex;align-items:center;width:100%;text-align:left;background:var(--card);border-radius:var(--r);box-shadow:var(--sh1);padding:0 14px;min-height:58px;margin-top:10px}.xgh b{flex:1 1 auto;font:600 17px var(--sans)}.xgh span{font:500 13px var(--sans);background:var(--soft);border-radius:20px;padding:4px 9px;color:var(--mut)}
.xgh[aria-expanded=true] .cv::before{-webkit-transform:rotate(-90deg);transform:rotate(-90deg)}.xgh:first-of-type{margin-top:16px}
.xll{margin:4px 2px 6px}details.xl{border-bottom:1px solid var(--line)}details.xl>summary{display:flex;align-items:center;min-height:72px;list-style:none;padding:6px 0;font-style:normal;color:var(--ink)}details.xl>summary::-webkit-details-marker{display:none}
.xln{flex:1 1 auto;display:block}.xln b{display:block;font:600 16px/1.25 var(--sans)}.xln span{display:block;font:13px/1.3 var(--sans);color:var(--mut);margin-top:2px}.xh{color:var(--bloc);font-style:normal}
.xlb{padding:2px 0 18px}.xlb:empty{display:none}.xlm{font-size:14px;color:var(--mut);margin-top:8px}.xlm b{color:var(--ink)}
.xfv{margin:10px 0 4px;min-height:40px;padding:0 14px;border:1.5px solid var(--line);border-radius:20px;font:600 14px var(--sans)}.xfv[aria-pressed=true]{color:var(--bloc);border-color:var(--bloc)}
.pfi{display:block;margin-top:12px}
"""
i=h.rindex('</style>');h=h[:i]+CSS+h[i:]
h=_re.sub(r"Version du \d+ [a-zéû]+, \d+ h \d+",VER17,h)
open('shell9.html','w').write(h)
