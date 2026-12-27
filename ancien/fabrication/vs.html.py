from playwright.sync_api import sync_playwright
h='''<style>:root{--bg:#fff;--ink:#11292f;--mut:#51666b;--line:#dfe5e3;--soft:#f3f5f2;--run:#0f6b79;--bloc:#b94a24;--renfo:#f1ba4e;--calm:#cfe2db;--hot:#ef5a29;--sk:#d29a74;--sk2:#a87350;--te:#2b8c97;--te2:#1e6670;--sh:#17343d;--sh2:#0e242b;--so:#11292f;--so2:#0a191d;--ha:#3a2418;--rock:#c9d0cc;--wood:#a77f5b;--bag:#f1ba4e}body{margin:4px;font:11px sans-serif;display:grid;grid-template-columns:repeat(9,1fr);gap:4px}div{background:#f3f5f2}svg{display:block;width:100%}</style><script>let play=true;'''+open('draw7.js').read()+'''
document.body.innerHTML=Object.keys(X).map(k=>['f','','d'].map(l=>l&&!(VA[k]&&VA[k][l])?'':'<div>'+big(k,l)+k+' '+(l||'n')+'</div>').join('')).join('')+TE.map(t=>'<div style="grid-column:span 2">'+duo(t)+'</div>').join('');
document.querySelectorAll('g[data-k]').forEach(g=>{const x=gx(g.dataset.k,g.dataset.l);g.innerHTML=man(x.p[1][1],x.m)})</script>'''
open('vs.html','w').write('<!DOCTYPE html><html><head><meta charset=utf-8>'+h.replace('<script>','</head><body><script>',1))
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1700,'height':900});g.on('pageerror',lambda e:print('ERR',e))
    g.goto('file:///home/claude/w/vs.html');g.screenshot(path='/tmp/vs.png',full_page=True)
