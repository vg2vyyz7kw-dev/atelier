# --- audit : bugs corrigés ; veille refondue pour apprendre ---
import re as _re
# 1. le catalogue : add13.js (séances à 4 exercices, cycle de force pour les nouveaux) est déjà repris par p14
# 2. plan
i=p.index("const VC=[["); j=p.index("const veToday="); j=p.index("\n",j)
p=p[:i]+open('veille17.js').read().rstrip()+p[j:]
i=p.index("veille(){const K=veK();"); j=p.index("seance:sesV,",i)
p=p[:i]+"veille(){return veTab()},\n"+p[j:]
p=R(p,[
("const ST={j:{},lv:{},nv:{},te:{}};","const ST={j:{},lv:{},nv:{},te:{},es:{lu:{},kp:[],sr:{}}};"),
("\n +fold('V'+cur,icx('news'),'Veille du jour','Énergie, actu, culture',veToday(cur),!!sj(cur).v)",""),
("+`<h3 class=\"dh\">Autour</h3>`","+`<h3 class=\"dh\">Esprit</h3>`+fold('V'+cur,icx('news'),'Veille du jour',veSub(cur),veBrief(cur),veAll(cur))\n +`<h3 class=\"dh\">Autour</h3>`"),
("<h3 class=\"dh\">Séances</h3>","<h3 class=\"dh\">Corps</h3>"),
# page restée ouverte la nuit : « aujourd'hui » restait la veille
("document.addEventListener('visibilitychange',()=>{","document.addEventListener('visibilitychange',()=>{if(!document.hidden&&!(PY&&!PY.fin)){const n=new Date();if(n.getDate()!==nowD.getDate()||n.getMonth()!==nowD.getMonth()){location.reload();return}}"),
# la page s'ouvrait sur le lendemain après 20 h : impossible de noter la séance du soir
("let cur=clamp(today+(nowD.getHours()>=20?1:0)),","let cur=clamp(today),"),
# durées annoncées = durées réelles
("'Étirements du grimpeur',6,","'Étirements du grimpeur',8,"),
("'Rouleau et haut du dos',8,","'Rouleau et haut du dos',10,"),
("'Étirements jambes',11,","'Étirements jambes',13,"),
("'Étirements dos et hanches',7,","'Étirements dos et hanches',8,"),
("'Étirements du soir',8,","'Étirements du soir',9,"),
("S('renfo','Renfo',t,n===3?20:15,","S('renfo','Renfo',t,n===3?25:15,"),
("['Rowing et pull-over : au sol, chez toi si tu préfères.']","['Tirage vertical et tirage visage : à l’élastique sur le poteau, chez toi si tu préfères.']"),
("S('renfo','Abdos','Abdos et gainage B',10,['En circuit : enchaîne les 3 exercices, puis 45 s de repos.'","S('renfo','Abdos','Abdos et gainage B',n===3?15:10,['En circuit : enchaîne les 4 exercices, puis 45 s de repos.'"),
])
open('plan9.js','w').write(p)
# 3. coquille
CSS=r"""
/* veille */
.c-actu{--c:#3f6470}.c-energie{--c:#8a6414}.c-culture{--c:#4a6a43}.c-esprit{--c:#b23a22}.c-travail{--c:#2b2a26}
.vl{font-style:italic;color:var(--mut);font-size:16px;margin:18px 0 0}.vl+.seg{margin-top:6px}.vl+.ch{margin-top:6px}
.vbar{height:4px;background:var(--line);margin:-8px 0 4px}.vbar i{display:block;height:4px;background:var(--run)}
.voff{margin:14px 0;padding:10px 12px;border:1px dashed var(--mut);font-size:16px}
.vh{display:flex;justify-content:space-between;align-items:baseline;margin:36px 0 0;padding-bottom:6px;border-bottom:2px solid var(--c,var(--ink));color:var(--c,var(--ink))}
.vh span:first-child{font-size:15px;font-weight:700;letter-spacing:.08em;text-transform:uppercase}.vh span:last-child{font-size:15px;font-weight:400;font-style:italic;color:var(--mut)}
.vc{padding:2px 0 4px 14px;border-left:3px solid var(--c);margin-top:22px}
.vc h3{font-size:23px;line-height:1.2;margin:4px 0 8px}.vc.lu h3{color:var(--mut)}
.vk{display:flex;justify-content:space-between;align-items:baseline;font-size:15px;font-style:italic;color:var(--mut)}
.vg{font-size:13.5px;font-style:normal;font-weight:700;letter-spacing:.07em;text-transform:uppercase;color:var(--c)}
.vn{font-size:25px;font-style:italic;line-height:1.2;margin:0 0 10px;color:var(--c)}
.vt p{margin:0 0 10px;font-size:18px;line-height:1.5}
.vr,.vp{margin:12px 0;padding:10px 12px;font-size:17px;line-height:1.4}.vr{background:var(--soft);border-left:3px solid var(--ink)}.vp{border:1px dashed var(--mut)}
.vr b,.vp b{display:block;font-size:13px;letter-spacing:.08em;text-transform:uppercase;margin-bottom:2px}
.vq,.vm{margin:12px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.vq>summary,.vm>summary{display:block;min-height:0;padding:11px 0;font-style:normal;color:var(--ink);font-size:17px;line-height:1.35}.vm>summary{font-weight:700;text-decoration:underline}
.vq>p{padding:0 0 12px;font-style:italic;font-size:17px}.vm>.vn{margin-top:6px}
.vs2{font-size:15px;color:var(--mut);margin-top:8px}.vs2 a{color:var(--ink);font-weight:600}
.vx{display:flex;margin-top:14px}.vx button{flex:1;min-height:44px;border:1px solid var(--ink);font-size:16px;font-weight:600;border-radius:3px}.vx button+button{margin-left:8px}.vx [aria-pressed=true]{background:var(--soft);border-color:var(--line);color:var(--mut)}
.vend{margin-top:30px}.vsc{margin:16px 0;font-size:17px}
.vb{list-style:none;padding:0;margin:6px 0 4px}.vb li{border-left:3px solid var(--c);padding-left:10px;margin:12px 0}.vb .vg{display:block}.vb b{display:block;font-size:18px;line-height:1.25}.vb li>span:last-child{display:block;color:var(--mut);font-size:16px;line-height:1.35;margin-top:2px}.vb .lu b{color:var(--mut);font-weight:400}.vb .lu b::before{content:'✓ '}
.vq2{border:1px solid var(--line);border-left:3px solid var(--c);margin-top:12px;padding:0 12px}
.vq2>summary{display:block;min-height:0;padding:12px 0;font-style:normal;color:var(--ink);list-style:none}.vq2>summary::-webkit-details-marker{display:none}
.vq2>summary b{display:block;font-size:20px;line-height:1.25;margin:4px 0}.vq2>summary i{font-size:15px;color:var(--mut)}.vq2[open]>summary i{display:none}
.vqa{padding-bottom:12px;border-top:1px dashed var(--line)}.vqa p{margin-top:10px;font-size:18px}.vqa .m{font-size:16px}
.vqd{display:flex;margin-top:12px;padding:10px 12px;background:var(--soft)}.vqd b{flex:none;width:26px;font-size:20px}.vqd.ok b{color:var(--veg)}.vqd.ko b{color:var(--bloc)}.vqd i{display:block;color:var(--mut);font-size:15px}
.vf{margin-top:30px;border-top:1px solid var(--ink)}.vf+.vf{margin-top:0}.vf:last-of-type{border-bottom:1px solid var(--ink)}
.vf>summary{display:flex;justify-content:space-between;min-height:54px;font-style:normal;color:var(--ink);font-size:19px}.vf>summary span{font-style:italic;color:var(--mut);font-size:16px}
.vkp{border-left:3px solid var(--c);padding-left:10px;margin:14px 0}.vkp>b{display:block;font-size:18px;line-height:1.25}.vkp p{font-size:16px;margin-top:2px}
.ved button{display:flex;justify-content:space-between;width:100%;padding:0;border-top:1px solid var(--line);font-size:17px;text-align:left}.ved span:last-child{color:var(--mut);font-style:italic;font-size:15px}.ved [aria-current]{font-weight:700}
.vhow{margin-top:24px}.go>button:disabled{opacity:.3}
#syn2{margin-bottom:6px}
"""
h=R(h,[
(".jump{display:flex;",CSS.strip()+"\n.jump{display:flex;"),
("const RG={lv:['charge',d=>okL(d)],nv:['niveaux',okN],te:['tests',okT]};","const RG={lv:['charge',d=>okL(d)],nv:['niveaux',okN],te:['tests',okT],es:['esprit',d=>okE(d)]};"),
("te:ST.te,pend","te:ST.te,es:ST.es,pend"),
("ST.te=okT(s.te);","ST.te=okT(s.te);ST.es=okE(s.es);"),
("r2>=3","r2>=Object.keys(RG).length"),
("const d=await claude.use('db');if(!d)return;DBOK=true;","const d=await claude.use('db');if(!d){syn(0);return}DBOK=true;syn(1);"),
("const link=async()=>{if(!window.claude||!claude.use)return;","const syn=o=>{const e=$('syn2');if(e)e.textContent=o===1?'Page en ligne : ton suivi et ta veille sont synchronisés.':o===0?'Copie hors ligne : ton suivi reste sur cet appareil et la veille n’arrive pas. Ouvre plutôt le lien claude.ai dans Safari.':'Connexion à ta sauvegarde…'};\nconst link=async()=>{if(!window.claude||!claude.use){syn(0);return}syn(2);"),
("<footer><button id=\"anim\"></button>","<footer><button id=\"anim\"></button><p id=\"syn2\"></p>"),
(" if(t.set||t.swap){act(t);return}",""" if(t.vm){VM=t.vm;VS='ed';vpref();const y=scrollY;draw();scrollTo(0,y);return}
 if(t.vs){VS=t.vs;draw();top();return}
 if(t.vj){const e=$('vs-'+t.vj);if(e)e.scrollIntoView();return}
 if(t.vt){if(VT[t.vt])delete VT[t.vt];else VT[t.vt]=1;vpref();const y=scrollY;draw();scrollTo(0,y);return}
 if(t.vn){const K=veK(),q=K.indexOf(VD)+(+t.vn);if(K[q]){VD=K[q];draw();top()}return}
 if(t.vday){VD=t.vday;v='veille';VS='ed';draw();top();return}
 if(t.vgo){v='veille';if(t.vk)VD=t.vk;VS=t.vgo==='quiz'||t.vgo==='of'?t.vgo:'ed';draw();top();return}
 if(t.vfa!==undefined&&t.vfa!==''){const o=t.vfa==='1';VC.forEach(c=>{OP['RB'+VD+c[0]]=o});vEd(VD).forEach(x=>{OP['IT'+VD+x.i]=o});OP['RC'+VD]=o;const y=scrollY;draw();scrollTo(0,o?y:0);return}
 if(t.vlu){vSet(e=>{const a=(e.lu[t.vk]||[]).slice(),q=a.indexOf(t.vlu);if(q>=0)a.splice(q,1);else a.push(t.vlu);e.lu[t.vk]=a});return}
 if(t.vall){vSet(e=>{e.lu[t.vall]=(e.lu[t.vall]||[]).concat(vEd(t.vall).map(x=>x.i))});return}
 if(t.vkp){vSet(e=>{const s=t.vk+'|'+t.vkp,q=e.kp.indexOf(s);if(q>=0)e.kp.splice(q,1);else e.kp.push(s)});return}
 if(t.vsr){const key=t.vk+'|'+t.vi,ok=t.vsr==='1',o=ST.es.sr[key],b=ok?Math.min(5,(o?o[0]:0)+1):0,n=SRI[b];VQ[key]={ok,n};vSet(e=>{e.sr[key]=[b,vAdd(fmtD(today),n)]});return}
 if(t.set||t.swap){act(t);return}"""),
])
h=_re.sub(r"Version du \d+ [a-zéû]+, \d+ h \d+",VER17,h)
open('shell9.html','w').write(h)
