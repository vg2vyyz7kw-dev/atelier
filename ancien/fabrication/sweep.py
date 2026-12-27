from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':360,'height':780},timezone_id='Europe/Paris'); g=c.new_page(); E=[]
    g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
    g.clock.set_fixed_time('2026-12-22T16:50:00+01:00'); g.goto('file:///home/claude/cap/index.html')
    r=g.evaluate("""()=>{const bad=[],q=s=>document.querySelector(s),chk=w=>{const t=q('#main').innerText;if(/undefined|NaN|\\[object/.test(q('#main').innerHTML))bad.push(w);if(document.documentElement.scrollWidth>360)bad.push('large '+w)};let ses=0,st=0;
    q('[data-s="-1"]').click();
    for(let i=0;i<105;i++){chk('jour '+i);const ks=[...document.querySelectorAll('[data-open].se')].map(b=>b.dataset.open);if(new Set(ks).size!==ks.length)bad.push('doublon '+i);
      for(const k of ks){q('.se[data-open='+k+']').click();ses++;chk(i+' '+k);const go=q('[data-ses=go]');if(go){go.click();for(let n=0;n<9;n++){st++;chk(i+' '+k+' étape '+n);if(q('[data-ses=save]'))break;q('.bt .cta').click()}}q('[data-ses=quit]').click()}
      const nx=q('[data-s="1"]');if(i<104)nx.click()}
    for(const v of ['sem','mois','vol','prog','exos','guide']){(q('nav [data-v='+v+']')||(q('nav [data-v=sem]').click(),q('.sub [data-v='+v+']'))).click();chk(v)}
    return{bad,ses,st}}""")
    print(r,E[:3])
    g.set_viewport_size({'width':375,'height':1100}); g.emulate_media(color_scheme='dark'); g.click('nav [data-v=jour]'); g.reload(); g.screenshot(path='/tmp/d1.png'); g.click('[data-s="1"]'); g.click('[data-open=jambes]'); g.click('[data-ses=go]'); g.wait_for_timeout(200); g.screenshot(path='/tmp/d2.png')
    g.emulate_media(color_scheme='light'); g.click('[data-ses=quit]'); g.click('[data-v=guide]'); g.click('[data-j=eat]'); g.screenshot(path='/tmp/d3.png'); g.click('[data-j=grimp]'); g.screenshot(path='/tmp/d4.png')
    g.set_viewport_size({'width':1000,'height':1100}); g.click('[data-v=jour]'); g.screenshot(path='/tmp/d5.png')
