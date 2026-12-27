import re,sys
from playwright.sync_api import sync_playwright
sh=open('shell9.html').read()
defs=re.search(r'<svg width="0" height="0".*?</svg>',sh,re.S).group(0)
css=re.search(r':root\{[^}]*\}',sh).group(0)
keys=sys.argv[2].split(',')
d=open('draw9.js').read(); e=open('eng.js').read(); e2=open('eng13.js').read()
d=d.replace(e,e2,1)
js=d+open('add13.js').read()+"""
let play=false;const lv=()=>'';
const KS=%s;let o='';
const cell=(bg,p,m,t)=>`<figure><svg viewBox="-4 -4 118 104" width="300">${bg}${man(p,m)}</svg><figcaption>${t}</figcaption></figure>`;
KS.forEach(k=>{const [kk,l]=k.split(':'),x=gx(kk,l||'');x.p.forEach((q,i)=>{o+=cell(x.bg||'',q[1],x.m,k+' '+(i+1)+' '+q[0]);});
 if(x.p[1])o+=cell(x.bg||'',mix(x.p[0][1],x.p[1][1],.5),x.m,k+' mi-chemin')});
document.body.insertAdjacentHTML('beforeend','<div class=g>'+o+'</div>');
"""%keys
html='<meta charset=utf-8><style>'+css+'body{background:#f4f0e6;margin:8px;font:12px sans-serif}.g{display:flex;flex-wrap:wrap}figure{margin:2px;border:1px solid #ccc}svg{display:block}</style>'+defs+'<script>'+js+'</script>'
open('/tmp/dbg.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':int(sys.argv[3]) if len(sys.argv)>3 else 940,'height':600}); E=[]; g.on('pageerror',lambda e:E.append(str(e)))
    g.goto('file:///tmp/dbg.html'); g.wait_for_timeout(300); g.screenshot(path=sys.argv[1],full_page=True); print(E)
