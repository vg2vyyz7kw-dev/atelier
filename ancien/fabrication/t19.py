from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris'); g=c.new_page(); E=[]
    g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
    g.goto('http://localhost:8765/'); g.wait_for_timeout(900)
    print('pied :',g.inner_text('#syn2'),'|',g.inner_text('#ver'))
    print('pli veille :',g.evaluate("()=>document.querySelector('[data-dk^=V] summary').innerText.replace(/\\n/g,' ')"))
    g.click('nav [data-v=veille]'); print('veille :',g.inner_text('.go h2'),'|',g.inner_text('.go .m'))
    g.evaluate("()=>document.querySelector('.va1').click()"); g.wait_for_timeout(120); g.evaluate("()=>document.querySelector('[data-vnx]').click()"); g.click('nav [data-v=jour]')
    g.evaluate("()=>document.querySelector('[data-qd]')&&document.querySelector('[data-qd]').click()")
    g.reload(); g.wait_for_timeout(900); g.click('nav [data-v=veille]'); print('après rechargement :',g.inner_text('.go .m'))
    g.evaluate("()=>document.querySelector('#bil').click()"); g.wait_for_timeout(300); print('bilan :',g.inner_text('#bil'))
    print('texte bilan :',g.evaluate("()=>bilanTest()") if False else '')
    print(E)
