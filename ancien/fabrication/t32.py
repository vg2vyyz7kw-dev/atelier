from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris'); g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
    g.clock.install(time='2026-12-27T10:40:00+01:00'); g.goto('http://localhost:8767/#sport'); g.clock.run_for(1200)
    g.click('#minis [data-v=veille]'); g.clock.run_for(200)
    print('pastilles :',g.inner_text('.vrf').replace('\n',' '))
    print('rubriques à la une :',g.evaluate("[].map.call(document.querySelectorAll('.vrh b'),e=>e.textContent).join(' | ')"))
    g.click('[data-vru=fond]'); g.clock.run_for(200); g.click('.va1'); g.clock.run_for(200)
    print('article :',g.inner_text('.vart h2')[:50],'|',g.inner_text('.vam'),'| sommaire :',g.locator('.vtoc button').count(),'| h4 :',g.locator('.vart .vt h4').count(),'| longueur texte :',g.evaluate("document.querySelector('.vart .vt').innerText.length"),'| compteur :',g.inner_text('.vab span'))
    y0=g.evaluate("scrollY"); g.evaluate("document.querySelector('[data-vhd=\"3\"]').click()"); g.clock.run_for(200); print('saut sommaire : scroll',y0,'→',g.evaluate("Math.round(scrollY)"),'| titre visé à',g.evaluate("Math.round(document.querySelectorAll('.vart .vt h4')[3].getBoundingClientRect().top)"),'px du haut')
    print('largeur page :',g.evaluate("document.documentElement.scrollWidth"))
    g.click('[data-vnx]'); g.clock.run_for(200); print('article suivant :',g.inner_text('.vart h2')[:50])
    g.evaluate("document.querySelector('[data-va=\"\"]').click()"); g.clock.run_for(200); g.click('[data-vru=langue]'); g.clock.run_for(200)
    print('langue :',g.locator('.vru .vit').count(),'fiches'); g.evaluate("document.querySelector('.vru .vit summary').click()"); g.clock.run_for(150)
    g.evaluate("document.querySelector('.vru .vit [data-vlu]').click()"); g.clock.run_for(150); print('fiche lue :',g.locator('.vru .vit.lu').count())
    g.click('[data-vru=\"\"]'); g.clock.run_for(150); print('à la une, langue :',g.evaluate("document.querySelectorAll('.vru.c-langue .vit').length"),'fiches +',g.evaluate("(document.querySelector('.vru.c-langue .vmore')||{}).textContent"))
    g.click('[data-vs=quiz]'); g.clock.run_for(200); print('quiz, questions de l’édition :',g.locator('.vq2').count())
    sz=g.evaluate("(localStorage.getItem('cap-oleron-veille')||'').length"); print('mémoire veille :',sz,'caractères')
    # vieilles éditions allégées : on avance de 20 jours
    g.clock.install(time='2027-01-16T10:40:00+01:00') if False else None
    print(E)
    c2=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris'); g2=c2.new_page(); E2=[]; g2.on('pageerror',lambda e:E2.append(str(e))); g2.route('**/fonts.g*',lambda r:r.abort())
    g2.clock.install(time='2026-12-27T10:40:00+01:00'); g2.goto('http://localhost:8767/#sport'); g2.clock.run_for(1200)
    g2.click('#minis [data-v=veille]'); g2.clock.run_for(150); g2.click('[data-vru=fond]'); g2.clock.run_for(150); g2.click('.va1'); g2.clock.run_for(150); g2.click('[data-vkp]'); g2.clock.run_for(150)
    g2.clock.set_system_time('2027-01-16T10:40:00+01:00') if hasattr(g2.clock,'set_system_time') else None
    g2.reload(); g2.clock.run_for(1500)
    r=g2.evaluate("(()=>{const s=JSON.parse(localStorage.getItem('cap-oleron-veille')||'{}'),d=s['2026-12-27'];return d?{n:d.items.length,max:Math.max.apply(0,d.items.map(x=>x.x.length)),cats:d.items.map(x=>x.c).filter((c,i,a)=>a.indexOf(c)===i).join(',')}:null})()")
    print('20 jours plus tard, édition du 27/12 en mémoire :',r,'| date page :',g2.evaluate("new Date().toISOString().slice(0,10)")); print(E2)
