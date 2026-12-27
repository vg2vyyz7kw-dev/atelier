from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812}); g=c.new_page(); g.route('**/fonts.g*',lambda r:r.abort())
    g.goto('http://localhost:8767/'); g.wait_for_timeout(700); g.click('nav [data-v=exos]'); g.click('[data-xm=ex]'); g.evaluate("document.querySelectorAll('[data-xg]')[3].click()"); g.wait_for_timeout(100)
    g.evaluate("document.querySelector('details.xl[data-xk=pomp]>summary').click()"); g.wait_for_timeout(200)
    s=g.evaluate("document.querySelector('details.xl[data-xk=pomp] .bg svg').outerHTML"); open('/tmp/fig_pomp.svg','w').write(s); print(len(s))
