from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_context(viewport={'width':390,'height':1400},timezone_id='Europe/Paris').new_page(); E=[]
    g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
    g.clock.set_fixed_time('2026-12-25T12:00:00+01:00'); g.goto('file:///home/claude/cap/index.html'); g.wait_for_timeout(400)
    g.click('nav [data-v=exos]'); g.click('[data-grp=jambes]'); g.wait_for_timeout(200)
    g.evaluate("()=>document.querySelectorAll('.xb')[1].scrollIntoView()"); g.screenshot(path='/tmp/f3.png'); print(E)
