/* lecteur de séance, plein écran */
let PY=null,WL=null,NSV=null;
const PO=(()=>{try{return Object.assign({b:1,v:1,k:1},JSON.parse(localStorage.getItem('cap-oleron-son')||'{}'))}catch(e){return{b:1,v:1,k:1}}})();
const SND={test:()=>{tone(880,0,.11,.45);tone(1320,.3,.6,.6)},tick:()=>tone(880,0,.11,.45),go:()=>{tone(1320,0,.6,.6);tone(660,0,.6,.22,'sine')},rest:()=>{tone(784,0,.22,.42,'sine');tone(523,.2,.45,.42,'sine')},half:()=>{tone(988,0,.09,.3);tone(988,.17,.09,.3)},side:()=>{tone(1047,0,.14,.45);tone(1047,.21,.14,.45)},fin:()=>[523,659,784,1047].forEach((f,i)=>tone(f,i*.16,i===3?.9:.2,.5,'sine'))};
/* bips en fichiers son : lus comme un média, donc audibles même si WebAudio est muet sur le téléphone ; WebAudio reste en secours */
const SW={},SWD={tick:[[880,0,.12,.55]],go:[[1320,0,.6,.6],[660,0,.6,.2]],rest:[[784,0,.22,.5],[523,.22,.45,.5]],half:[[988,0,.09,.4],[988,.17,.09,.4]],side:[[1047,0,.14,.55],[1047,.21,.14,.55]],fin:[[523,0,.18,.5],[659,.18,.18,.5],[784,.36,.18,.5],[1047,.54,.8,.55]],test:[[880,0,.12,.55],[1320,.3,.6,.6],[660,.3,.6,.2]]};
const wavURI=L=>{const R=11025,T=Math.max.apply(null,L.map(x=>x[1]+x[2]))+.06,n=Math.ceil(R*T),b=new Uint8Array(44+n),dv=new DataView(b.buffer),W=(o,t)=>{for(let i=0;i<t.length;i++)b[o+i]=t.charCodeAt(i)};
 W(0,'RIFF');dv.setUint32(4,36+n,true);W(8,'WAVEfmt ');dv.setUint32(16,16,true);dv.setUint16(20,1,true);dv.setUint16(22,1,true);dv.setUint32(24,R,true);dv.setUint32(28,R,true);dv.setUint16(32,1,true);dv.setUint16(34,8,true);W(36,'data');dv.setUint32(40,n,true);
 for(let i=0;i<n;i++){const t=i/R;let v=0;L.forEach(x=>{const u=t-x[1];if(u>=0&&u<x[2])v+=x[3]*Math.min(1,u/.008)*Math.min(1,(x[2]-u)/.05)*(Math.sin(6.2832*x[0]*u)+.22*Math.sin(12.5664*x[0]*u))});b[44+i]=Math.max(0,Math.min(255,Math.round(128+v*105)))}
 let z='';for(let i=0;i<b.length;i++)z+=String.fromCharCode(b[i]);return'data:audio/wav;base64,'+btoa(z)};
const sndInit=()=>{if(SW._ok)return;SW._ok=1;Object.keys(SWD).forEach(k=>{try{const a=new Audio(wavURI(SWD[k]));a.preload='auto';a.setAttribute('playsinline','');SW[k]=a}catch(e){}})};
const sndPrime=skip=>{sndInit();Object.keys(SWD).forEach(k=>{const a=SW[k];if(!a||a._u||k===skip)return;try{a.muted=true;a._p=0;const end=()=>{if(!a._p){try{a.pause();a.currentTime=0}catch(e){}}a.muted=false;a._u=1},p=a.play();if(p&&p.then)p.then(end).catch(()=>{a.muted=false});else setTimeout(end,60)}catch(e){a.muted=false}})};
const sndPlay=k=>{const a=SW[k],fb=()=>{try{SND[k]&&SND[k]()}catch(e){}};if(!a){fb();return}try{a._p=1;a.muted=false;try{a.currentTime=0}catch(e){}const p=a.play();if(p&&p.catch)p.catch(fb)}catch(e){fb()}};
const snd=n=>{if(PO.b)sndPlay(n)};
const vox=t=>{if(!PO.v)return;try{const S=window.speechSynthesis;if(!S||!window.SpeechSynthesisUtterance)return;S.cancel();const u=new SpeechSynthesisUtterance(String(t).replace(/\u00a0/g,' '));u.lang='fr-FR';u.rate=1.05;S.speak(u)}catch(e){}};
const spk=t=>String(t).replace(/(\d+) s\b/g,'$1 secondes').replace(/(\d+) min\b/g,'$1 minutes').replace(/×/g,' fois ');
const awake=on=>{try{if(on){if(!PO.k)return;if(navigator.wakeLock){if(!WL)navigator.wakeLock.request('screen').then(l=>{WL=l;l.addEventListener('release',()=>{WL=null})}).catch(()=>{})}
  else{if(!NSV){NSV=document.createElement('video');NSV.setAttribute('playsinline','');NSV.setAttribute('webkit-playsinline','');NSV.setAttribute('title','Séance en cours');NSV.setAttribute('muted','');NSV.muted=true;NSV.loop=true;NSV.src=NSM;NSV.style.cssText='position:fixed;left:-9px;top:-9px;width:1px;height:1px;opacity:.01;pointer-events:none';document.body.appendChild(NSV)}const p=NSV.play();if(p&&p.catch)p.catch(()=>{})}}
 else{if(WL){WL.release();WL=null}if(NSV)NSV.pause()}}catch(e){}};
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&!(PY&&!PY.fin)){const n=new Date();if(n.getDate()!==nowD.getDate()||n.getMonth()!==nowD.getMonth()){location.reload();return}}if(PY&&PY.ph==='run'&&!document.hidden){awake(1);wake()}});
const plN=sk=>{const g=GR.filter(x=>x[0]===sk)[0];return SEQ[sk]?SEQ[sk][0]:g?g[1]:'Séance'};
const plSteps=(sk,D,nn)=>{const s=P[D].s.filter(z=>z.k===sk)[0],L=SETS[sk]||[],n=nn||(s?setsOf(s):/^etir/.test(sk)?1:2),r=/^etir/.test(sk)?0:rest(sk),w=P[D].w,o=[];
 L.forEach((k,q)=>{const ds=dose(k,w),t=secs(ds),two=/côté|jambe|bras/.test(ds),S=(d,c,l,mk)=>o.push({k,q,n,d,c,l,mk:mk||0,j:0});
  for(let j=0;j<n;j++){const z=o.length;
   if(t){S(5,'pre','Place-toi');if(two){S(t,'hold','Premier côté');S(5,'pre','Change de côté');S(t,'hold','Deuxième côté',1)}else S(t,'hold','Tiens, respire',1)}
   else S(0,'reps',ds,1);
   if(r&&!(j===n-1&&q===L.length-1))S(r,'rest','Repos');
   for(let y=z;y<o.length;y++)o[y].j=j}});
 return o};
const plOpen=(sk,free,nn)=>{const o=tmE();if(o)o.innerHTML='';T=null;const D=free?clamp(today):cur,st=plSteps(sk,D,free?nn||(/^etir/.test(sk)?1:2):0);if(!st.length)return;
 PY={sk,st,i:0,d:free?-9:cur,D,free:!!free,ph:'intro',n:st[0].n};plR();const e=$('pl');if(e)e.scrollTop=0};
const plBegin=()=>{wake();sndPrime();awake(1);let st=PY.st.slice(),i=0;
 if(!PY.free){AD=PY.d;OP['S'+PY.d+'-'+PY.sk]=true;i=-1;st.some((a,y)=>(DN[PY.d+'.'+PY.sk+'.'+a.k]||0)<=a.j&&a.c!=='rest'?(i=y,true):false);if(i<0){SETS[PY.sk].forEach(k=>setD(k,PY.sk,0));i=0}}
 if(st[i].c==='pre')st[i]=Object.assign({},st[i],{d:8,l:'Prépare-toi',g:1});else st.splice(i,0,Object.assign({},st[i],{d:6,c:'pre',l:'Prépare-toi',mk:0,g:1}));
 PY.st=st;PY.ph='run';PY.t0=Date.now();plGo(i)};
const plCue=()=>{const a=PY.st[PY.i],nx=PY.st[PY.i+1],w=P[PY.D].w;
 if(a.c==='pre'){if(/Change/.test(a.l)){snd('side');vox('Change de côté')}else vox(X[a.k].n+', '+spk(dose(a.k,w)))}
 else if(a.c==='rest'){snd('rest');vox('Repos.'+(nx?(nx.q!==a.q?' Ensuite, '+X[nx.k].n:' Encore une série'):''))}
 else if(a.c==='reps'){snd('go');const pv=PY.st[PY.i-1];vox(pv&&pv.c==='pre'&&pv.k===a.k?'À toi':X[a.k].n+', '+spk(a.l))}
 else snd('go')};
const plGo=i=>{PY.i=i;PY.end=Date.now()+PY.st[i].d*1000;PY.lt=Date.now();PY.pz=0;PY.ls=-1;plR();plCue()};
const plClose=()=>{PY=null;awake(0);try{window.speechSynthesis&&speechSynthesis.cancel()}catch(e){}plR();const e=document.querySelector('.xb.now');if(e)e.classList.remove('now');if(v==='jour')draw()};
const plDone=nat=>{const a=PY.st[PY.i];if(a.mk&&nat&&!PY.free){AD=PY.d;markSet(a.k,PY.sk)}
 if(PY.i+1>=PY.st.length){PY.fin=1;PY.ph='fin';PY.t1=Date.now();awake(0);snd('fin');vox('Séance terminée. Bravo.');plR();return}
 plGo(PY.i+1)};
const plPrev=()=>{const a=PY.st[PY.i];let i=PY.i;while(i>0&&PY.st[i-1].q===a.q&&PY.st[i-1].j===a.j)i--;if(i===PY.i&&i>0){const b=PY.st[i-1];i--;while(i>0&&PY.st[i-1].q===b.q&&PY.st[i-1].j===b.j)i--}plGo(i)};
const plLeft=()=>{const a=PY.st[PY.i];let s=a.d?Math.max(0,(PY.pz?PY.rem:PY.end-Date.now())/1000):45;PY.st.slice(PY.i+1).forEach(b=>{s+=b.d||45});return s};
const plBar=()=>{const a=PY.st[PY.i],n=$('pln');const r=a.d?Math.max(0,PY.pz?PY.rem:PY.end-Date.now()):0,s=Math.ceil(r/1000);
 if(a.d&&n){n.textContent=s>99?Math.floor(s/60)+':'+('0'+s%60).slice(-2):s;const c=$('plc');if(c)c.setAttribute('stroke-dashoffset',(339.3*(1-r/(a.d*1000))).toFixed(1))}
 const t=$('plt');if(t){const m=Math.ceil(plLeft()/60);t.textContent='reste '+(PY.st.some(b=>!b.d)?'env. ':'')+m+' min'}};
const PI={x:'<path d="M6 6l12 12M18 6L6 18"/>',prev:'<path d="M14.5 5.5L8 12l6.5 6.5"/>',next:'<path d="M9.5 5.5L16 12l-6.5 6.5"/>',pz:'<path d="M9 5.5v13M15 5.5v13" stroke-width="2.6"/>',go:'<path d="M8.5 5.5l10 6.5-10 6.5z" fill="currentColor"/>',ok:'<path d="M5 12.5l4.5 4.5L19 7.5"/>'};
const pi=k=>`<svg viewBox="0 0 24 24" aria-hidden="true">${PI[k]}</svg>`;
const plR=()=>{const e=$('pl'),H=document.documentElement;if(!e)return;if(!PY){e.style.display='none';e.innerHTML='';e.className='';H.classList.remove('pl');return}
 e.style.display='block';H.classList.add('pl');const L=SETS[PY.sk],w=P[PY.D].w,ttl=PY.free?plN(PY.sk):((P[PY.D].s.filter(z=>z.k===PY.sk)[0]||{}).b||plN(PY.sk));
 if(PY.ph==='intro'){const mat=[];L.forEach(k=>((TG[k]||{}).m||[]).forEach(m=>{if(m!=='sol'&&mat.indexOf(m)<0)mat.push(m)}));
  const sec=PY.st.reduce((s,b)=>s+(b.d||45),0),res=!PY.free&&PY.st.some(a=>(DN[PY.d+'.'+PY.sk+'.'+a.k]||0)>a.j),et=/^etir/.test(PY.sk),ob=(k,t)=>`<button class="pob" data-pl="t${k}" aria-pressed="${!!PO[k]}">${t}</button>`;
  e.className='p-intro';e.innerHTML=`<div class="pw"><div class="ptb"><button data-pl="x" aria-label="Fermer">${pi('x')}</button><span>${PY.free?'Hors plan':'Séance du jour'}</span><i></i></div><div class="psc"><h2>${ttl}</h2><p class="pm"><b>${Math.max(1,Math.round(sec/60))} min</b> environ · ${L.length} exercices${PY.n>1?' · '+PY.n+' séries':''}</p><p class="pmat">${(mat.length?mat:['sol']).map(m=>`<span>${(MAT.filter(x=>x[0]===m)[0]||[0,m])[1]}</span>`).join('')}</p>${PY.free&&!et?`<div class="pnn"><span>Séries</span>${[1,2,3].map(n=>`<button data-pl="n${n}" aria-pressed="${PY.n===n}">${n}</button>`).join('')}</div>`:''}<ol class="pls">${L.map(k=>`<li><span class="pth">${thumb(k,lv(k))}</span><div><b>${X[k].n}</b><span>${PY.n>1?PY.n+' × ':''}${dose(k,w)}</span></div></li>`).join('')}</ol><div class="pop">${ob('b','Bips')}${ob('v','Voix')}${ob('k','Écran allumé')}</div><button class="pob pts" data-pl="ts">Tester le son</button><p class="pti">Rien entendu ? Monte le volume et vérifie le bouton silencieux sur le côté du téléphone.</p></div><div class="pft"><button class="pgo" data-pl="go">${pi('go')}${res?'Reprendre la séance':'Démarrer'}</button></div></div>`;return}
 if(PY.ph==='fin'){const d=Math.max(1,Math.round((PY.t1-PY.t0)/6e4));e.className='p-fin';
  e.innerHTML=`<div class="pw"><div class="pfc"><i class="pck">${pi('ok')}</i><h2>Séance terminée</h2><p>${ttl}</p><div class="pst"><div><b>${d}</b><span>min</span></div><div><b>${L.length}</b><span>exercices</span></div><div><b>${PY.n}</b><span>série${PY.n>1?'s':''}</span></div></div></div><div class="pft">${PY.free?'<button class="pgo" data-pl="log">Ajouter à ma journée</button>':`<button class="pgo" data-open="${PY.sk}" data-plx="1">Noter la séance</button>`}<button class="pgh" data-pl="x">Fermer</button></div></div>`;return}
 const a=PY.st[PY.i],nxS=PY.st[PY.i+1],nxE=PY.st.slice(PY.i+1).filter(b=>b.q!==a.q)[0],isR=a.c==='rest',fk=isR&&nxS?nxS.k:a.k,sr=a.n>1?'série '+(a.j+1)+' sur '+a.n:'';
 const ph=PY.pz?'En pause':isR?'Repos':a.c==='pre'?a.l:a.c==='hold'?a.l:'À toi',name=isR?(nxS&&nxS.q!==a.q?'Ensuite : '+X[fk].n:'Encore une série'):X[a.k].n,cue=String(gx(fk,lv(fk)).s||'').split(/\. /)[0].replace(/\.$/,'')+'.';
 const segs=L.map((k,q)=>{const A=PY.st.filter(b=>b.q===q&&!b.g),dn=A.filter(b=>PY.st.indexOf(b)<PY.i).length;return`<i><b style="width:${(100*dn/A.length).toFixed(0)}%"></b></i>`}).join('');
 e.className='p-'+a.c+(PY.pz?' pz':'');
 e.innerHTML=`<div class="pw"><div class="ptb"><button data-pl="x" aria-label="Fermer le lecteur">${pi('x')}</button><span>Exercice ${a.q+1} sur ${L.length}${sr?' · '+sr:''}</span><button class="psb" data-pl="tb" aria-pressed="${!!PO.b}" aria-label="Bips">${PO.b?'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9.5v5h3.5L12 18V6L7.5 9.5zM15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11"/></svg>':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9.5v5h3.5L12 18V6L7.5 9.5zM16 9.5l5 5M21 9.5l-5 5"/></svg>'}</button></div><div class="psg">${segs}</div><div class="pbody"><p class="pph">${ph}</p><h2>${name}</h2><div class="pfg">${big(fk,lv(fk))}</div><p class="pcue">${isR?'Souffle, secoue les bras, bois une gorgée.':cue}</p>${a.d?`<div class="prg"><svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="54" class="prt"/><circle id="plc" cx="60" cy="60" r="54" class="prv" stroke-dasharray="339.3" stroke-dashoffset="0" transform="rotate(-90 60 60)"/></svg><b id="pln"></b><span>${PY.st[PY.i].d>99?'':'secondes'}</span></div>${isR?'<button class="pad" data-pl="add">+ 15 s</button>':''}`:(()=>{const m=/^(\d+(?: à \d+)?)\s*(.*)$/.exec(a.l),big=m?m[1]:a.l,un=m?(m[2]||'répétitions'):'';return`<div class="prg rp"><svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="54" class="prt"/><circle cx="60" cy="60" r="54" class="prv" stroke-dasharray="6 7.3"/></svg><b class="${big.length>3?'sm':''}">${big}</b><span>${un}</span></div>`})()}</div><div class="pct"><button class="pcb" data-pl="prev" aria-label="Revenir en arrière">${pi('prev')}</button>${a.c==='reps'?`<button class="pcw" data-pl="ok">${pi('ok')}Série faite</button>`:`<button class="pcm" data-pl="pz" aria-label="${PY.pz?'Reprendre':'Pause'}">${pi(PY.pz?'go':'pz')}</button>`}<button class="pcb" data-pl="next" aria-label="Passer à la suite">${pi('next')}</button></div><p class="pnx">${nxE&&!(isR&&nxS&&nxS.q!==a.q)?'Ensuite : '+X[nxE.k].n+' · ':nxE?'':'Dernier exercice · '}<i id="plt"></i></p></div>`;plBar()};
const plClick=(a,f)=>{if(a==='x'){plClose();return}
 if(PY&&PY.ph==='run'){wake();sndPrime()}
 if(a==='ts'){wake();if(!PO.b){PO.b=1;try{localStorage.setItem('cap-oleron-son',JSON.stringify(PO))}catch(e){}plR()}sndPrime('test');sndPlay('test');return}
 if(/^t[bvk]$/.test(a)){const k=a[1];PO[k]=PO[k]?0:1;try{localStorage.setItem('cap-oleron-son',JSON.stringify(PO))}catch(e){}if(k==='k'&&PY&&PY.ph==='run')awake(PO.k);if(k==='v'&&!PO.v)try{speechSynthesis.cancel()}catch(e){}if(PY){const pz=PY.pz;plR();if(pz)plBar()}return}
 if(!PY){if(SETS[a])plOpen(a,f);return}
 if(PY.ph==='intro'){if(a==='go')plBegin();else if(/^n[123]$/.test(a))plOpen(PY.sk,1,+a[1]);else if(SETS[a])plOpen(a,f);return}
 if(PY.ph==='fin'){if(a==='log'){const n=Object.assign({},sj(today)),fx=(n.fx||[]).slice(0,4);if(fx.length<4){const m=Math.max(5,Math.round((PY.t1-PY.t0)/3e5)*5);fx.push({c:/^etir/.test(PY.sk)?'calm':'renfo',d:m});const L=Object.assign({},n.lo);L[FXK[fx.length-1]]={d:m,e:0,p:''};n.fx=fx;n.lo=L;ST.j[today]=n;touch(today);done()}cur=today;v='jour';plClose()}else if(SETS[a])plOpen(a,f);return}
 if(a==='pz'){if(PY.pz){PY.end=Date.now()+PY.rem;PY.lt=Date.now();PY.pz=0;wake();awake(1)}else{PY.rem=PY.end-Date.now();PY.pz=1}plR()}
 else if(a==='add'){if(PY.pz)PY.rem+=15000;else PY.end+=15000;PY.st[PY.i]=Object.assign({},PY.st[PY.i],{d:PY.st[PY.i].d+15});PY.ls=-1;plBar()}
 else if(a==='next')plDone(0);else if(a==='ok')plDone(1);else if(a==='prev')plPrev()};
setInterval(()=>{if(!PY||PY.pz||PY.ph!=='run')return;const now=Date.now(),a=PY.st[PY.i];if(now-PY.lt>3000)PY.end+=now-PY.lt-200;PY.lt=now;if(!a.d)return;const r=PY.end-now;if(r<=0){plDone(1);return}const s=Math.ceil(r/1000);if(s!==PY.ls){PY.ls=s;if(s<=3&&a.d>4)snd('tick');else if(a.c==='hold'&&a.d>=40&&s===Math.floor(a.d/2)){snd('half');vox('Moitié')}else if(a.c==='rest'&&a.d>=30&&s===10)vox('Dix secondes')}plBar()},100);
