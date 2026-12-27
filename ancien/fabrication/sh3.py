from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_context(viewport={'width':375,'height':700},device_scale_factor=3).new_page();g.on('pageerror',lambda e:print('ERR',e))
    g.goto('file:///home/claude/w/mock3.html');g.wait_for_timeout(800);g.screenshot(path='Piste-A3-aquarelle-anatomie.png',full_page=True);g.locator('svg').nth(1).screenshot(path='/tmp/f3.png')
