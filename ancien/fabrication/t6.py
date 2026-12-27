from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_context(viewport={'width':375,'height':1100},timezone_id='Europe/Paris').new_page()
    g.on('pageerror',lambda e:print('ERR',e)); g.clock.set_fixed_time('2027-02-08T10:00:00+01:00'); g.route('**/fonts.g*',lambda r:r.abort())
    g.add_init_script("localStorage.setItem('cap-oleron-1',JSON.stringify({j:{26:{k:'n'},33:{k:'n'},40:{k:'n'},47:{k:'n'}},lv:{}}))")
    g.goto('file:///home/claude/cap/index.html'); g.click('[data-v=vol]')
    print([x[:40] for x in g.inner_text('.vol').split('\n') if 'longue' in x])
