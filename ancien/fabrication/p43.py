# --- import d'une liste par lien : #import=<base64url d'un JSON [[k,t,a,s,d,w,r],...]> (le fragment ne quitte pas le téléphone) ---
p=RA(p,"const lImg=id=>{",r"""const liImport=()=>{const m=/[#&]import=([A-Za-z0-9_-]+)/.exec(location.hash||'');if(!m)return;let L=[];try{const b=atob(m[1].replace(/-/g,'+').replace(/_/g,'/'));L=JSON.parse(decodeURIComponent(escape(b)))}catch(e){L=[]}
 const T=fmtD(today),nw=[];if(Array.isArray(L))liSave(e=>{L.slice(0,400).forEach(q=>{if(!Array.isArray(q)||LKS.indexOf(q[0])<0||typeof q[1]!=='string'||!q[1].trim())return;const r={k:q[0],t:q[1].trim().slice(0,140)},id=lId(r);if(e.li.some(z=>z.i===id))return;nw.push(id);e.li.push({i:id,k:r.k,t:r.t,a:typeof q[2]==='string'?q[2]:'',y:0,w:typeof q[5]==='string'?q[5]:'',u:'',s:/^[ecf]$/.test(q[3])?q[3]:'e',n:'',r:typeof q[6]==='string'?q[6]:'',o:'',d:DK.test(q[4])?q[4]:T})})});
 v='veille';VS='kp';VLK='';try{history.replaceState(null,'',location.pathname+location.search+'#listes')}catch(e){}LIMP=nw.length;
 let i=0;const nx=()=>{if(i>=nw.length)return;lImg(nw[i++]);setTimeout(nx,700)};setTimeout(nx,800)};
let LIMP=-1;
const lImg=id=>{""")
p=RA(p,"let o=`<h2>Listes</h2><p class=\"vst\">Ce que tu veux lire, voir, écouter, et ce que tu en as pensé.</p>","let o=`<h2>Listes</h2><p class=\"vst\">Ce que tu veux lire, voir, écouter, et ce que tu en as pensé.</p>${LIMP>=0?`<p class=\"limp\">${LIMP?LIMP+' titre'+(LIMP>1?'s':'')+' ajouté'+(LIMP>1?'s':'')+'. Les couvertures arrivent une à une.':'Tous ces titres étaient déjà dans tes listes.'}</p>`:''}")
open('plan9.js','w').write(p)
h=RA(h,"draw();ridge();link().catch(()=>{});","liImport();draw();ridge();link().catch(()=>{});")
CSS="\n.limp{margin:12px 0 0;padding:11px 14px;border-radius:12px;background:#e3eedf;color:#24462c;font:600 14.5px/1.35 var(--sans)}html[data-th=dark] .limp{background:#22402c;color:#d4ecd8}\n"
i=h.rindex('</style>');h=h[:i]+CSS+h[i:]
open('shell9.html','w').write(h)
