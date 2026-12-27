/* ---- dessin anatomique : silhouette modelée, faisceaux musculaires, aquarelle ---- */
const ik=(x,y,tx,ty,l,s)=>{let dx=tx-x,dy=ty-y,d=Math.hypot(dx,dy)||1;if(d>2*l){tx=x+dx/d*2*l;ty=y+dy/d*2*l;dx=tx-x;dy=ty-y;d=2*l}const o=Math.sqrt(Math.max(0,l*l-d*d/4))*(s||1);return[[x,y],[x+dx/2+dy/d*o,y+dy/2-dx/d*o],[tx,ty]]};
const dir=(a,l)=>[Math.sin(a*Math.PI/180)*l,Math.cos(a*Math.PI/180)*l];
const mid=(p,q,k)=>[p[0]+(q[0]-p[0])*k,p[1]+(q[1]-p[1])*k],lp=mid;
const pl=(p,c,w)=>`<polyline points="${p.map(q=>q[0].toFixed(1)+','+q[1].toFixed(1)).join(' ')}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const dot=(p,r,c)=>`<circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="${r}" fill="${c}"/>`;
const ad=(p,v,k)=>[p[0]+v[0]*k,p[1]+v[1]*k],un=(a,b)=>{const l=Math.hypot(b[0]-a[0],b[1]-a[1])||1;return[(b[0]-a[0])/l,(b[1]-a[1])/l]};
const pf=(A,t)=>{const x=Math.max(0,Math.min(1,t))*(A.length-1),i=Math.min(A.length-2,Math.floor(x));return A[i]+(A[i+1]-A[i])*(x-i)};
const cr=(p,open)=>{const n=p.length,g=i=>open?p[Math.max(0,Math.min(n-1,i))]:p[(i+n)%n];let d='M'+p[0][0].toFixed(1)+' '+p[0][1].toFixed(1);for(let i=0;i<(open?n-1:n);i++){const a=g(i-1),b=g(i),c=g(i+1),e=g(i+2);d+='C'+(b[0]+(c[0]-a[0])/6).toFixed(1)+' '+(b[1]+(c[1]-a[1])/6).toFixed(1)+' '+(c[0]-(e[0]-b[0])/6).toFixed(1)+' '+(c[1]-(e[1]-b[1])/6).toFixed(1)+' '+c[0].toFixed(1)+' '+c[1].toFixed(1)}return d+(open?'':'Z')};
const INK='#2b2a26',SKIN='#efe4d2',HOT='#5d7f55',SC=.9;
const THI={F:[4.4,5.5,5.9,5.6,4.9,4.1,3.4,3,2.9],B:[5.6,5.6,5,4.5,4,3.5,3,2.7,2.6]},SHK={F:[2.9,2.6,2.3,2.1,1.9,1.7,1.5,1.4,1.4],B:[2.6,3.9,4.7,4.6,3.8,2.8,2,1.6,1.5]},UA={F:[2.3,2.6,3,2.9,2.5,2.1,1.9],B:[2.6,3.1,3.1,2.8,2.4,2,1.9]},FA={F:[2,2.5,2.4,2,1.6,1.4,1.3],B:[2,2.2,2.1,1.8,1.5,1.3,1.2]},TO={F:[4.4,4.9,5,5,5.5,6.4,6.9,6.3,4.4],B:[5.8,4.7,4,3.9,4.5,5.5,6,5.8,4.6]};
const sy=P=>{const m=P.F.map((v,i)=>(v+P.B[i])/2);return{F:m,B:m}},THIs=sy(THI),SHs=sy(SHK),UAs=sy(UA),FAs=sy(FA),K4={F:[4,4,4],B:[4,4,4]};
let BD=0,LITE=0,LT={};
const limb=(a,b,n,P,c0,c1)=>{const u=un(a,b),p=[],o=t=>BD*Math.sin(Math.PI*t);for(let i=0;i<=10;i++)p.push(ad(lp(a,b,i/10),n,pf(P.F,i/10)*SC+o(i/10)));p.push(ad(b,u,c1));for(let i=10;i>=0;i--)p.push(ad(lp(a,b,i/10),n,-pf(P.B,i/10)*SC+o(i/10)));p.push(ad(a,u,-c0));return cr(p)};
const band=(a,b,n,A,sg,t0,t1,i0,o1,c)=>{const at=(u,k)=>{const t=t0+(t1-t0)*u,w=pf(A,t)*SC,e=Math.pow(Math.sin(Math.PI*u),.5),m=w*(i0+o1)/2,hh=w*(o1-i0)/2*e;return ad(lp(a,b,t),n,sg*(m+hh*k)+BD*Math.sin(Math.PI*Math.max(0,Math.min(1,t))))};const N=LITE?6:12,o=[],i=[];for(let k=0;k<=N;k++){o.push(at(k/N,1));i.push(at(k/N,-1))}
 return`<path d="${cr(o.concat(i.reverse()))}" fill="${c.f}" fill-opacity="${c.o}" stroke="${c.s}" stroke-width=".3" stroke-opacity=".8"/>`+(LITE?'':[-.5,0,.5].map(k=>`<path d="${cr([...Array(N+1)].map((_,q)=>at(q/N,k)),1)}" fill="none" stroke="${c.s}" stroke-width=".16" opacity=".55"/>`).join(''))};
const CS={f:'#e8901f',o:.88,s:'#8a4a08'},CT={f:'#4f8fb5',o:.82,s:'#1f4a66'};
const PASS={f:'#c9977f',o:.5,s:'#7a5142'},TEN={f:'#f3ebd6',o:1,s:'#9a8d76'};
const loc=(C,fx,dn,P)=>P.map(q=>[C[0]+fx[0]*q[0]+dn[0]*q[1],C[1]+fx[1]*q[0]+dn[1]*q[1]]);
const HEAD=[[0,-5.1],[-2.6,-4.6],[-4.5,-2.2],[-4.6,.6],[-3.6,3],[-2.7,5],[-2.9,8.6],[1.7,8.6],[1.6,5.6],[3,5.3],[3.9,4.6],[4,3.5],[4.4,3],[4.1,2.3],[5.3,1.7],[4.3,-.2],[4.4,-1.5],[4,-3.3],[2.4,-4.7]].map(q=>[q[0]*.92,q[1]*.92]);
const FOOT=[[-1.7,-1.4],[-2.3,1],[-2.6,3.1],[-1,3.6],[3,3.6],[7.2,3.6],[8.6,3.1],[8.2,2],[5.4,1],[3,-.3],[1.7,-1.5]];
const HAND=[[-.6,-1.4],[2.4,-1.5],[4,-.6],[3.8,.9],[2,1.6],[-.6,1.3]];
const sil=(L,w,fill)=>`<g fill="${INK}" stroke="${INK}" stroke-width="${w}" stroke-linejoin="round">${L.map(d=>`<path d="${d}"/>`).join('')}</g><g fill="${fill||SKIN}">${L.map(d=>`<path d="${d}"/>`).join('')}</g>`;
const wcg=s=>LITE?s:`<g filter="url(#wc)">${s}</g>`;
const elas=(p,P)=>(p.bl?pl([P.lA[2],P.lB[2]],HOT,1.3):'')+(p.bd&&P.aA?pl([P.aA[2],p.bd],HOT,1.3):'')+(p.bf&&P.aA?pl([P.aA[2],P.lA[2]],HOT,1.3):'')+(p.bk&&P.lA?pl([p.bk,P.lA[1]],HOT,1.3):'')+(p.ba&&P.lA?pl([p.ba,P.lA[2]],HOT,1.3):'')+(p.ro?ROL(p.ro[0],p.ro[1]):'')+(p.bp?pl([[50,9],mid(P.lA[2],P.lB[2],.5)],HOT,1.3):'');
const man=(p0,mu,kk)=>{const p=Object.assign({},p0),on={};if(Array.isArray(mu))mu.forEach(c=>on[c]='P');else if(mu)['T','S','P'].forEach(r=>(mu[r]||[]).forEach(c=>on[c]=r));const AC={f:'#c23a1f',o:.4+.54*(kk===undefined?1:kk),s:'#6b160a'},C=c=>on[c]==='P'?AC:on[c]==='S'?CS:on[c]==='T'?CT:PASS;
 if(p.sw)return manF(p,on,C);
 const h=p.h,u=dir(p.t,1),n=ad(h,u,25),fr=[-u[1],u[0]],hu=dir(p.hd===undefined?p.t:p.hd,1),Hc=ad(n,hu,6.2),hf=[-hu[1],hu[0]];
 if(p.aa!==undefined){const q=dir(p.aa,23.8);p.a=[n[0]+q[0],n[1]+2+q[1],1]}
 const lA=ik(h[0],h[1],p.A[0],p.A[1],17,p.A[2]),lB=ik(h[0],h[1],p.B[0],p.B[1],17,p.B[2]),aA=p.a&&ik(n[0],n[1]+2,p.a[0],p.a[1],12,p.a[2]),aB=p.b&&ik(n[0],n[1]+2,p.b[0],p.b[1],12,p.b[2]);
 const LG=(l,P)=>{const dT=un(l[0],l[1]),dS=un(l[1],l[2]),fT=[dT[1],-dT[0]],fS=[dS[1],-dS[0]],fx=dir(P[3]===undefined?90:P[3],1);let dn=[-fx[1],fx[0]];if(dn[0]*dS[0]+dn[1]*dS[1]<-.2)dn=[-dn[0],-dn[1]];return{fT,fS,s:[limb(l[0],l[1],fT,THI,2,1),limb(l[1],l[2],fS,SHK,1.4,.6),cr(loc(l[2],fx,dn,FOOT))]}};
 const LM=(l,G,q,hh,g,c,ti)=>band(l[0],l[1],G.fT,THI.B,-1,.2,.95,.12,.9,hh)+band(l[0],l[1],G.fT,THI.F,1,.04,.86,-.25,.5,q)+band(l[0],l[1],G.fT,THI.F,1,.1,.9,.42,.95,q)+band(l[0],l[1],G.fT,THI.F,1,.84,1.02,.2,.8,TEN)+band(l[0],l[1],G.fT,THI.B,-1,-.32,.34,-.1,.96,g)
  +band(l[1],l[2],G.fS,SHK.B,-1,.02,.6,.1,.95,c)+band(l[1],l[2],G.fS,SHK.B,-1,.34,.8,0,.8,c===PASS?PASS:Object.assign({},c,{o:c.o*.7}))+band(l[1],l[2],G.fS,SHK.B,-1,.56,1.02,.25,.9,TEN)+band(l[1],l[2],G.fS,SHK.F,1,.05,.72,.15,.92,ti);
 const AR=a=>{const dU=un(a[0],a[1]),dF=un(a[1],a[2]),fU=[dU[1],-dU[0]],fF=[dF[1],-dF[0]];return{fU,fF,s:[limb(a[0],a[1],fU,UA,1.6,.8),limb(a[1],a[2],fF,FA,.8,.4),cr(loc(a[2],dF,fF,HAND))]}};
 const gA=LG(lA,p.A),gB=LG(lB,p.B),rA=aA&&AR(aA),rB=aB&&AR(aB),tg=(a,b,nn,A,sg,t,k)=>ad(lp(a,b,t),nn,sg*pf(A,t)*SC*k);
 BD=p.cv||0;const core=[limb(h,n,fr,TO,3,1.6)],
  tm=band(h,n,fr,TO.B,-1,.04,.5,.3,.92,C('er'))+band(h,n,fr,TO.B,-1,.34,.9,.05,.92,C('la'))+band(h,n,fr,TO.B,-1,.8,1.08,.2,.9,C('tz'))+band(h,n,fr,TO.F,1,.08,.6,.46,.94,C('ab'))+band(h,n,fr,TO.F,1,.12,.6,-.1,.4,C('ab'))+band(h,n,fr,TO.F,1,.62,.95,.2,.95,C('pe')),
  tl=LITE?'':[.2,.33,.46].map(t=>pl([ad(tg(h,n,fr,TO.F,1,t,.5),fr,BD*Math.sin(Math.PI*t)),ad(tg(h,n,fr,TO.F,1,t,.92),fr,BD*Math.sin(Math.PI*t))],'#f3ebd6',.5)).join('');
 const T={ab:ad(tg(h,n,fr,TO.F,1,.36,.7),fr,BD),er:ad(tg(h,n,fr,TO.B,-1,.28,.6),fr,BD),la:ad(tg(h,n,fr,TO.B,-1,.6,.5),fr,BD),tz:tg(h,n,fr,TO.B,-1,.95,.55),pe:tg(h,n,fr,TO.F,1,.8,.6)};BD=0;
 core.push(cr(loc(Hc,hf,[-hu[0],-hu[1]],HEAD)));
 Object.assign(T,{qA:tg(lA[0],lA[1],gA.fT,THI.F,1,.45,.55),hA:tg(lA[0],lA[1],gA.fT,THI.B,-1,.6,.55),gA:tg(lA[0],lA[1],gA.fT,THI.B,-1,.03,.55),cA:tg(lA[1],lA[2],gA.fS,SHK.B,-1,.3,.55),tA:tg(lA[1],lA[2],gA.fS,SHK.F,1,.35,.55),qB:tg(lB[0],lB[1],gB.fT,THI.F,1,.4,.55),hB:tg(lB[0],lB[1],gB.fT,THI.B,-1,.6,.55),cB:tg(lB[1],lB[2],gB.fS,SHK.B,-1,.3,.55)});
 if(aA)Object.assign(T,{de:ad(aA[0],un(aA[0],aA[1]),1.5),bi:tg(aA[0],aA[1],rA.fU,UA.F,1,.5,.5),tr:tg(aA[0],aA[1],rA.fU,UA.B,-1,.5,.5),fa:tg(aA[1],aA[2],rA.fF,FA.F,1,.3,.4)});
 const pts=[h,n,ad(Hc,hu,5),ad(Hc,hf,5),lA[1],lA[2],lB[1],lB[2]].concat(aA?[aA[1],aA[2]]:[],aB?[aB[1],aB[2]]:[]);T.bb=[Math.min(...pts.map(q=>q[0]))-6,Math.min(...pts.map(q=>q[1]))-6,Math.max(...pts.map(q=>q[0]))+7,Math.max(...pts.map(q=>q[1]))+5];LT=T;
 const AM_=(a,r)=>band(a[0],a[1],r.fU,UA.F,1,.1,.95,.1,.92,C('bi'))+band(a[0],a[1],r.fU,UA.B,-1,.12,.95,.1,.92,C('tr'))+band(a[0],a[1],r.fU,UA.F,1,-.25,.5,-.9,.95,C('de'))+band(a[1],a[2],r.fF,FA.F,1,.02,.7,.05,.92,C('fa'))+band(a[1],a[2],r.fF,FA.B,-1,.02,.7,.05,.92,C('fa'));
 const fc=fr,bag=p.bag?(q=>pl(q,INK,(p.bag>1?10:7)+1)+pl(q,'#9aa77c',p.bag>1?10:7))([ad(ad(h,u,9),fc,-9),ad(ad(h,u,20),fc,-9)]):'';
 return(aB?`<g opacity=".8">${sil(rB.s,.6,'#e7dcc8')}</g>`:'')+`<g opacity=".72">${sil(gB.s,.7,'#ece1cf')}${wcg(LM(lB,gB,C('qB'),C('hB'),PASS,C('cB'),PASS))}</g>`+bag+sil(core.concat(gA.s),.7)+wcg(tm)+tl+wcg(LM(lA,gA,C('qA'),C('hA'),C('gA'),C('cA'),C('tA')))+(aA?sil(rA.s,.7)+wcg(AM_(aA,rA)):'')+elas(p,{lA,lB,aA})};
/* vue de face ou de dos (suspensions, papillon, torsion) */
const manF=(p,on,C)=>{const h=p.h,n=[h[0],h[1]-25],w=p.sw,sd=p.sd||0,sL=[n[0]-w,n[1]+sd],sR=[n[0]+w,n[1]+sd],hL=[h[0]-3.5,h[1]],hR=[h[0]+3.5,h[1]],H=[n[0],n[1]-7.4];
 const lA=ik(hL[0],hL[1],p.A[0],p.A[1],17,p.A[2]),lB=ik(hR[0],hR[1],p.B[0],p.B[1],17,p.B[2]),aA=ik(sL[0],sL[1],p.a[0],p.a[1],12,p.a[2]),aB=ik(sR[0],sR[1],p.b[0],p.b[1],12,p.b[2]);
 const nn=(a,b)=>{const d=un(a,b);return[d[1],-d[0]]},q2=C(on.ad?'ad':'qA');
 const LG=(l,P)=>{const fx=dir(P[3]===undefined?90:P[3],1);return[limb(l[0],l[1],nn(l[0],l[1]),THIs,2,1),limb(l[1],l[2],nn(l[1],l[2]),SHs,1.4,.6),cr(loc(l[2],fx,[-fx[1],fx[0]],FOOT.map(q=>[q[0]*.7,q[1]-1])))]};
 const AR=a=>[limb(a[0],a[1],nn(a[0],a[1]),UAs,1.6,.8),limb(a[1],a[2],nn(a[1],a[2]),FAs,.8,.4),cr(loc(a[2],un(a[1],a[2]),nn(a[1],a[2]),HAND))];
 const LM=l=>[1,-1].map(s=>band(l[0],l[1],nn(l[0],l[1]),THIs.F,s,.08,.92,.05,.92,q2)+band(l[1],l[2],nn(l[1],l[2]),SHs.F,s,.04,.7,.05,.92,PASS)).join('');
 const AM_=a=>[1,-1].map(s=>band(a[0],a[1],nn(a[0],a[1]),UAs.F,s,.1,.95,.05,.92,C('bi'))+band(a[1],a[2],nn(a[1],a[2]),FAs.F,s,.02,.72,.05,.92,C('fa'))).join('')+band(a[0],a[1],nn(a[0],a[1]),UAs.F,1,-.2,.42,-.95,.95,C('de'));
 const torso=cr([[sL[0]-1.6,sL[1]-.4],[n[0],n[1]+sd*.4-2],[sR[0]+1.6,sR[1]-.4],[sR[0]+.6,n[1]+8],[h[0]+4.9,h[1]-9],[h[0]+6.2,h[1]],[h[0],h[1]+2.6],[h[0]-6.2,h[1]],[h[0]-4.9,h[1]-9],[sL[0]-.6,n[1]+8]]);
 const head=`M${(H[0]-4.2).toFixed(1)} ${H[1].toFixed(1)}a4.2 5 0 1 0 8.4 0a4.2 5 0 1 0 -8.4 0Z`,neck=limb([n[0],n[1]-1],[n[0],n[1]-4.5],[1,0],{F:[2.2,2.2],B:[2.2,2.2]},1,1);
 const mid2=[h[0],h[1]-8],tm=p.face?[1,-1].map(s=>band([n[0],n[1]+9],[h[0],h[1]-1],[1,0],{F:[2.6,2.6]}.F,s,0,1,.06,.95,C('ab'))+band([n[0],n[1]+1.5],[n[0],n[1]+9],[1,0],[w,w],s,0,1,.08,.92,C('pe'))).join(''):[1,-1].map(s=>band([n[0],n[1]+sd+2],mid2,[1,0],[w+.4,4.2],s,0,1,.1,.95,C('la'))+band([n[0],n[1]-3.5],[n[0],n[1]+9],[1,0],[1,w*.8,1],s,0,1,.05,.9,C('tz'))).join('');
 const T={la:[n[0]-w*.6,n[1]+10],tz:[n[0]+2,n[1]+2],ab:[n[0]+1.6,n[1]+14],pe:[n[0]-3,n[1]+5],de:aA[0],bi:mid(aA[0],aA[1],.5),fa:mid(aA[1],aA[2],.35),ad:mid(lA[0],lA[1],.45),qA:mid(lA[0],lA[1],.45)};
 const pts=[h,sL,sR,[H[0],H[1]-5],lA[1],lA[2],lB[1],lB[2],aA[1],aA[2],aB[1],aB[2]];T.bb=[Math.min(...pts.map(q=>q[0]))-6,Math.min(...pts.map(q=>q[1]))-6,Math.max(...pts.map(q=>q[0]))+6,Math.max(...pts.map(q=>q[1]))+5];LT=T;
 const face=p.face?dot([H[0]-1.6,H[1]+.4],.45,INK)+dot([H[0]+1.6,H[1]+.4],.45,INK)+`<path d="M${H[0]-4.1} ${H[1]-1}a4.2 5 0 0 1 8.2 0q-4.1 -3 -8.2 0" fill="#4a3a2e"/>`:'',bag=p.bag?`<rect x="${n[0]-5}" y="${n[1]+sd+5}" width="10" height="13" rx="2.5" fill="#9aa77c" stroke="${INK}" stroke-width=".5"/>`:'';
 return sil([torso,neck,head].concat(LG(lA,p.A),LG(lB,p.B),AR(aA),AR(aB)),.7)+wcg(tm+LM(lA)+LM(lB)+AM_(aA)+AM_(aB))+face+bag+elas(p,{lA,lB,aA})};
const nu=(x,y,k)=>typeof x==='number'?x+(y-x)*k:x;
const mix=(p,q,k)=>{const r={};for(const z in p)r[z]=Array.isArray(p[z])&&q[z]?p[z].map((v,i)=>i===2?(k<.5?v:q[z][2]):nu(v===undefined?90:v,q[z][i]===undefined?90:q[z][i],k)):typeof p[z]==='number'&&q[z]!==undefined?nu(p[z],q[z],k):p[z];return r};
const box=(x,y,w)=>`<rect x="${x}" y="${y}" width="${w}" height="${92-y}" fill="#e9dfc9" stroke="${INK}" stroke-width=".5"/>`;
const G=pl([[0,92],[100,92]],INK,.5),BAR=pl([[22,9],[78,9]],INK,2.2);
const wood=(a,b)=>pl([a,b],INK,5)+pl([a,b],'#c2a074',4);
const POT=wood([93,4],[93,91]),MUR=pl([[82,6],[82,92]],INK,.6)+`<rect x="82" y="6" width="5" height="86" fill="#ded6c4"/>`,POL=wood([4,4],[4,91]);
const DEV=`<path d="M38 0L93 100H112V0Z" fill="#ddd5c3" stroke="${INK}" stroke-width=".5"/>`+[[43.7,8],[47,14],[53.5,26],[57.5,34],[66,50],[75,66],[80,75.5]].map(q=>`<circle cx="${q[0]}" cy="${q[1]}" r="2.4" fill="#4f6b73" stroke="${INK}" stroke-width=".4"/>`).join('');
const hang=(y,sd,ly,o)=>Object.assign({h:[50,y+25],t:180,sw:7,sd,a:[38,9,1],b:[62,9,-1],A:[46,ly,-1,0],B:[54,ly,1,0]},o||{});
