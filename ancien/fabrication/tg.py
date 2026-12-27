from playwright.sync_api import sync_playwright
import re
FF=re.search(r'FF="(.*?)"\n',open('t9.py').read(),re.S).group(1)
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris',device_scale_factor=1)
    g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e))); g.on('console',lambda m:E.append(m.text) if m.type=='error' else None); g.route('**/fonts.g*',lambda r:r.abort())
    g.clock.install(time='2026-12-22T22:40:00+01:00'); g.goto('file:///home/claude/cap/index.html'); g.add_style_tag(content=FF); g.clock.run_for(500)
    g.click('nav [data-v=guide]'); g.clock.run_for(300)
    print('sections',g.evaluate("[].map.call(document.querySelectorAll('section.sec'),s=>s.id+':'+s.offsetHeight).join(' ')"))
    print('jump',g.evaluate("[].map.call(document.querySelectorAll('.jump button'),b=>b.dataset.j+'='+b.textContent).join(' ')"))
    print('débordements',g.evaluate("[].filter.call(document.querySelectorAll('main *'),e=>{const r=e.getBoundingClientRect();return r.width>0&&(r.right>376||r.left<-1)}).slice(0,8).map(e=>e.tagName+'.'+e.className+':'+Math.round(e.getBoundingClientRect().left)+'-'+Math.round(e.getBoundingClientRect().right)).join(' | ')"))
    for k in ['gap','eat','zzz']:
        g.evaluate(f"document.querySelector('[data-j={k}]').click()"); g.clock.run_for(200); print(k,'scrollY',g.evaluate('scrollY'))
    g.evaluate("document.querySelector('#s-eat details.rc summary').click()"); g.clock.run_for(200)
    e=g.locator('#s-eat'); e.screenshot(path='/tmp/g_eat.png'); g.locator('#s-gap').screenshot(path='/tmp/g_gap.png'); g.locator('#s-zzz').screenshot(path='/tmp/g_zzz.png')
    g.evaluate("scrollTo(0,0)"); g.screenshot(path='/tmp/g_top.png')
    print(E)
