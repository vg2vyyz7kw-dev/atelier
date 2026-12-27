from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':375,'height':1500},timezone_id='Europe/Paris') if 0 else b.new_context(viewport={'width':375,'height':1500},timezone_id='Europe/Paris').new_page()
    g.on('pageerror',lambda e:print('ERR',e)); g.clock.set_fixed_time('2026-12-22T11:15:00+01:00')
    g.route('**/fonts.g*',lambda r:r.abort()); g.goto('file:///home/claude/cap/index.html')
    for v in ['jour','sem','vol','mois']:
        g.click(f'[data-v={v}]'); g.screenshot(path=f'/tmp/{v}.png'); print(v,g.evaluate('document.documentElement.scrollWidth'))
    print(g.inner_text('#main')[:0]); g.click('[data-v=vol]'); print(g.inner_text('.vol'))
    g.set_viewport_size({'width':1000,'height':900}); g.click('[data-v=exos]'); g.screenshot(path='/tmp/exos.png',full_page=True)
    q=b.new_page(); q.on('pageerror',lambda e:print('ERR',e)); q.route('**/fonts.g*',lambda r:r.abort()); q.goto('file:///home/claude/w/pdf.html'); q.pdf(path='Cap-sur-Oleron.pdf',prefer_css_page_size=True,print_background=True)
