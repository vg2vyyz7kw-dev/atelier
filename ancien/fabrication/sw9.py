from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_context(viewport={'width':360,'height':780},timezone_id='Europe/Paris').new_page(); E=[]
    g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
    g.clock.set_fixed_time('2026-12-22T17:30:00+01:00'); g.goto('file:///home/claude/cap/index.html#sport')
    r=g.evaluate("""()=>{const bad=[],q=s=>document.querySelector(s),chk=w=>{if(/undefined|NaN|\\[object/.test(q('#main').innerHTML))bad.push(w);if(document.documentElement.scrollWidth>360)bad.push('large '+w)};let n=0;
    q('[data-s="-1"]').click();for(let i=0;i<105;i++){chk('jour '+i);n+=document.querySelectorAll('.xb').length;if(i<104)q('[data-s="1"]').click()}
    q('nav [data-v=exos]').click();chk('seq');q('[data-xm=ex]').click();for(const b of [...document.querySelectorAll('[data-xg]')].map(x=>x.dataset.xg)){[...document.querySelectorAll('[data-xg]')].filter(x=>x.dataset.xg===b)[0].click();chk(b);for(const d of [...document.querySelectorAll('details.xl')].map(x=>x.dataset.xk)){const D=q('details.xl[data-xk='+d+']');D.open=true;D.querySelector('.xlb').innerHTML=D.querySelector('.xlb').innerHTML||'';D.dispatchEvent(new Event('toggle'));const bb=D.querySelector('.xlb');if(!bb.innerHTML.length){bad.push('vide '+d)}for(const k of [...D.querySelectorAll('[data-nv]')].map(x=>[x.dataset.nv,x.dataset.l])){const e=q('details.xl[data-xk='+d+'] [data-nv='+k[0]+'][data-l="'+k[1]+'"]');if(!e){bad.push('nobtn '+b+' '+k.join());continue}e.click();chk(k.join())}}}
    for(const v of ['sem','mois','vol','prog']){q('nav [data-v=sem]').click();q('.sub [data-v='+v+']').click();chk(v)}q('.sub [data-v=guide]').click();chk('guide');return{bad,n}}""")
    print(r,E[:3])
