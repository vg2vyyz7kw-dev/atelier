from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_context(viewport={'width':375,'height':1500},timezone_id='Europe/Paris',color_scheme='dark').new_page()
    g.on('pageerror',lambda e:print('ERR',e)); g.clock.set_fixed_time('2026-12-22T11:40:00+01:00')
    g.route('**/fonts.g*',lambda r:r.abort()); g.goto('file:///home/claude/cap/index.html')
    g.screenshot(path='/tmp/a.png'); g.emulate_media(color_scheme='light')
    g.click('[data-v=vol]'); g.evaluate('scrollTo(0,9e9)'); g.wait_for_timeout(200); g.screenshot(path='/tmp/b.png')
    g.click('.vol button:nth-child(5)'); g.click('.wk button:nth-child(4)'); g.wait_for_timeout(200); g.screenshot(path='/tmp/c.png')
    g.evaluate('scrollTo(0,9e9)'); g.wait_for_timeout(200); g.screenshot(path='/tmp/d.png')
