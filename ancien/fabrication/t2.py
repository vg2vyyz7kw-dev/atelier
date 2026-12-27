from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_context(viewport={'width':375,'height':1300},timezone_id='Europe/Paris').new_page()
    g.on('pageerror',lambda e:print('ERR',e)); g.clock.set_fixed_time('2026-12-22T11:40:00+01:00')
    g.route('**/fonts.g*',lambda r:r.abort()); g.goto('file:///home/claude/cap/index.html')
    for v in ['jour','sem','vol','mois','guide']:
        g.click(f'[data-v={v}]'); g.wait_for_timeout(100); g.screenshot(path=f'/tmp/{v}.png'); print(v,g.evaluate('document.documentElement.scrollWidth'))
    g.click('[data-v=vol]'); print(g.inner_text('.vol').replace('\n',' '))
    g.set_viewport_size({'width':1000,'height':900}); g.click('[data-v=exos]'); g.wait_for_timeout(300); g.screenshot(path='/tmp/exos.png',full_page=True)
