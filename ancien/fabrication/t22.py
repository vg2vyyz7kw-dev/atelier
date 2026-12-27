from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris'); g=c.new_page(); E=[]
    g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
    g.clock.set_fixed_time('2026-12-27T10:00:00+01:00'); g.goto('http://localhost:8766/'); g.wait_for_timeout(900)
    g.evaluate("()=>document.querySelector('[data-sq=abB][data-sv=abD]').click()"); g.wait_for_timeout(150)
    g.evaluate("()=>document.querySelector('[data-qd]').click()"); g.wait_for_timeout(150)
    bil=g.evaluate("()=>{let t='';Object.defineProperty(navigator,'clipboard',{value:undefined,configurable:true});document.execCommand=()=>{t=document.querySelector('textarea').value;return true};document.querySelector('#bil').click();return t}")
    print('bilan :',len(bil),bil[:120])
    c2=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris'); g2=c2.new_page(); g2.on('pageerror',lambda e:E.append(str(e))); g2.route('**/fonts.g*',lambda r:r.abort())
    g2.on('dialog',lambda d:d.accept(bil)); g2.clock.set_fixed_time('2026-12-27T10:00:00+01:00'); g2.goto('http://localhost:8766/'); g2.wait_for_timeout(900)
    g2.evaluate("()=>document.querySelector('#rst').click()"); g2.wait_for_timeout(400)
    print('restauré :',g2.inner_text('#rst'),'|',g2.evaluate("()=>[...document.querySelectorAll('details.sx[id^=s-b-]>summary')].map(e=>e.innerText.replace(/\\n/g,' ')+(e.querySelector('.zst.ok')?' [OK]':'')).join(' || ')"))
    print(E)
