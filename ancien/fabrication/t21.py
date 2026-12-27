from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris'); g=c.new_page(); E=[]
    g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
    g.clock.set_fixed_time('2026-12-27T10:00:00+01:00'); g.goto('http://localhost:8766/'); g.wait_for_timeout(900)
    rows=lambda: g.evaluate("()=>[...document.querySelectorAll('details.sx[id^=s-b-]>summary')].map(e=>e.innerText.replace(/\\n/g,' ')+(e.querySelector('.zst.ok')?' [OK]':'')).join(' || ')")
    print('dim 27 :',g.inner_text('.wkp').replace('\n',' '),'|',rows())
    g.click('nav [data-v=sem]'); g.wait_for_timeout(150)
    print('semaine :',g.evaluate("()=>[...document.querySelectorAll('.wk button')].slice(0,4).map(x=>x.innerText.replace(/\\n/g,' ')).join(' ## ')"))
    g.click('nav [data-v=jour]')
    # changer d'enchaînement : abB -> abC
    g.evaluate("()=>document.querySelector('[data-sq=abB][data-sv=abC]').click()"); g.wait_for_timeout(200); print('après échange :',rows())
    print('exos de la séance :',g.evaluate("()=>[...document.querySelectorAll('#s-b-abC .xb h3')].map(x=>x.innerText)"))
    g.evaluate("()=>document.querySelector('#s-b-abC [data-fv]').click()"); g.wait_for_timeout(150)
    g.reload(); g.wait_for_timeout(900); print('après rechargement :',rows())
    g.click('nav [data-v=exos]'); g.click('[data-fo=fav]'); print('préférés :',g.evaluate("()=>[...document.querySelectorAll('.xb h3')].map(x=>x.innerText)"))
    g.click('[data-fo=fav]'); print('familles :',g.evaluate("()=>[...document.querySelectorAll('.fam')].map(x=>x.innerText+' '+x.nextElementSibling.children.length)"))
    g.click('nav [data-v=guide]'); print('guide :',g.evaluate("()=>[...document.querySelectorAll('#main .dh, #main .gx>summary')].map(x=>(x.className=='dh'?'## ':'')+x.innerText.trim()).join(' | ')"))
    g.evaluate("()=>document.querySelector('#s-port summary').click()"); g.wait_for_timeout(100); print('portions :',g.inner_text('#s-port')[:160].replace('\n',' '))
    g.click('nav [data-v=jour]'); g.evaluate("()=>document.querySelector('[data-goto=eat]')&&document.querySelector('[data-goto=eat]').click()"); g.wait_for_timeout(150); print('goto eat ouvert :',g.evaluate("()=>document.querySelector('#s-eat')&&document.querySelector('#s-eat').open"))
    # bilan puis restauration dans un contexte neuf
    bil=g.evaluate("()=>{let t='';const o=document.execCommand;navigator.clipboard={writeText:x=>{t=x;return Promise.resolve()}};document.querySelector('#bil').click();return t}")
    print('bilan :',bil[:90])
    c2=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris'); g2=c2.new_page(); g2.on('pageerror',lambda e:E.append(str(e))); g2.route('**/fonts.g*',lambda r:r.abort())
    g2.on('dialog',lambda d:d.accept(bil)); g2.clock.set_fixed_time('2026-12-27T10:00:00+01:00'); g2.goto('http://localhost:8766/'); g2.wait_for_timeout(900)
    g2.evaluate("()=>document.querySelector('#rst').click()"); g2.wait_for_timeout(300); print('restauré :',g2.inner_text('#rst'),'|',g2.evaluate("()=>[...document.querySelectorAll('details.sx[id^=s-b-]>summary')].map(e=>e.innerText.replace(/\\n/g,' ')).join(' || ')"))
    print(E)
