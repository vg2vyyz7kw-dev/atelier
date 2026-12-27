/* ---- export Garmin : fichier d’entraînement .fit (course uniquement) ---- */
const fitSteps=(s,w)=>{const li=s.li.join(' '),n=+(/(\d+) × /.exec(li)||[])[1],r=+(/× (\d+) min/.exec(li)||[])[1],Q=s.b,o=[];
 if(n&&r&&(Q==='Côtes'||Q==='Allure soutenue')){const c=Q==='Côtes',a=+(/^(\d+) min/.exec(s.li[0])||[0,15])[1],z=+(/(\d+) min faciles/.exec(s.li[2]||'')||[0,10])[1];
  o.push({n:'Echauffement',d:a*60,i:2},{n:c?'Cote':'Soutenu',d:r*60,i:0},{n:c?'Descente trot':'Trot',d:120,i:4},{rep:n,from:1},{n:'Retour au calme',d:z*60,i:3})}
 else if(s.m>=110&&w>=5)o.push({n:'Course',d:1500,i:0},{n:'Marche',d:300,i:4},{rep:Math.ceil(s.m/30),from:0});
 else o.push({n:'Footing facile',d:s.m*60,i:0});
 return o};
const fitFile=(name,steps,now)=>{const B=[],u8=v=>B.push(v&255),u16=v=>{u8(v);u8(v>>8)},u32=v=>{u16(v&65535);u16(v>>>16)},str=(s,n)=>{for(let i=0;i<n;i++)u8(i<n-1&&i<s.length?s.charCodeAt(i)&127:0)};
 const asc=s=>(s.normalize?s.normalize('NFD'):s).replace(/[^\x20-\x7e]/g,'');
 const def=(l,g,f)=>{u8(64|l);u8(0);u8(0);u16(g);u8(f.length);f.forEach(x=>{u8(x[0]);u8(x[1]);u8(x[2])})};
 const t=Math.floor((now||Date.now())/1000)-631065600;
 def(0,0,[[0,1,0],[1,2,132],[2,2,132],[3,4,140],[4,4,134]]);u8(0);u8(5);u16(255);u16(0);u32(t);u32(t);
 def(1,26,[[4,1,0],[5,4,140],[6,2,132],[8,24,7]]);u8(1);u8(1);u32(32);u16(steps.length);str(asc(name),24);
 def(2,27,[[254,2,132],[0,16,7],[1,1,0],[2,4,134],[3,1,0],[4,4,134],[7,1,0]]);
 steps.forEach((s,i)=>{u8(2);u16(i);str(asc(s.n||''),16);if(s.rep){u8(6);u32(s.from);u8(2);u32(s.rep);u8(0)}else{u8(0);u32(s.d*1000);u8(2);u32(0);u8(s.i)}});
 const crc=a=>{const T=[0,0xCC01,0xD801,0x1400,0xF001,0x3C00,0x2800,0xE401,0xA001,0x6C00,0x7800,0xB401,0x5000,0x9C01,0x8801,0x4400];let c=0;a.forEach(b=>{let x=T[c&15];c=(c>>4)&0xFFF;c=c^x^T[b&15];x=T[c&15];c=(c>>4)&0xFFF;c=c^x^T[(b>>4)&15]});return c};
 const H=[14,0x20,0x54,0x08,B.length&255,(B.length>>8)&255,(B.length>>16)&255,0,46,70,73,84],hc=crc(H);H.push(hc&255,hc>>8);
 const all=H.concat(B),fc=crc(all);all.push(fc&255,fc>>8);return new Uint8Array(all)};
