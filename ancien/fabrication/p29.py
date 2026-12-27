# --- suivi : articles en cours, « où j'en suis », statut des offres ---
p=RA(p,"const okE=d=>{const r={lu:{},kp:[],sr:{}};if(!d||typeof d!=='object')return r;","const okE=d=>{const r={lu:{},kp:[],sr:{},vu:{},of:{}};if(!d||typeof d!=='object')return r;\n Object.keys(d.vu||{}).filter(k=>DK.test(k)).sort().slice(-30).forEach(k=>{const a=(Array.isArray(d.vu[k])?d.vu[k]:[]).filter((x,q,A)=>/^[a-z0-9]{1,8}$/.test(x)&&A.indexOf(x)===q).slice(0,40).sort();if(a.length)r.vu[k]=a});\n Object.keys(d.of||{}).filter(k=>DI.test(k)).sort().slice(-300).forEach(k=>{if(/^[ipex]$/.test(d.of[k]))r.of[k]=d.of[k]});")
p=RA(p,"es:{lu:{},kp:[],sr:{}}};","es:{lu:{},kp:[],sr:{},vu:{},of:{}}};")
# libellé d'une ligne : lu, en cours, ou durée
p=RA(p,"const vRow=(k,x,lead)=>{const lu=vLu(k,x.i),hd=`<span class=\"vk\">${vTag(x)}<span>${lu?'✓ lu':vTime(x)}</span></span>`;","const vVu=(k,id)=>(ST.es.vu[k]||[]).indexOf(id)>=0&&!vLu(k,id);\nconst vRow=(k,x,lead)=>{const lu=vLu(k,x.i),hd=`<span class=\"vk\">${vTag(x)}<span${vVu(k,x.i)?' class=\"vec\"':''}>${lu?'✓ lu':vVu(k,x.i)?'● en cours':vTime(x)}</span></span>`;")
# carrière avec statuts
a=p.index(" if(VS==='of'){const D=K.filter(k=>k>=vAdd(T,-14)&&vOf(k).length)");b=p.index(" if(!K.length)return vSub()+`<h2>Veille</h2>`",a)
p=p[:a]+r""" if(VS==='of'){const A=vOfAll(),n=c=>A.filter(o=>(ST.es.of[o.k+'|'+o.x.i]||'a')===c).length,tn=vOf(T).length,F=[['t','Toutes',A.length-n('x')],['a','À voir',n('a')],['i','Intéressantes',n('i')],['p','Postulé',n('p')],['e','Entretien',n('e')],['x','Écartées',n('x')]],L=A.filter(o=>{const s=ST.es.of[o.k+'|'+o.x.i]||'a';return VOF==='t'?s!=='x':s===VOF});
  return vSub()+`<h2>Carrière</h2><p class="vst">${tn?`<b>${tn} offre${tn>1?'s':''}</b> ce matin.`:VE[T]&&VE[T].of?'Aucune nouvelle offre ce matin.':'La recherche de ce matin n’est pas encore arrivée.'} Donne un statut à chaque offre pour suivre où tu en es.</p><div class="xfr vof"><div class="xsc">${F.map(f=>`<button data-vofl="${f[0]}" aria-pressed="${VOF===f[0]}">${f[1]} <b>${f[2]}</b></button>`).join('')}</div></div>`
   +(L.length?L.map(o=>vOffer(o.k,o.x)).join(''):`<p class="m" style="margin-top:18px">Aucune offre dans cette liste.</p>`)+(DBOK?'':VOFF)}
"""+p[b:]
a=p.index("const vOffer=(k,x)=>{");b=p.index("\n",p.index("return`<details class=\"vit c-offres",a))
p=p[:a]+r"""let VOF='t';const VOS={a:'À voir',i:'Intéressante',p:'Postulé',e:'Entretien',x:'Écartée'};
const vOfAll=()=>{const T=fmtD(today),S={},o=[];veK().forEach(k=>{if(k>=vAdd(T,-30)||Object.keys(ST.es.of).some(z=>z.indexOf(k+'|')===0))vOf(k).forEach(x=>{const id=k+'|'+x.i,dk=(x.t||'').toLowerCase();if(S[dk]||(k<vAdd(T,-30)&&!ST.es.of[id]))return;S[dk]=1;o.push({k,x})})});const R={e:0,p:1,i:2,a:3,x:4};return o.sort((a,b)=>(R[ST.es.of[a.k+'|'+a.x.i]||'a']-R[ST.es.of[b.k+'|'+b.x.i]||'a'])||(a.k<b.k?1:a.k>b.k?-1:0))};
const vOffer=(k,x)=>{const key='IT'+k+x.i,id=k+'|'+x.i,s=ST.es.of[id]||'a';
 return`<details class="vit c-offres s-${s}" data-dk="${key}"${OP[key]?' open':''}><summary><span class="vk">${vTag(x)}<span class="vob s-${s}">${VOS[s]}</span></span><b>${esc(x.t)}</b>${x.n?`<span class="vsr">${esc(x.n)}</span>`:''}</summary><div class="vib"><div class="vt">${vBody(x)}</div>${x.u?`<a class="vol" href="${esc(x.u)}" target="_blank" rel="noopener noreferrer">Voir l’offre</a>`:''}<p class="vs2">${x.s?`Repérée sur : ${esc(x.s)} · `:''}reçue le ${frDL(k).toLowerCase()}</p><p class="vos"><b>Où j’en suis</b></p><div class="ch vosc">${['a','i','p','e','x'].map(c=>`<button data-vof="${id}" data-vv="${c}" aria-pressed="${s===c}">${VOS[c]}</button>`).join('')}</div></div></details>`};"""+p[b:]
# sous-onglet : nombre d'offres à voir
p=RA(p,"no=vOf(T).filter(x=>!vLu(T,x.i)).length;return`<div class=\"sub vsb\">","no=vOfAll().filter(o=>!ST.es.of[o.k+'|'+o.x.i]).length;return`<div class=\"sub vsb\">")
# carte « Où j'en suis » sous l'en-tête de l'édition
a=p.index(" const cs=VC.filter(c=>c[0]!=='offres'&&all.some(x=>x.c===c[0])),nq2=")
p=p[:a]+r""" const W7=K.filter(z=>z!==k&&z>=vAdd(T,-7)),late=W7.reduce((s,z)=>s+vEd(z).filter(x=>!vLu(z,x.i)).length,0),lateK=W7.filter(z=>vEd(z).some(x=>!vLu(z,x.i))).pop(),EC=[];K.filter(z=>z>=vAdd(T,-7)).forEach(z=>vEd(z).forEach(x=>{if(vVu(z,x.i))EC.push(z+'|'+x.i)}));
 const nov=vOfAll().filter(o=>!ST.es.of[o.k+'|'+o.x.i]).length,sk9=vStreak(),tile=(n,t,at,on)=>`<button class="vti${n&&on?' on':''}" ${at}${n?'':' disabled'}><b>${n}</b><span>${t}</span></button>`;
 const suivi=`<section class="vsu"><p class="vsut"><b>Où j’en suis</b><span>${sk9?sk9+' jour'+(sk9>1?'s':'')+' d’affilée':'Lis un sujet pour lancer ta série'}</span></p><div class="vtis">${tile(EC.length,'en cours',EC.length?`data-vres="${EC[0]}"`:'',1)}${tile(late,'à rattraper',lateK?`data-vday="${lateK}"`:'')}${tile(due.length,'à réviser','data-vs="quiz"',1)}${tile(nov,'offres à voir','data-vs="of"',1)}</div></section>`;
"""+p[a:]
p=RA(p," return vSub()+hd+(sk>1?`<p class=\"vsk\">Série en cours : <b>${sk} jours</b> d’affilée.</p>`:'')+tools+body"," return vSub()+hd+suivi+tools+body")
open('plan9.js','w').write(p)
h=RA(h," if(t.va!==undefined){VAR9=t.va||null;draw();top();return}"," if(t.va!==undefined){VAR9=t.va||null;if(VAR9&&(ST.es.vu[VD]||[]).indexOf(VAR9)<0&&!vLu(VD,VAR9)){const k9=VD,id9=VAR9;vSet(e=>{const a=(e.vu[k9]||[]).slice();a.push(id9);e.vu[k9]=a})}else draw();top();return}\n if(t.vres){const z=t.vres.split('|');VD=z[0];VAR9=z[1];VS='ed';draw();top();return}\n if(t.vofl){VOF=t.vofl;const y=scrollY;draw();scrollTo(0,y);return}\n if(t.vof){const id9=t.vof,c9=t.vv;vSet(e=>{if(c9==='a')delete e.of[id9];else e.of[id9]=c9});return}")
CSS=r"""
/* suivi de la veille et des offres */
.vsb{overflow-x:auto;-webkit-overflow-scrolling:touch;flex-wrap:nowrap}.vsb::-webkit-scrollbar{display:none}.vsb button{white-space:nowrap;flex:none}
.vec{color:var(--bloc);font-weight:600}
.vsu{background:var(--card);border-radius:var(--r);box-shadow:var(--sh1);padding:14px 12px 12px;margin:14px 0 4px}.vsut{display:flex;justify-content:space-between;align-items:baseline;margin:0 4px 10px}.vsut b{font:700 12px/1 var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--mut)}.vsut span{font-size:13px;color:var(--mut)}
.vtis{display:flex}.vti{flex:1 1 0;padding:8px 2px;border-radius:12px;text-align:center}.vti b{display:block;font:700 24px/1 var(--sans);color:var(--ink)}.vti span{display:block;font:500 11.5px/1.2 var(--sans);color:var(--mut);margin-top:5px}.vti.on{background:var(--soft)}.vti.on b{color:var(--bloc)}.vti:disabled{opacity:.45}
.vof{margin:12px -16px 8px}.vof .xsc b{font-weight:700;margin-left:3px}
.vob{font:700 11px/1 var(--sans);font-style:normal;letter-spacing:.03em;border-radius:20px;padding:4px 8px;background:var(--soft);color:var(--mut)}.vob.s-i{background:#f3e2b3;color:#5a3d00}.vob.s-p{background:#cfe3e6;color:#123c47}.vob.s-e{background:#d6e8cf;color:#1f4a17}.vob.s-x{background:none;border:1px solid var(--line);text-decoration:line-through}
.vit.s-x>summary b{color:var(--mut);font-weight:500}.vos{margin-top:14px!important;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}.vosc{margin-top:6px}.vosc button{min-height:38px;padding:0 12px;font-size:13.5px}
"""
i=h.rindex('</style>');h=h[:i]+CSS+h[i:]
h=_re.sub(r"Version du \d+ [a-zéû]+, \d+ h \d+",VER17,h)
open('shell9.html','w').write(h)
