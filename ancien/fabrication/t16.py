from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':390,'height':900},timezone_id='Europe/Paris'); g=c.new_page(); E=[]
    g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
    g.clock.set_fixed_time('2026-12-24T13:00:00+01:00'); g.goto('file:///home/claude/cap/index.html#sport'); g.wait_for_timeout(300)
    J=lambda: g.evaluate("()=>[...document.querySelectorAll('details.sx summary')].slice(0,5).map(x=>x.innerText.replace(/\\n/g,' ')+(x.querySelector('.zst.ok')?' [OK]':''))")
    g.evaluate("()=>document.querySelector('[data-qd]').click()"); g.wait_for_timeout(200); print('A cocher 1:',J())
    g.click('nav [data-v=sem]'); g.click('.sub [data-v=sem]'); g.wait_for_timeout(200)
    print('B semaine:',g.evaluate("()=>[...document.querySelectorAll('.wk button')][3].innerText.replace(/\\n/g,' | ')"))
    g.click('.sub [data-v=mois]'); print('C mois:',g.evaluate("()=>document.querySelector('[data-d=\"3\"]').innerText.replace(/\\n/g,' ')"))
    g.click('#minis [data-v=jour]'); g.evaluate("document.querySelector('[data-set=k][data-val=y]').click()"); g.click('nav [data-v=sem]'); g.wait_for_timeout(200)
    print('D tout fait semaine:',g.evaluate("()=>[...document.querySelectorAll('.wk button')][3].innerText.replace(/\\n/g,' | ')"))
    g.reload(); g.wait_for_timeout(300); print('E reload jour:',J())
    g.evaluate("()=>document.querySelector('[data-qd]').click()"); g.wait_for_timeout(200); print('F décoche 1 après tout fait:',J())
    print(E)
