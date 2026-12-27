from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for cs in ['dark','light']:
        c=b.new_context(viewport={'width':375,'height':812},color_scheme=cs); g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
        g.goto('http://localhost:8767/#sport'); g.wait_for_timeout(700); a=g.evaluate("[document.documentElement.dataset.th,document.documentElement.dataset.thp,getComputedStyle(document.body).backgroundColor]")
        g.click('#thb'); g.wait_for_timeout(100); b1=g.evaluate("[document.documentElement.dataset.th,document.documentElement.dataset.thp,localStorage.getItem('cap-oleron-theme')]")
        g.reload(); g.wait_for_timeout(700); b2=g.evaluate("[document.documentElement.dataset.th,[].map.call(document.querySelectorAll('.ths [aria-pressed=true]'),x=>x.textContent).join()]")
        g.evaluate("document.querySelector('.ths [data-th=auto]').click()"); g.wait_for_timeout(100); b3=g.evaluate("[document.documentElement.dataset.th,document.documentElement.dataset.thp]")
        g.emulate_media(color_scheme='light' if cs=='dark' else 'dark'); g.wait_for_timeout(200); b4=g.evaluate("document.documentElement.dataset.th")
        print('téléphone',cs,'| départ',a,'| bouton',b1,'| rechargé',b2,'| auto',b3,'| téléphone change →',b4,E)
