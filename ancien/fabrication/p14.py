# --- rouleau, élastique, variantes logiques, filtre « Je cherche » ---
import datetime
dd=open('draw9.js').read(); ee=open('eng.js').read()
assert ee in dd
dd=dd.replace(ee,open('eng13.js').read(),1)
dd=R(dd,[("const RN=k=>({P:STR[k]?'étiré':'moteur'","const RN=k=>({P:STR[k]?(/^r(mol|qua|fes)$/.test(k)?'massé':'étiré'):'moteur'"),("N={P:STR[k]?'Étirés':'Moteurs'","N={P:STR[k]?(/^r(mol|qua|fes)$/.test(k)?'Massés':'Étirés'):'Moteurs'")])
open('draw9.js','w').write(dd+open('add13.js').read())
p=R(p,[
("const vseg=k=>VA[k]?`<div class=\"seg vs\">${['f','','d'].map(l=>l&&!VA[k][l]?'':`<button data-nv=\"${k}\" data-l=\"${l}\" aria-pressed=\"${lv(k)===l}\">${NV[l]}</button>`).join('')}</div>`:'';",
 "const vseg=k=>VA[k]?`<div class=\"seg vs\">${['f','','d'].map(l=>l&&!VA[k][l]?'':`<button data-nv=\"${k}\" data-l=\"${l}\" aria-pressed=\"${lv(k)===l}\">${NV[l]}</button>`).join('')}</div><p class=\"ax\">${AX[k]?'<b>Ce qui change</b> : '+AX[k]+'. ':''}${axL(k)}</p>`:'';"),
("exos(){const g=GR.filter(x=>x[0]===grp)[0],e=/etir/.test(grp),s={k:grp,b:g[1],n:e?1:3};return`<h2>Exercices</h2>${play?'':'<button class=\"lnk\" data-play=\"1\">Animer les planches</button>'}",
 "exos(){const g=GR.filter(x=>x[0]===grp)[0],e=/etir/.test(grp),s={k:grp,b:g[1],n:e?1:3};const fl=`<div class=\"fl\"><p class=\"m\">Je cherche</p><div class=\"ch\">${OBJ.map(o=>`<button data-fo=\"${o[0]}\" aria-pressed=\"${FQ===o[0]}\">${o[1]}</button>`).join('')}</div><p class=\"m\">Avec</p><div class=\"ch\">${MAT.map(o=>`<button data-fm=\"${o[0]}\" aria-pressed=\"${FW===o[0]}\">${o[1]}</button>`).join('')}</div></div>`;if(FQ||FW){const L=Object.keys(X).filter(k=>TG[k]&&(!FQ||TG[k].o.includes(FQ))&&(!FW||TG[k].m.includes(FW))),A=L.filter(k=>!STR[k]),B=L.filter(k=>STR[k]),inG=k=>GR.filter(x=>SETS[x[0]]&&SETS[x[0]].includes(k)).map(x=>x[1]),one=(k,q)=>{const n=inG(k);return`<p class=\"ing\">${n.length?'Dans : '+n.join(', '):'Hors séances : à ajouter quand tu veux'}</p>`+exB(k,{k:'xf',b:'',n:STR[k]?1:3},q,-1,1)};return`<h2>Exercices</h2>${play?'':'<button class=\"lnk\" data-play=\"1\">Animer les planches</button>'}${fl}<p class=\"m\">${L.length} exercice${L.length>1?'s':''}. <button class=\"lnk\" data-fo=\"\" data-fm=\"\">Tout effacer</button></p>${A.length?'<h3 class=\"fh\">Renfo</h3>'+A.map(one).join(''):''}${B.length?'<h3 class=\"fh\">Étirements et rouleau</h3>'+B.map((k,q)=>one(k,q+A.length)).join(''):''}`}return`<h2>Exercices</h2>${play?'':'<button class=\"lnk\" data-play=\"1\">Animer les planches</button>'}${fl}"),
("grp='jambes',tw=0","grp='jambes',FQ='',FW='',tw=0"),
("['etirS','Du soir',","['etirO','Rouleau','Les jours de repos et les soirs de courbatures : 1 min par zone, lentement.'],['etirS','Du soir',"),
("const eRun=()=>","const eRou=()=>S('calm','Rouleau','Rouleau et haut du dos',8,['1 min par zone, lentement. Douleur 5 sur 10 maximum.'],'etirO');\nconst eRun=()=>"),
("['Profite de Noël.']),eRun(),eSoir()","['Profite de Noël.']),eRou(),eSoir()"),
("['Vrai jour off : c’est lui qui rend la sortie longue utile.']),eRun(),eSoir()","['Vrai jour off : c’est lui qui rend la sortie longue utile.']),eRou(),eSoir()"),
])
now=datetime.datetime.utcnow()+datetime.timedelta(hours=1)
VER="Version du %d décembre, %d h %02d"%(now.day,now.hour,now.minute)
h=R(h,[(" if(t.grp){grp=t.grp;draw();return}"," if(t.fo!==undefined||t.fm!==undefined){if(t.fo!==undefined&&t.fm!==undefined){FQ='';FW=''}else if(t.fo!==undefined)FQ=FQ===t.fo?'':t.fo;else FW=FW===t.fm?'':t.fm;draw();return}\n if(t.grp){grp=t.grp;FQ='';FW='';draw();return}"),
(".jump{display:flex;",".fl{margin:12px 0 4px}.fl .m{margin:8px 0 2px;font-style:italic}.ch{display:flex;flex-wrap:wrap}.ch button{margin:0 6px 6px 0;padding:2px 12px;border:1px solid var(--line);border-radius:22px;font-size:16px}.ch [aria-pressed=true]{background:var(--ink);color:var(--bg);border-color:var(--ink)}.ax{font-size:16px;color:var(--mut);margin-top:8px}.ax b{color:var(--ink)}.ing{font-style:italic;color:var(--mut);font-size:16px;margin:30px 0 -26px}.fh{margin-top:28px;font-size:22px}\n.jump{display:flex;"),
("Version du 23 décembre, 18 h 35",VER)])
print(VER)
open('plan9.js','w').write(p)
open('shell9.html','w').write(h)
