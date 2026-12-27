# --- variante web (GitHub Pages) : la veille est lue dans veille/*.json, le suivi reste sur l'appareil ---
h=R(h,[
("const link=async()=>{if(!window.claude||!claude.use){syn(0);return}syn(2);",
 """const web=()=>{if(!/^https?:$/.test(location.protocol)){syn(0);return}
 syn(2);const bust='?'+Math.floor(Date.now()/3e5),G=u=>fetch(u+bust,{cache:'no-store'}).then(r=>r.ok?r.json():null).catch(()=>null),T=fmtD(today),D=[];for(let q=0;q<10;q++)D.push(vAdd(T,-q));
 Promise.all(D.map(k=>Promise.all(['actu','energie','offres'].map(z=>G('veille/'+k+'.'+z+'.json'))).then(A=>[k,A]))).then(A=>{const n={};let any=false;A.forEach(x=>{const it=[];x[1].forEach(d=>{if(d&&Array.isArray(d.items)){any=true;d.items.forEach(z=>it.push(z))}});if(it.length||x[1][2]){n[x[0]]=okV({items:it});if(x[1][2])n[x[0]].of=1}});
  if(!any&&navigator.onLine===false){syn(4);return}
  let c={};try{c=JSON.parse(localStorage.getItem('cap-oleron-veille')||'{}')||{}}catch(e){}
  const m=Object.assign({},c,n),K=Object.keys(m).filter(k=>DK.test(k)).sort().slice(-60),s={};K.forEach(k=>{s[k]=m[k]});
  try{localStorage.setItem('cap-oleron-veille',JSON.stringify(s))}catch(e){}
  VE=Object.assign({},VE0);K.forEach(k=>{VE[k]=n[k]||Object.assign(okV(s[k]),s[k]&&s[k].of?{of:1}:{})});DBOK=true;syn(any?3:5);if(v==='jour'||v==='veille'){const y=scrollY;draw();scrollTo(0,y)}})};
const bilan=()=>{const o={version:$('ver')?$('ver').textContent:'',copie:new Date().toISOString().slice(0,16),jours:{},charge:ST.lv,niveaux:ST.nv,tests:ST.te,veille:{lus:Object.keys(ST.es.lu).reduce((t,k)=>t+ST.es.lu[k].length,0),gardes:ST.es.kp.length,questions:Object.keys(ST.es.sr).length}};Object.keys(ST.j).forEach(q=>{if(Object.keys(ST.j[q]).length)o.jours[fmtD(+q)]=ST.j[q]});return'Bilan Cap sur Oléron\\n'+JSON.stringify(o)};
const copy=(t,b)=>{const ok=()=>{b.textContent='Copié. Colle-le dans la conversation avec Claude.'},ko=()=>{const a=document.createElement('textarea');a.value=t;a.setAttribute('readonly','');a.style.cssText='position:fixed;top:0;left:0;opacity:0';document.body.appendChild(a);a.select();a.setSelectionRange(0,t.length);let r=false;try{r=document.execCommand('copy')}catch(e){}document.body.removeChild(a);b.textContent=r?'Copié. Colle-le dans la conversation avec Claude.':'Copie impossible sur ce navigateur.'};if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(ok,ko);else ko()};
const link=async()=>{if(!window.claude||!claude.use){web();return}syn(2);"""),
("o===1?'Page en ligne : ton suivi et ta veille sont synchronisés.':","o===1?'Page en ligne : ton suivi et ta veille sont synchronisés.':o===3?'Page en ligne : la veille arrive chaque matin. Ton suivi reste sur ce téléphone.':o===4?'Veille injoignable pour l’instant. Ton suivi reste sur ce téléphone.':o===5?'Page en ligne. Aucune édition de veille reçue ces dix derniers jours.':"),
("<footer><button id=\"anim\"></button><p id=\"syn2\"></p>","<footer><button id=\"anim\"></button> <button id=\"bil\">Copier mon bilan</button><p id=\"syn2\"></p>"),
(" if(b.id==='anim'||t.play){"," if(b.id==='bil'){copy(bilan(),b);return}\n if(b.id==='anim'||t.play){"),
("<meta name=\"viewport\"","<meta name=\"robots\" content=\"noindex,nofollow\"><meta name=\"apple-mobile-web-app-capable\" content=\"yes\"><meta name=\"apple-mobile-web-app-title\" content=\"Carnet\"><meta name=\"viewport\""),
])
h=_re.sub(r"<p>(Version du \d+ [a-zéû]+, \d+ h \d+)</p>",r'<p id="ver">\1</p>',h)
open('shell9.html','w').write(h)
