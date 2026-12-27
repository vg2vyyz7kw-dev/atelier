from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for rm in ['no-preference','reduce']:
        g=b.new_context(viewport={'width':375,'height':900},timezone_id='Europe/Paris',reduced_motion=rm).new_page()
        g.on('pageerror',lambda e:print('ERR',e)); g.route('**/fonts.g*',lambda r:r.abort()); g.goto('file:///home/claude/cap/index.html')
        g.click('[data-v=exos]'); q="document.querySelector('g[data-k]').innerHTML"
        def moves():
            g.evaluate("document.querySelector('g[data-k]').scrollIntoView()"); S=set()
            for _ in range(6): S.add(g.evaluate(q)); g.wait_for_timeout(350)
            return len(S)>1
        print(rm,'bouge',moves())
        if rm=='reduce': g.click('#anim2'); print('après bouton',moves())
        g.click('[data-v=jour]'); g.click('[data-goto]'); g.wait_for_timeout(100); print('sommeil visible', g.evaluate("(()=>{const r=document.getElementById('s-zzz').getBoundingClientRect();return r.top>=0&&r.top<300})()"), g.evaluate('document.documentElement.scrollWidth'))
        g.screenshot(path=f'/tmp/z_{rm}.png'); g.click('[data-v=jour]'); g.evaluate('scrollTo(0,9e9)'); g.wait_for_timeout(100); g.screenshot(path=f'/tmp/y_{rm}.png')
