from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_context(viewport={'width':360,'height':900},timezone_id='Europe/Paris').new_page()
    g.route('**/fonts.g*',lambda r:r.abort())
    g.clock.set_fixed_time('2026-12-24T12:50:00+01:00'); g.goto('file:///home/claude/cap/index.html')
    g.wait_for_timeout(500)
    print(g.evaluate("()=>document.querySelector('#main').innerText.slice(0,2500)"))
