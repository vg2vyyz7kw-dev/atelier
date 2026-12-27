# --- une séance faite est cochée partout : Aujourd'hui, Semaine, Mois ---
p=R(p,[
("const kOf=i=>sj(i).k||(i===0?'y':'');","const kOf=i=>sj(i).k||(i===0?'y':'');\nconst sDn=(i,s)=>!!s.m&&(!!lo(i,s.k)||kOf(i)==='y');\nconst dCt=i=>{const L=P[i].s.filter(s=>s.m);return[L.filter(s=>sDn(i,s)).length,L.length]};"),
("+mvUI(s,l),s.m?!!l:null,","+mvUI(s,l),s.m?sDn(cur,s):null,"),
("<button class=\"cta alt\" data-open=\"${s.k}\">${l?'Modifier la note':'Séance finie : noter'}</button></div>`","<button class=\"cta alt\" data-open=\"${s.k}\">${l?'Modifier la note':'Séance finie : noter'}</button><button class=\"lnk qd\" data-qd=\"${s.k}\">${sDn(cur,s)?'Marquer comme pas faite':'Juste cocher comme faite'}</button></div>`"),
("<span class=\"s\">${ico(s.c)}${s.t}${s.mvf!==undefined?' (déplacée)':s.free?' (ajoutée)':''}</span>","<span class=\"s${sDn(i,s)?' ok':''}\">${ico(s.c)}${s.t}${s.mvf!==undefined?' (déplacée)':s.free?' (ajoutée)':''}${sDn(i,s)?' ✓':''}</span>"),
("${kOf(i)==='y'?'<em>fait</em>':kOf(i)==='n'?'<em class=\"no\">pas fait</em>':''}","${(c=>c[1]&&c[0]===c[1]?'<em>fait</em>':c[0]?`<em>${c[0]} sur ${c[1]}</em>`:kOf(i)==='n'?'<em class=\"no\">pas fait</em>':'')(dCt(i))}"),
("<b>${k}${kOf(i)==='y'?' ✓':''}</b>${p.s.filter((s,j)=>s.c!=='calm'||!j).map(s=>`<i class=\"${s.c}\">${s.sh==='Course'?'Run':s.sh}</i>`)","<b>${k}${(c=>c[1]&&c[0]===c[1]?' ✓':'')(dCt(i))}</b>${p.s.filter((s,j)=>s.c!=='calm'||!j).map(s=>`<i class=\"${s.c}${sDn(i,s)?' ok':''}\">${sDn(i,s)?'✓ ':''}${s.sh==='Course'?'Run':s.sh}</i>`)"),
])
h=R(h,[(" if(t.set||t.swap){act(t);return}",""" if(t.qd){const i=cur,n=Object.assign({},sj(i)),L=Object.assign({},n.lo),M2=P[i].s.filter(s=>s.m),s=M2.filter(z=>z.k===t.qd)[0];if(!s)return;
  if(n.k==='y'){M2.forEach(z=>{if(!L[z.k])L[z.k]={d:z.m,e:0,p:''}});delete n.k}
  if(L[s.k])delete L[s.k];else L[s.k]={d:s.m,e:0,p:''};n.lo=L;
  if(M2.filter(z=>z.c!=='calm'&&!z.free).every(z=>L[z.k]))n.k='y';else if(n.k==='y')delete n.k;
  ST.j[i]=n;touch(i);done();return}
 if(t.set||t.swap){act(t);return}"""),
(".jump{display:flex;",".qd{display:block;margin-top:10px}.wk .s.ok{color:var(--mut)}.cal i.ok{opacity:.55}\n.jump{display:flex;")])
open('plan9.js','w').write(p)
open('shell9.html','w').write(h)
