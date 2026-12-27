from playwright.sync_api import sync_playwright
import re
MOCK=re.search(r'c\.add_init_script\("""(.*?)"""\)',open('t5.py').read(),re.S).group(1)
FF="@font-face{font-family:'EB Garamond';font-weight:400;src:url(file:///home/claude/w/node_modules/@fontsource/eb-garamond/files/eb-garamond-latin-400-normal.woff2)}@font-face{font-family:'EB Garamond';font-weight:400;font-style:italic;src:url(file:///home/claude/w/node_modules/@fontsource/eb-garamond/files/eb-garamond-latin-400-italic.woff2)}@font-face{font-family:'EB Garamond';font-weight:700;src:url(file:///home/claude/w/node_modules/@fontsource/eb-garamond/files/eb-garamond-latin-700-normal.woff2)}"
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris',device_scale_factor=2); c.add_init_script(MOCK)
    g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e))
    g.clock.install(time='2027-01-18T09:00:00+01:00'); g.route('**/fonts.g*',lambda r:r.abort()); g.goto('file:///home/claude/cap/index.html'); g.add_style_tag(content=FF); g.clock.run_for(600)
    print(g.evaluate('[document.documentElement.scrollWidth,Math.round(document.documentElement.scrollHeight/812)]'))
    g.screenshot(path='/tmp/n1.png',full_page=True)
    r=g.evaluate("""()=>{const o=[];document.querySelectorAll('.bg svg').forEach(s=>{const b=s.getBBox?s.getBBox():0;o.push(s.getAttribute('viewBox'))});return o}""");print(r)
    g.click('[data-tick="0"]'); g.clock.run_for(3000); print('minuteur',g.inner_text('.tm').replace('\n',' '))
    g.click('nav [data-v=exos]'); g.clock.run_for(200)
    for grp in ['jamB','tirA','tirB','abA','abB','etirR','etirB','etirS']:
        g.click(f'[data-grp={grp}]'); g.clock.run_for(300); g.screenshot(path=f'/tmp/x_{grp}.png',full_page=True)
