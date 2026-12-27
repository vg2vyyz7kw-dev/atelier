# --- Plan : semaine lisible, « adapter » déplacé sur la journée ; Veille : rubriques et articles ---
def RA(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:70]); return s.replace(a,b)
# 1. plan / semaine
p=RA(p,"+(pilot(cur)?`<h3 style=\"margin:0 0 10px\">Adapter ${rel(cur)?rel(cur).toLowerCase():'le '+J[day(cur).getDay()]+' '+day(cur).getDate()}</h3>`+pilot(cur):'')+modV(w)+tots(w)+'<div class=\"wk\">'","+tots(w)+'<h3 class=\"dh\">Jour par jour</h3><div class=\"wk\">'")
p=RA(p,"+'</div><p class=\"leg m\">Le dimanche, écris « bilan » à Claude","+'</div>'+modV(w)+'<p class=\"leg m\">Pour adapter une journée (fatigue, douleur, pas fait), ouvre-la puis « Adapter cette journée » en bas. Le dimanche, écris « bilan » à Claude")
p=RA(p,"<section class=\"pil\"><p><b>Semaine modifiée</b></p><ul class=\"li\">","<h3 class=\"dh\">Changements cette semaine</h3><section class=\"pil chg\"><ul class=\"li\">")
p=RA(p," return(y?`<section class=\"pil hot\">"," return[(y?`<section class=\"pil hot\">")
p=RA(p,"const pilot=i=>{const p=P[i];if(p.f==='race')return'';","const pilot=i=>{const p=P[i];if(p.f==='race')return['',''];")
p=RA(p,"<button class=\"lnk\" data-set=\"m\" data-val=\"douleur\">Adapter aujourd’hui</button></section>`:'')+(a||b||c?","<button class=\"lnk\" data-set=\"m\" data-val=\"douleur\">Adapter aujourd’hui</button></section>`:''),(a||b||c?")
p=RA(p,"<p class=\"m\" id=\"sync\">${SY}</p></section>`:'')};","<p class=\"m\" id=\"sync\">${SY}</p></section>`:'')]};")
p=RA(p,"+`<h3 class=\"dh\">Corps</h3>`+(WN[p.w-1]||[])","+pilot(cur)[0]+`<h3 class=\"dh\">Corps</h3>`+(WN[p.w-1]||[])")
p=RA(p," +`<p class=\"ft2\"><button class=\"lnk\" data-v=\"sem\">Fatigué, une douleur, ou un jour à déplacer ?</button></p>`},"," +(pilot(cur)[1]?fold('A'+cur,icx('adj'),cur===today?'Adapter ma journée':'Adapter cette journée',({fatigue:'Fatigué',douleur:'Douleur'})[sj(cur).m]||(kOf(cur)==='n'?'Pas fait':''),pilot(cur)[1]):'')},")
p=RA(p,"${{tip:'<path d=\"M9 18h6M10 21h4M","${{adj:'<path d=\"M4 7h10M18 7h2M4 17h2M10 17h10\"/><circle cx=\"16\" cy=\"7\" r=\"2\"/><circle cx=\"8\" cy=\"17\" r=\"2\"/>',tip:'<path d=\"M9 18h6M10 21h4M")
# 2. veille : rubriques et articles
i=p.index("const veTab=()=>{const K=veK(),T=fmtD(today);")
p=p[:i]+r"""let VAR9=null;
const vRow=(k,x,lead)=>{const lu=vLu(k,x.i),hd=`<span class="vk">${vTag(x)}<span>${lu?'✓ lu':vTime(x)}</span></span>`;
 return lead?`<button class="va1 c-${x.c}${lu?' lu':''}" data-va="${x.i}">${hd}<b>${esc(x.t)}</b>${x.r?`<span class="vsr">${esc(x.r)}</span>`:''}<i class="vgo2">Lire l’article ›</i></button>`:`<button class="va2 c-${x.c}${lu?' lu':''}" data-va="${x.i}">${hd}<b>${esc(x.t)}</b></button>`};
const vArt=(k,x)=>{const L=vEd(k).filter(z=>!VT[z.c]),q=L.map(z=>z.i).indexOf(x.i),nx=L[q+1],pv=L[q-1],lu=vLu(k,x.i),c=VC.filter(z=>z[0]===x.c)[0];
 return`<div class="vab"><button class="lnk" data-va="">‹ ${frDL(k)}</button><span>${q+1} sur ${L.length}</span></div><article class="vart c-${x.c}"><p class="vak">${vIc(x.c)}<b>${c?c[1]:''}</b>${x.g?`<span>${esc(x.g)}</span>`:''}</p><h2>${esc(x.t)}</h2><p class="vam">${vTime(x)} de lecture${x.s?' · '+esc(x.s):''}</p>${x.r?`<p class="vch">${esc(x.r)}</p>`:''}${x.n?`<p class="vn">${esc(x.n)}</p>`:''}${vViz(x.v)}<div class="vt">${vBody(x)}</div>${x.m?`<p class="vmn"><b>Pour t’en souvenir</b>${esc(x.m)}</p>`:''}${x.p?`<p class="vp"><b>Prendre du recul</b>${esc(x.p)}</p>`:''}${x.q?vOp('vq','Q'+k+x.i,`<b>Teste-toi.</b> ${esc(x.q)}`,`<p>${esc(x.a)}</p>`):''}${vSrc(x)}</article><div class="vaf"><button class="cta" data-vnx="${x.i}" data-vk="${k}" data-vto="${nx?nx.i:''}">${lu?'':'Lu · '}${nx?'article suivant ›':'retour à l’édition'}</button><div class="vx"><button data-vkp="${x.i}" data-vk="${k}" aria-pressed="${vKp(k,x.i)}">${vKp(k,x.i)?'★ Gardé':'☆ Garder'}</button>${lu?`<button data-vlu="${x.i}" data-vk="${k}" aria-pressed="true">✓ Lu</button>`:''}${pv?`<button data-va="${pv.i}">‹ Précédent</button>`:''}</div></div>`};
"""+p[i:]
p=RA(p," if(VS==='quiz'){const A=L.filter(x=>x.q),B=due.filter"," if(VS==='ed'&&VAR9){const ax=all.filter(z=>z.i===VAR9)[0];if(ax)return vArt(k,ax);VAR9=null}\n if(VS==='quiz'){const A=L.filter(x=>x.q),B=due.filter")
p=RA(p,"const tools=`<div class=\"vtl\"><button class=\"lnk\" data-vfa=\"1\">Tout déplier</button><button class=\"lnk\" data-vfa=\"0\">Tout replier</button>${vOp(","const tools=`<div class=\"vtl\">${vOp(")
a=p.index(" const body=cs.filter(c=>!VT[c[0]]).map(c=>{const Lc=L.filter(x=>x.c===c[0])");b=p.index("  +(L.length?'':'<p class=\"m\" style=\"margin-top:20px\">Toutes les rubriques sont masquées.",a)
p=p[:a]+r""" const body=cs.filter(c=>!VT[c[0]]).map(c=>{const Lc=L.filter(x=>x.c===c[0]),nl=Lc.filter(x=>vLu(k,x.i)).length;return`<section class="vru c-${c[0]}"><h3 class="vrh">${vIc(c[0])}<b>${c[1]}</b><span>${Lc.length} sujet${Lc.length>1?'s':''} · ${vMin(Lc)} min${nl?' · '+nl+' lu'+(nl>1?'s':''):''}</span></h3><div class="vrc">${Lc.map((x,j)=>vRow(k,x,j===0)).join('')}</div></section>`}).join('')
"""+p[b:]
open('plan9.js','w').write(p)
h=RA(h," if(t.vs){VS=t.vs;draw();top();return}"," if(t.va!==undefined){VAR9=t.va||null;draw();top();return}\n if(t.vnx){const k9=t.vk,id9=t.vnx;VAR9=t.vto||null;vSet(e=>{const a=(e.lu[k9]||[]).slice();if(a.indexOf(id9)<0)a.push(id9);e.lu[k9]=a});top();return}\n if(t.vs){VS=t.vs;VAR9=null;draw();top();return}")
h=RA(h," if(t.v){v=t.v;if(v==='mois')mo=day(cur).getMonth()}"," if(t.v){v=t.v;VAR9=null;if(v==='mois')mo=day(cur).getMonth()}")
h=RA(h,"if(K[q]){VD=K[q];draw();top()}return}","if(K[q]){VD=K[q];VAR9=null;draw();top()}return}")
h=RA(h," if(t.vday){VD=t.vday;v='veille';VS='ed';draw();top();return}"," if(t.vday){VD=t.vday;v='veille';VS='ed';VAR9=null;draw();top();return}")
h=RA(h," if(t.vgo){v='veille';if(t.vk)VD=t.vk;"," if(t.vgo){VAR9=null;v='veille';if(t.vk)VD=t.vk;")
CSS=r"""
/* plan : semaine */
.pil.chg{margin-top:0}.pil.chg .li{margin:0}.sxb .pil{background:none!important;box-shadow:none!important;padding:0;margin:0 0 4px;border-radius:0}.wk{background:var(--card);border-radius:var(--r);box-shadow:var(--sh1);padding:2px 12px;margin-top:0}.wk button:first-child{border-top:0}.tot{margin-bottom:0}
/* veille : rubriques et articles */
.vtl{justify-content:flex-end}.vru{margin-top:24px}.vrh{display:flex;align-items:center;font:700 13px/1 var(--sans);letter-spacing:.1em;text-transform:uppercase;color:var(--ink);margin:0 2px 10px}.vrh b{flex:1 1 auto}.vrh>span:last-child{font:500 12.5px/1 var(--sans);letter-spacing:0;text-transform:none;color:var(--mut)}
.vrc{background:var(--card);border-radius:var(--r);box-shadow:var(--sh1);overflow:hidden}
.va1,.va2{display:block;width:100%;text-align:left;padding:16px 16px 15px}.va2{border-top:1px solid var(--line);padding:13px 16px}
.va1 b{display:block;font:700 23px/1.16 var(--ser);margin-top:6px;letter-spacing:-.005em}.va2 b{display:block;font:600 16px/1.3 var(--sans);margin-top:3px}
.va1 .vsr{display:block;font:15px/1.45 var(--sans);color:var(--mut);margin-top:8px}.vgo2{display:block;font:600 14px/1 var(--sans);font-style:normal;color:var(--c);margin-top:12px}
.va1.lu b,.va2.lu b{color:var(--mut);font-weight:500}.va1 .vk,.va2 .vk{font-style:normal;font-size:13px}
.vab{display:flex;justify-content:space-between;align-items:center;margin:0 2px 12px;font-size:13px;color:var(--mut)}
.vart{background:var(--card);border-radius:var(--r);box-shadow:var(--sh1);padding:20px 18px 18px;word-break:break-word}
.vak{display:flex;align-items:center;font:700 12.5px/1.2 var(--sans);letter-spacing:.08em;text-transform:uppercase;color:var(--c)}.vak span:last-child{font-weight:500;letter-spacing:.02em;text-transform:none;color:var(--mut);margin-left:8px}
.vart h2{font:700 28px/1.14 var(--ser)!important;margin-top:12px;letter-spacing:-.005em}.vam{font-size:13px;color:var(--mut);margin-top:8px}
.vch{font:500 19px/1.42 var(--ser);margin-top:16px;padding-left:13px;border-left:3px solid var(--c)}
.vart .vn{margin-top:18px}.vart .vt{margin-top:16px}.vart .vt p{font-size:17px;line-height:1.62}.vart .vmn,.vart .vp{margin-top:14px}
.vaf{margin-top:16px}.vaf .cta{margin-top:0}.vaf .vx{margin-top:12px}
"""
i=h.rindex('</style>');h=h[:i]+CSS+h[i:]
h=_re.sub(r"Version du \d+ [a-zéû]+, \d+ h \d+",VER17,h)
open('shell9.html','w').write(h)
