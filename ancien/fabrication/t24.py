from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris'); g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
    g.goto('http://localhost:8767/#sport'); g.wait_for_timeout(800); g.click('nav [data-v=exos]')
    print('cartes :',g.locator('.sqc').count(),'| en-tête hauteur :',g.evaluate("document.querySelector('header').offsetHeight"))
    g.click('[data-xm=ex]'); fam=g.evaluate("[].map.call(document.querySelectorAll('[data-xg]'),e=>e.innerText.replace(/\\n/g,' '))"); print('familles :',fam)
    tot=0;nv=0
    for i in range(len(fam)):
        g.evaluate("document.querySelectorAll('[data-xg]')[%d].click()"%i); g.wait_for_timeout(80)
        ks=g.evaluate("[].map.call(document.querySelectorAll('details.xl'),e=>e.dataset.xk)"); tot+=len(ks)
        for k in ks:
            g.evaluate("document.querySelector('details.xl[data-xk=%s]>summary').click()"%k); g.wait_for_timeout(30)
            n=g.evaluate("(()=>{const d=document.querySelector('details.xl[data-xk=%s]');return [d.open,d.querySelector('.xlb svg')?1:0,d.querySelectorAll('[data-nv]').length]})()"%k)
            if not (n[0] and n[1]): print('KO',k,n)
            for q in range(n[2]):
                g.evaluate("document.querySelectorAll('details.xl[data-xk=%s] [data-nv]')[%d].click()"%(k,q)); nv+=1
                if not g.evaluate("(()=>{const d=document.querySelector('details.xl[data-xk=%s]');return d&&d.open&&!!d.querySelector('.xlb svg')})()"%k): print('KO variante',k,q)
            g.evaluate("document.querySelector('details.xl[data-xk=%s]>summary').click()"%k)
        g.evaluate("document.querySelectorAll('[data-xg]')[%d].click()"%i)
    print('exercices :',tot,'| variantes cliquées :',nv)
    g.click('[data-fo=genou]'); g.wait_for_timeout(100); print('filtre genou :',g.inner_text('.xcnt')); g.click('[data-fm=ela]'); print('+ élastique :',g.inner_text('.xcnt'))
    g.evaluate("document.querySelector('details.xl>summary').click()"); g.wait_for_timeout(80); g.click('details.xl[open] .xfv'); g.wait_for_timeout(100); print('cœur :',g.evaluate("document.querySelector('details.xl[open] .xfv').textContent"), g.locator('.xh').count())
    g.click('.xcnt [data-fo]'); g.click('[data-xm=seq]'); g.evaluate("document.querySelector('.sqc[data-pl=jamD]').click()"); g.wait_for_timeout(150); print('intro :',g.inner_text('#pl h2'),'| boutons :',g.inner_text('.pop').replace('\n',' / '))
    g.click('[data-pl=fiches]'); g.wait_for_timeout(150); print('fiches :',g.inner_text('.xcnt'),'|',g.evaluate("[].map.call(document.querySelectorAll('.xln b'),e=>e.textContent).join(', ')"))
    print(E)
