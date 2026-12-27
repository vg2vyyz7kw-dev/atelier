from playwright.sync_api import sync_playwright
import re,json
FF=re.search(r'FF="(.*?)"\n',open('t9.py').read(),re.S).group(1)
MOCK="""window.__db=JSON.parse(sessionStorage.getItem('__db')||'{}');window.claude={use:async n=>{if(n!=='db')return null;const snap=p=>({metadata:{fromCache:false},docs:Object.keys(__db).filter(k=>k.startsWith(p+'/')).map(k=>({id:k.slice(p.length+1),exists:true,data:()=>__db[k]}))});return{doc:k=>({set:async v=>{__db[k]=JSON.parse(JSON.stringify(v));sessionStorage.setItem('__db',JSON.stringify(__db))},onSnapshot:f=>setTimeout(()=>f({exists:k in __db,data:()=>__db[k],metadata:{fromCache:false}}),20)}),collection:p=>({onSnapshot:f=>setTimeout(()=>f(snap(p)),20)})}}}"""
rows="[].map.call(document.querySelectorAll('details.sx[id^=s-b-]>summary'),e=>e.innerText.replace(/\\n/g,' ')).join(' || ')"
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris',device_scale_factor=2); c.add_init_script(MOCK); c.add_init_script("try{localStorage.setItem('cap-oleron-seed1','1')}catch(e){}")
    g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
    g.clock.install(time='2026-12-23T18:30:00+01:00'); g.goto('file:///home/claude/cap/index.html'); g.add_style_tag(content=FF); g.clock.run_for(600); g.click('#anim')
    print('mercredi avant :',g.evaluate(rows))
    g.click('nav [data-v=sem]'); g.clock.run_for(200); print('semaine avant :',g.inner_text('.tot').replace('\n',' ')[:140]); g.click('nav [data-v=jour]')
    g.click('.go [data-s="-1"]'); g.clock.run_for(200); print('mardi :',g.inner_text('.go h2'),'|',g.evaluate(rows))
    g.click('[data-fxo]'); g.clock.run_for(100); g.click('[data-fxa=run]'); g.clock.run_for(300); print('formulaire :',g.inner_text('main h2'),'|',g.inner_text('.stp b'))
    g.click('[data-fe="4"]'); g.click('[data-ses=save]'); g.clock.run_for(600); print('mardi après :',g.evaluate(rows))
    g.click('.go [data-s="1"]'); g.clock.run_for(200)
    g.evaluate("document.getElementById('s-b-run').open=true"); g.click('#s-b-run [data-mvo]'); g.clock.run_for(200); print('choix :',g.evaluate("[].map.call(document.querySelectorAll('.mvd button'),b=>b.textContent+(b.disabled?'×':'')).join(' ')")); g.screenshot(path='/tmp/m1.png')
    g.click('.mvd [data-mvt="3"]'); g.clock.run_for(600); print('jeudi :',g.inner_text('.go h2'),'|',g.evaluate(rows)); print('  détail course :',g.evaluate("document.querySelector('details.sx[open] .sxb').innerText").replace('\n',' / ')[:330]); g.screenshot(path='/tmp/m2.png',full_page=True)
    g.click('.go [data-s="-1"]'); g.clock.run_for(200); print('mercredi après :',g.evaluate(rows))
    g.click('nav [data-v=sem]'); g.clock.run_for(200); print('semaine :',g.inner_text('.pil:last-of-type').replace('\n',' / ')[:420]); print('  totaux :',g.inner_text('.tot').replace('\n',' ')[:170]); g.screenshot(path='/tmp/m3.png',full_page=True)
    print('base :',g.evaluate("JSON.stringify(__db)"))
    g.reload(); g.add_style_tag(content=FF); g.clock.run_for(800); g.click('.go [data-s="1"]'); g.clock.run_for(200); print('après rechargement, jeudi :',g.evaluate(rows))
    # conflit : renfo jambes de lundi (S2) déplacé au vendredi veille de longue
    g.click('nav [data-v=sem]'); g.clock.run_for(100); g.click('.go [data-s="1"]'); g.clock.run_for(200); g.click('.wk [data-d="7"]')
    g.clock.run_for(200); print('lundi S2 :',g.inner_text('.go h2'),'|',g.evaluate(rows))
    g.evaluate("document.getElementById('s-b-jambes').open=true"); g.click('#s-b-jambes [data-mvo]'); g.clock.run_for(100); g.click('.mvd [data-mvt="11"]'); g.clock.run_for(500); print('vendredi S2 :',g.evaluate(rows),'| alerte :',g.evaluate("[].map.call(document.querySelectorAll('.al.wn'),e=>e.textContent).join(' ; ')"))
    g.click('nav [data-v=sem]'); g.clock.run_for(200); g.click('[data-mvr]'); g.clock.run_for(500); print('remis :',g.locator('[data-mvx]').count(), g.evaluate("JSON.stringify(__db['jours/j7']||null)"))
    g.click('nav [data-v=jour]'); g.clock.run_for(100)
    print('erreurs',E)
