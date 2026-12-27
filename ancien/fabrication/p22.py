# --- la page vérifie elle-même si une version plus récente est en ligne ---
BID=str(int(__import__('time').time()))
open('/home/claude/cap/version.txt','w').write(BID)
a="const web=()=>{if(!/^https?:$/.test(location.protocol)){syn(0);return}"
assert h.count(a)==1
h=h.replace(a,a+"\n try{fetch('version.txt?'+Date.now(),{cache:'no-store'}).then(r=>r.ok?r.text():'').then(t=>{t=(t||'').trim();if(/^\\d{9,11}$/.test(t)&&+t>"+BID+"&&sessionStorage.getItem('cap-ver')!==t){sessionStorage.setItem('cap-ver',t);location.replace(location.pathname+'?v='+t)}}).catch(()=>{})}catch(e){}")
open('shell9.html','w').write(h)
