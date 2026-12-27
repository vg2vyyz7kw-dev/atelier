from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_context(viewport={'width':390,'height':844},timezone_id='Europe/Paris',device_scale_factor=1).new_page(); E=[]
    g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
    g.clock.set_fixed_time('2026-12-25T12:00:00+01:00'); g.goto('file:///home/claude/cap/index.html'); g.wait_for_timeout(400)
    print(g.evaluate("()=>[...document.querySelectorAll('.sx summary, details.sx')].slice(0,6).map(x=>x.innerText.split('\\n')[0]).join(' | ')"))
    g.click('nav [data-v=exos]'); g.click('[data-fo=dos]'); g.wait_for_timeout(200)
    print(g.evaluate("()=>document.querySelector('#main').innerText.slice(0,400)"))
    g.screenshot(path='/tmp/f1.png',full_page=False)
    g.click('[data-fm=rou]'); g.wait_for_timeout(200)
    print(g.evaluate("()=>[...document.querySelectorAll('.xb h3')].map(x=>x.innerText)"))
    g.click('[data-fo=""][data-fm=""]'); g.click('[data-grp=etirO]'); g.wait_for_timeout(200)
    print(g.evaluate("()=>[...document.querySelectorAll('.xb h3')].map(x=>x.innerText)"))
    g.evaluate("()=>document.querySelector('.ax').scrollIntoView()"); g.screenshot(path='/tmp/f2.png')
    for fo in ['genou','course','dev','epau','gain','hanc','recu']:
        g.click('[data-fo=%s]'%fo); n=g.evaluate("()=>document.querySelectorAll('.xb').length"); bad=g.evaluate("()=>/undefined|NaN|\\[object/.test(document.querySelector('#main').innerHTML)"); print(fo,n,bad)
    print(E)
