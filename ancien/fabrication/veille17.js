/* ---- veille pour apprendre : lire, retenir, prendre du recul, se tester, réviser ---- */
const VC=[['actu','Actualité'],['energie','Métier'],['culture','Culture générale'],['esprit','Esprit critique'],['travail','Data et logiciel'],['offres','Offres d’emploi']];
const vh=t=>{let h=5381;for(let i=0;i<t.length;i++)h=(h*33^t.charCodeAt(i))>>>0;return h.toString(36)};
const vS=(v,n)=>typeof v==='string'?v.slice(0,n).replace(/ ([?!:;»])/g,'\u00a0$1').replace(/« /g,'«\u00a0'):'';
/* schémas : cinq formes simples, décrites par des données et dessinées par la page */
const okViz=v=>{if(!v||typeof v!=='object')return null;const N=x=>typeof x==='number'&&isFinite(x)?x:null,A=x=>Array.isArray(x)?x:[],t=v.type,T=vS(v.title,80);
 if(t==='bar'){const d=A(v.data).map(r=>Array.isArray(r)&&N(r[1])!==null&&r[1]>=0?[vS(r[0],40),r[1]]:null).filter(Boolean).slice(0,6);return d.length>1&&d.some(r=>r[1]>0)?{type:t,title:T,unit:vS(v.unit,16),data:d}:null}
 if(t==='part'){const a=N(v.value),b=N(v.total)||100;return a!==null&&a>=0&&b>0&&a<=b?{type:t,title:T,value:a,total:b,label:vS(v.label,70)}:null}
 if(t==='time'){const d=A(v.data).map(r=>Array.isArray(r)?[vS(r[0],18),vS(r[1],70)]:null).filter(r=>r&&r[0]&&r[1]).slice(0,5);return d.length>1?{type:t,title:T,data:d}:null}
 if(t==='steps'){const d=A(v.data).map(x=>vS(x,60)).filter(Boolean).slice(0,5);return d.length>1?{type:t,title:T,data:d}:null}
 if(t==='vs'){const L=o=>o&&typeof o==='object'?{t:vS(o.t,30),l:A(o.l).map(x=>vS(x,70)).filter(Boolean).slice(0,4)}:null,a=L(v.a),b=L(v.b);return a&&b&&a.l.length&&b.l.length?{type:t,title:T,a,b}:null}
 return null};
const okV=d=>{const it=[],S=vS;(Array.isArray(d&&d.items)?d.items:[]).slice(0,30).forEach(x=>{if(!x||typeof x.t!=='string'||!x.t)return;const o={i:vh(x.t),c:VC.some(q=>q[0]===x.c)?x.c:'actu',g:S(x.g,40),t:S(x.t,200),n:S(x.n,80),x:S(x.x,1400),r:S(x.r,320),p:S(x.p,500),m:S(x.m,240),q:S(x.q,240),a:S(x.a,320),u:typeof x.u==='string'&&/^https:\/\/[^\s"'<>]+$/.test(x.u)?x.u:'',s:S(x.s,60),v:okViz(x.v)};if(!o.a)o.q='';if(!it.some(y=>y.i===o.i))it.push(o)});return{items:it}};
const DK=/^\d{4}-\d\d-\d\d$/,DI=/^\d{4}-\d\d-\d\d\|[a-z0-9]{1,8}$/;
const okE=d=>{const r={lu:{},kp:[],sr:{}};if(!d||typeof d!=='object')return r;
 Object.keys(d.lu||{}).filter(k=>DK.test(k)).sort().slice(-30).forEach(k=>{const a=(Array.isArray(d.lu[k])?d.lu[k]:[]).filter((x,q,A)=>/^[a-z0-9]{1,8}$/.test(x)&&A.indexOf(x)===q).slice(0,40).sort();if(a.length)r.lu[k]=a});
 (Array.isArray(d.kp)?d.kp:[]).forEach(x=>{if(typeof x==='string'&&DI.test(x)&&r.kp.indexOf(x)<0&&r.kp.length<120)r.kp.push(x)});r.kp.sort();
 Object.keys(d.sr||{}).filter(k=>DI.test(k)).sort().slice(-500).forEach(k=>{const x=d.sr[k];if(Array.isArray(x)&&x[0]>=0&&x[0]<=5&&DK.test(x[1]))r.sr[k]=[Math.round(x[0]),x[1]]});return r};
let DBOK=false,VD='',VM='lecture',VS='ed',VT={},VQ={};
try{const s=JSON.parse(localStorage.getItem('cap-oleron-vpref')||'{}');if(['express','lecture'].indexOf(s.m)>=0)VM=s.m;if(s.t&&typeof s.t==='object')VC.forEach(c=>{if(s.t[c[0]])VT[c[0]]=1})}catch(e){}
const vpref=()=>{try{localStorage.setItem('cap-oleron-vpref',JSON.stringify({m:VM,t:VT}))}catch(e){}};
const veK=()=>Object.keys(VE).filter(k=>VE[k].items.length).sort().reverse();
const frD=k=>{const a=k.split('-');return+a[2]+' '+M[+a[1]-1]};
const frDL=k=>cap(J[new Date(k+'T12:00:00').getDay()])+' '+frD(k);
const vIt=k=>VE[k]?VE[k].items:[];
const vLu=(k,id)=>(ST.es.lu[k]||[]).indexOf(id)>=0;
const vKp=(k,id)=>ST.es.kp.indexOf(k+'|'+id)>=0;
const vSec=x=>Math.max(20,Math.round((x.x+' '+x.r+' '+x.p+' '+x.m).split(/\s+/).length/3.3)+(x.v?10:0));
const vMin=L=>Math.max(1,Math.round(L.reduce((t,x)=>t+vSec(x),0)/60));
const vEd=k=>vIt(k).filter(x=>x.c!=='offres'),vOf=k=>vIt(k).filter(x=>x.c==='offres');
const vStat=k=>{const L=vEd(k);return{n:L.length,lu:L.filter(x=>vLu(k,x.i)).length,min:L.length?vMin(L):0,q:L.filter(x=>x.q).length,of:vOf(k).length}};
const vAdd=(a,n)=>{const d=new Date(a+'T12:00:00');d.setDate(d.getDate()+n);return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)};
/* révision espacée : ce qui est su revient après 1, 3, 7, 14 puis 30 jours ; ce qui est raté revient le lendemain */
const SRI=[1,1,3,7,14,30];
const vDue=()=>{const T=fmtD(today),o=[];veK().forEach(k=>{if(k>=T)return;vIt(k).forEach(x=>{if(!x.q)return;const s=ST.es.sr[k+'|'+x.i];if(s?s[1]<=T:k>=vAdd(T,-7))o.push({k,x,due:s?s[1]:k})})});return o.sort((a,b)=>a.due<b.due?-1:a.due>b.due?1:0).slice(0,8)};
const VOFF='<p class="voff"><b>Copie hors ligne.</b> La veille arrive seulement dans la page en ligne.</p>';
const vLab=c=>VC.filter(q=>q[0]===c)[0][1];
const VI={actu:'<circle cx="12" cy="12" r="8"/><path d="M4 12h16M12 4c3 3 3 13 0 16M12 4c-3 3-3 13 0 16"/>',energie:'<path d="M5 20V8l6-4v16M11 20V10h8v10M3 20h18M14 13h2M14 16h2M7.5 11v2M7.5 15v2"/>',culture:'<path d="M12 6c-2-1.5-5-2-8-1.5v13c3-.5 6 0 8 1.5 2-1.5 5-2 8-1.5v-13c-3-.5-6 0-8 1.5zM12 6v13"/>',esprit:'<circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5 5M8.8 9a1.9 1.9 0 1 1 2.6 1.8c-.6.3-.9.7-.9 1.4M10.5 14v.1"/>',travail:'<ellipse cx="12" cy="6" rx="7" ry="2.6"/><path d="M5 6v6c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6V6M5 12v6c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6v-6"/>',offres:'<path d="M4 8h16v11H4zM9 8V5.5h6V8M4 13h16M11 13v2h2v-2"/>'};
const vIc=c=>`<span class="vi2 c-${c}"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">${VI[c]}</svg></span>`;
const vTag=x=>`<span class="vg c-${x.c}">${esc(x.g||vLab(x.c))}</span>`;
const vBody=x=>x.x.split(/\n+/).filter(q=>q.trim()).map(q=>`<p>${esc(q)}</p>`).join('');
const vSrc=x=>x.u?`<p class="vs2">Source : <a href="${esc(x.u)}" target="_blank" rel="noopener noreferrer">${esc(x.s||'lire l’article')}</a></p>`:x.s?`<p class="vs2">Source : ${esc(x.s)}</p>`:'';
const vOp=(c,key,sum,body)=>`<details class="${c}" data-dk="${key}"${OP[key]?' open':''}><summary>${sum}</summary>${body}</details>`;
const vNum=n=>(Math.round(n*100)/100).toString().replace('.',',').replace(/\B(?=(\d{3})+(?!\d))/g,'\u202f');
/* dessin des schémas */
const vViz=z=>{if(!z)return'';const cap2=z.title?`<figcaption>${esc(z.title)}</figcaption>`:'';let h='';
 if(z.type==='bar'){const mx=Math.max.apply(null,z.data.map(r=>r[1]));h=`<div class="zb">${z.data.map(r=>`<div><span>${esc(r[0])}</span><div><i style="width:${Math.max(3,r[1]/mx*100).toFixed(1)}%"></i></div><b>${vNum(r[1])}${z.unit?' '+esc(z.unit):''}</b></div>`).join('')}</div>`}
 else if(z.type==='part'){const n=Math.round(z.value/z.total*100);h=`<div class="zp"><div class="zw">${[...Array(100)].map((_,q)=>`<i${q<n?' class="on"':''}></i>`).join('')}</div><p><b>${z.total===100?vNum(z.value)+' %':vNum(z.value)+' sur '+vNum(z.total)}</b>${esc(z.label)}</p></div>`}
 else if(z.type==='time')h=`<ol class="zt">${z.data.map(r=>`<li><b>${esc(r[0])}</b><span>${esc(r[1])}</span></li>`).join('')}</ol>`;
 else if(z.type==='steps')h=`<ol class="zs">${z.data.map((x,q)=>`<li><b>${q+1}</b><span>${esc(x)}</span></li>`).join('')}</ol>`;
 else if(z.type==='vs')h=`<div class="zv">${[z.a,z.b].map(o=>`<div><b>${esc(o.t)}</b><ul>${o.l.map(x=>`<li>${esc(x)}</li>`).join('')}</ul></div>`).join('')}</div>`;
 return`<figure class="vz">${cap2}${h}</figure>`};
const vAct=(k,x)=>`<div class="vx"><button data-vlu="${x.i}" data-vk="${k}" aria-pressed="${vLu(k,x.i)}">${vLu(k,x.i)?(x.c==='offres'?'✓ Vue':'✓ Lu'):(x.c==='offres'?'Marquer comme vue':'Marquer comme lu')}</button><button data-vkp="${x.i}" data-vk="${k}" aria-pressed="${vKp(k,x.i)}">${vKp(k,x.i)?'★ Gardé':'☆ Garder'}</button></div>`;
const vTime=x=>vSec(x)<45?'30 s':Math.round(vSec(x)/60)+' min';
/* un sujet : une ligne repliée (titre et phrase à retenir), qui se déplie sur tout le contenu */
const vItem=(k,x)=>{const key='IT'+k+x.i,lu=vLu(k,x.i);
 return`<details class="vit c-${x.c}${lu?' lu':''}" data-dk="${key}"${OP[key]?' open':''}><summary><span class="vk">${vTag(x)}<span>${lu?'✓ lu':vTime(x)}</span></span><b>${esc(x.t)}</b>${x.r?`<span class="vsr">${esc(x.r)}</span>`:''}</summary><div class="vib">`
  +(x.n?`<p class="vn">${esc(x.n)}</p>`:'')+vViz(x.v)+`<div class="vt">${vBody(x)}</div>`+(x.r?`<p class="vr"><b>À retenir</b>${esc(x.r)}</p>`:'')+(x.m?`<p class="vmn"><b>Pour t’en souvenir</b>${esc(x.m)}</p>`:'')+(x.p?`<p class="vp"><b>Prendre du recul</b>${esc(x.p)}</p>`:'')+(x.q?vOp('vq','Q'+k+x.i,`<b>Teste-toi.</b> ${esc(x.q)}`,`<p>${esc(x.a)}</p>`):'')+vSrc(x)+vAct(k,x)+`</div></details>`};
const vOffer=(k,x)=>{const key='IT'+k+x.i,lu=vLu(k,x.i);
 return`<details class="vit c-offres${lu?' lu':''}" data-dk="${key}"${OP[key]?' open':''}><summary><span class="vk">${vTag(x)}<span>${lu?'✓ vue':''}</span></span><b>${esc(x.t)}</b>${x.n?`<span class="vsr">${esc(x.n)}</span>`:''}</summary><div class="vib"><div class="vt">${vBody(x)}</div>${x.u?`<a class="vol" href="${esc(x.u)}" target="_blank" rel="noopener noreferrer">Voir l’offre</a>`:''}${x.s?`<p class="vs2">Repérée sur : ${esc(x.s)}</p>`:''}${vAct(k,x)}</div></details>`};
const vQC=(k,x,old)=>{const key=k+'|'+x.i,a=VQ[key];
 if(a)return`<div class="vqd ${a.ok?'ok':'ko'}"><b>${a.ok?'✓':'↻'}</b><span>${esc(x.q)}<i>${a.ok?'Su. Reviendra dans '+a.n+' jour'+(a.n>1?'s':'')+'.':'À revoir. Reviendra demain.'}</i></span></div>`;
 return`<details class="vq2 c-${x.c}" data-dk="R${key}"${OP['R'+key]?' open':''}><summary><span class="vk">${vTag(x)}${old?`<span>${frD(k)}</span>`:''}</span><b>${esc(x.q)}</b><i>Réponds de tête, puis touche pour vérifier.</i></summary><div class="vqa"><p>${esc(x.a)}</p>${x.m?`<p class="m">${esc(x.m)}</p>`:x.r?`<p class="m">${esc(x.r)}</p>`:''}<div class="vx"><button data-vsr="1" data-vk="${k}" data-vi="${x.i}">Je savais</button><button data-vsr="0" data-vk="${k}" data-vi="${x.i}">À revoir</button></div></div></details>`};
/* série : jours d'affilée avec au moins un point lu ou une question répondue */
const vStreak=()=>{const T=fmtD(today),A={};Object.keys(ST.es.lu).forEach(k=>A[k]=1);Object.keys(ST.es.sr).forEach(k=>{const s=ST.es.sr[k];A[vAdd(s[1],-SRI[s[0]])]=1});let d=A[T]?T:vAdd(T,-1),n=0;while(A[d]){n++;d=vAdd(d,-1)}return n};
const vHow=()=>`<p class="m vhow">Trois routines écrivent ici chaque matin : actualité, culture, esprit critique et notion data vers 6 h 15, métier énergie et bâtiment vers 6 h 45, offres d’emploi vers 7 h 15.</p>`;
const vSub=()=>{const due=vDue().length,T=fmtD(today),no=vOf(T).filter(x=>!vLu(T,x.i)).length;return`<div class="sub vsb">${[['ed','Édition'],['of','Carrière'+(no?' · '+no:'')],['quiz','Quiz'+(due?' · '+due:'')],['kp','Gardés'],['arch','Archives']].map(x=>`<button data-vs="${x[0]}" ${VS===x[0]?'aria-current="page"':''}>${x[1]}</button>`).join('')}</div>`};
const vFold=(c,key,sum,body,def)=>{const o=OP[key]!==undefined?OP[key]:def;return`<details class="${c}" data-dk="${key}"${o?' open':''}><summary>${sum}</summary>${body}</details>`};
const veTab=()=>{const K=veK(),T=fmtD(today);
 if(VS==='of'){const D=K.filter(k=>k>=vAdd(T,-14)&&vOf(k).length),kept=ST.es.kp.map(z=>z.split('|')).map(z=>({k:z[0],x:vIt(z[0]).filter(x=>x.i===z[1]&&x.c==='offres')[0]})).filter(o=>o.x),tn=vOf(T).length;
  return vSub()+`<h2>Carrière</h2><p class="m">Les offres repérées ces 14 derniers jours, notées sur 100. Touche une offre pour la déplier.</p><p class="vst">${tn?`<b>${tn} offre${tn>1?'s':''}</b> ce matin.`:VE[T]&&VE[T].of?'Aucune nouvelle offre ce matin.':'La recherche de ce matin n’est pas encore arrivée. Elle tourne vers 7 h 15.'}</p>`
   +(kept.length?`<h3 class="vh c-offres">${vIc('offres')}<span>Mes offres gardées</span><span>${kept.length}</span></h3>`+kept.map(o=>vOffer(o.k,o.x)).join(''):'')
   +(D.length?D.map(k=>`<h3 class="vh c-offres">${vIc('offres')}<span>${k===T?'Aujourd’hui':frDL(k)}</span><span>${vOf(k).length}</span></h3>`+vOf(k).map(x=>vOffer(k,x)).join('')).join(''):'<p class="m" style="margin-top:18px">Aucune offre sur les 14 derniers jours.</p>')+(DBOK?'':VOFF)}
 if(!K.length)return vSub()+`<h2>Veille</h2>`+(DBOK?'<p style="margin-top:14px">Pas encore d’édition. La première arrive demain matin.</p>':VOFF)+vHow();
 if(!VE[VD]||!VE[VD].items.length)VD=K.filter(k=>k<=T)[0]||K[0];
 const k=VD,q=K.indexOf(k),st=vStat(k),all=vEd(k),L=all.filter(x=>!VT[x.c]),due=vDue(),sk=vStreak();
 const hd=`<div class="go"><button data-vn="1" aria-label="Édition précédente"${q>=K.length-1?' disabled':''}>‹</button><div><h2>${frDL(k)}</h2><p class="m">${k===T?'Édition du jour':k===vAdd(T,-1)?'Édition d’hier':'Édition passée'} · ${st.n} sujet${st.n>1?'s':''} · ${st.min} min · ${st.lu} lu${st.lu>1?'s':''}</p></div><button data-vn="-1" aria-label="Édition suivante"${q<=0?' disabled':''}>›</button></div><div class="vbar"><i style="width:${st.n?st.lu/st.n*100:0}%"></i></div>`+(k<T&&!K.some(z=>z===T)?(DBOK?'<p class="m">L’édition de ce matin n’est pas encore arrivée.</p>':VOFF):'');
 if(VS==='quiz'){const A=L.filter(x=>x.q),B=due.filter(o=>o.k!==k&&!VT[o.x.c]),done=Object.keys(VQ).map(z=>z.split('|')).filter(z=>z[0]!==k&&!B.some(o=>o.k===z[0]&&o.x.i===z[1])).map(z=>({k:z[0],x:vIt(z[0]).filter(x=>x.i===z[1])[0]})).filter(o=>o.x),n=Object.keys(VQ).length,ok=Object.keys(VQ).filter(z=>VQ[z].ok).length;
  return vSub()+hd+`<p class="m">Réponds de tête, puis vérifie. Ce que tu rates revient demain. Ce que tu sais revient après 1, 3, 7, 14 puis 30 jours.</p>`+(n?`<p class="vsc"><b>${ok} sur ${n}</b> su${ok>1?'s':''} pour l’instant.</p>`:'')
   +`<h3 class="vh"><span>Révisions du jour</span><span>${B.length+done.length}</span></h3>`+(B.length+done.length?done.map(o=>vQC(o.k,o.x,1)).join('')+B.map(o=>vQC(o.k,o.x,1)).join(''):'<p class="m">Rien à réviser aujourd’hui. Les questions des éditions passées reviendront ici au bon moment.</p>')
   +`<h3 class="vh"><span>Questions de cette édition</span><span>${A.length}</span></h3>`+(A.length?A.map(x=>vQC(k,x)).join(''):'<p class="m">Pas de question dans cette édition.</p>')}
 if(VS==='kp'){const kp=ST.es.kp.map(z=>z.split('|')).map(z=>({k:z[0],x:vIt(z[0]).filter(x=>x.i===z[1])[0]})).filter(o=>o.x).reverse();
  return vSub()+`<h2>Gardés</h2>`+(kp.length?kp.map(o=>o.x.c==='offres'?vOffer(o.k,o.x):vItem(o.k,o.x)).join(''):'<p class="m" style="margin-top:14px">Rien pour l’instant. Touche « Garder » sous un sujet ou une offre pour le retrouver ici.</p>')}
 if(VS==='arch')return vSub()+`<h2>Archives</h2><p class="m">${K.length} édition${K.length>1?'s':''} sur ce téléphone.</p><div class="ved">${K.slice(0,60).map(z=>{const s=vStat(z);return`<button data-vday="${z}"${z===k?' aria-current="true"':''}><span>${frDL(z)}</span><span>${s.n&&s.lu>=s.n?'✓ lue':s.lu?s.lu+' sur '+s.n:s.n+' sujets'}</span></button>`}).join('')}</div>`+vHow();
 const cs=VC.filter(c=>c[0]!=='offres'&&all.some(x=>x.c===c[0])),nq2=st.q+due.filter(o=>o.k!==k).length;
 const tools=`<div class="vtl"><button class="lnk" data-vfa="1">Tout déplier</button><button class="lnk" data-vfa="0">Tout replier</button>${vOp('vth','VTH','Mes rubriques',`<div class="ch">${cs.map(c=>`<button data-vt="${c[0]}" aria-pressed="${!VT[c[0]]}">${c[1]}</button>`).join('')}</div>`)}</div>`;
 const body=cs.filter(c=>!VT[c[0]]).map(c=>{const Lc=L.filter(x=>x.c===c[0]),nl=Lc.filter(x=>vLu(k,x.i)).length;return vFold('vrb c-'+c[0],'RB'+k+c[0],`${vIc(c[0])}<b>${c[1]}</b><span>${Lc.length} sujet${Lc.length>1?'s':''} · ${vMin(Lc)} min${nl?' · '+nl+' lu'+(nl>1?'s':''):''}</span>`,Lc.map(x=>vItem(k,x)).join(''),true)}).join('')
  +(L.length?'':'<p class="m" style="margin-top:20px">Toutes les rubriques sont masquées. Touche « Mes rubriques ».</p>');
 const of=vOf(k).length,ofr=`<button class="vof c-offres" data-vs="of">${vIc('offres')}<b>Offres d’emploi</b><span>${of?of+' ce jour-là':'voir Carrière'} ›</span></button>`;
 const R=L.filter(x=>x.r),rec=R.length?vFold('vrb vrc2','RC'+k,`<b>L’essentiel de l’édition</b><span>${R.length} phrases</span>`,`<ol class="vrl">${R.map(x=>`<li>${esc(x.r)}</li>`).join('')}</ol>`,false):'';
 return vSub()+hd+(sk>1?`<p class="vsk">Série en cours : <b>${sk} jours</b> d’affilée.</p>`:'')+tools+body+ofr+rec+`<div class="vend">${st.lu<st.n?`<button class="cta alt" data-vall="${k}">Tout marquer comme lu</button>`:'<p class="vsc"><b>Édition lue.</b></p>'}${nq2?`<button class="cta" data-vs="quiz">Me tester : ${nq2} question${nq2>1?'s':''}</button>`:''}</div>`};
const veBrief=i=>{const k=fmtD(i),L=vEd(k),O=vOf(k),due=i===today?vDue():[],nq=L.filter(x=>x.q).length+due.length,st=vStat(k);
 if(!L.length){const last=veK().filter(x=>x<k)[0];return(i===today?(DBOK?'<p class="m">L’édition de ce matin n’est pas encore arrivée. Elle est écrite chaque jour entre 6 h 15 et 7 h 30.</p>':VOFF):'<p class="m">Pas d’édition ce jour-là.</p>')+(last&&i===today?`<button class="cta alt" data-vday="${last}">Lire la dernière : ${frD(last)}</button>`:'')+(O.length?`<button class="cta alt" data-vgo="of" data-vk="">Carrière : ${O.length} offre${O.length>1?'s':''}</button>`:'')+(due.length?`<button class="cta alt" data-vgo="quiz" data-vk="">Réviser : ${due.length} question${due.length>1?'s':''}</button>`:'')}
 const une=L.filter(x=>x.c==='actu').slice(0,3),cs=VC.filter(c=>c[0]!=='offres'&&L.some(x=>x.c===c[0]));
 return`<p class="m">${st.lu} lu${st.lu>1?'s':''} sur ${st.n}${due.length?' · '+due.length+' révision'+(due.length>1?'s':'')+' à faire':''}</p>`+(une.length?`<p class="vl">À la une</p><ul class="vb">${une.map(x=>`<li class="c-${x.c}${vLu(k,x.i)?' lu':''}"><b>${esc(x.t)}</b></li>`).join('')}</ul>`:'')
  +`<div class="vbr">${cs.map(c=>`<span class="c-${c[0]}">${vIc(c[0])}${c[1]} <b>${L.filter(x=>x.c===c[0]).length}</b></span>`).join('')}${O.length?`<span class="c-offres">${vIc('offres')}Offres <b>${O.length}</b></span>`:''}</div>`
  +`<button class="cta" data-vgo="ed" data-vk="${k}">Lire l’édition, ${st.min} min</button>`+(nq?`<button class="cta alt" data-vgo="quiz" data-vk="${k}">Me tester : ${nq} question${nq>1?'s':''}</button>`:'')+(O.length?`<button class="cta alt" data-vgo="of" data-vk="">Carrière : ${O.length} offre${O.length>1?'s':''}</button>`:'')};
const veSub=i=>{const s=vStat(fmtD(i));return s.n?s.n+' sujet'+(s.n>1?'s':'')+', '+s.min+' min':i===today?'Pas encore arrivée':'Pas d’édition'};
const veAll=i=>{const s=vStat(fmtD(i));return s.n?s.lu>=s.n:null};
const vSet=f=>{const e=JSON.parse(JSON.stringify(ST.es));f(e);ST.es=okE(e);touch('es');const y=scrollY;store();draw();scrollTo(0,y);push()};
