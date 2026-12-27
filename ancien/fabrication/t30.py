from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris'); g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
    g.clock.install(time='2026-12-26T10:40:00+01:00'); g.goto('http://localhost:8767/#sport'); g.clock.run_for(1200)
    g.click('#minis [data-v=job]'); g.clock.run_for(200); print('cartes :',g.locator('.vjb').count(),'| scores :',g.evaluate("[].map.call(document.querySelectorAll('.vjs b'),e=>e.textContent).join(' ')"))
    print('détail du score :',g.evaluate("(()=>{const d=[].filter.call(document.querySelectorAll('.vjb'),e=>e.querySelector('.vjk'))[0];return d?d.querySelector('.vjk').innerText.replace(/\\n+/g,' | '):'aucun'})()"))
    g.evaluate("document.querySelectorAll('[data-voi][data-vv=\"5\"]')[1].click()"); g.clock.run_for(150); g.evaluate("document.querySelectorAll('.vjb')[2].querySelector('[data-vof][data-vv=p]').click()"); g.clock.run_for(150)
    g.click('[data-vjs=i]'); g.clock.run_for(150); print('tri intérêt, 1re :',g.evaluate("document.querySelector('.vjb .vjm>b').textContent"),'|',g.evaluate("document.querySelector('.vjb .vst5')&&document.querySelector('.vjb .vst5').textContent"))
    g.click('#nav [data-vofl=p]'); g.clock.run_for(150); print('filtre postulé :',g.inner_text('.vjc'),'|',g.locator('.vjb').count())
    g.reload(); g.clock.run_for(1200); g.click('#minis [data-v=job]'); print('après rechargement :',g.inner_text('#nav').replace('\n',' '))
    g.click('#minis [data-v=jour]'); g.evaluate("(document.querySelector('[data-vgo=of]')||{click(){}}).click()"); g.clock.run_for(200); print('depuis Aujourd’hui :',g.evaluate("document.documentElement.dataset.v"))
    g.click('#minis [data-v=veille]'); g.clock.run_for(200); print('onglets veille :',g.inner_text('#nav').replace('\n',' | '),'| pastilles :',g.inner_text('.vrf').replace('\n',' '))
    g.click('[data-vru=culture]'); g.clock.run_for(150); print('rubrique culture :',g.locator('.va1,.va2').count(),'sujets'); g.evaluate("document.querySelector('.vmore')&&0"); g.click('[data-vru=\"\"]'); g.clock.run_for(150); print('à la une :',g.locator('.vru').count(),'rubriques,',g.locator('.vmore').count(),'liens « autres sujets »')
    g.evaluate("document.querySelector('.vmore').click()"); g.clock.run_for(150); print('après « autres sujets » :',g.evaluate("document.querySelector('.vrf [aria-pressed=true]').textContent")); print(E)
