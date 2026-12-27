from playwright.sync_api import sync_playwright
import re
MOCK=re.search(r'c\.add_init_script\("""(.*?)"""\)',open('t5.py').read(),re.S).group(1)
FF=re.search(r'FF="(.*?)"\n',open('t9.py').read(),re.S).group(1)
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris',device_scale_factor=2); c.add_init_script(MOCK)
    g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e)))
    g.route('**/fonts.g*',lambda r:r.abort())
    def go(d):
        g.clock.set_fixed_time(d); g.goto('file:///home/claude/cap/index.html'); g.add_style_tag(content=FF); g.wait_for_timeout(500)
        return g.evaluate('Math.round(document.documentElement.scrollHeight/81.2)/10')
    print('mardi 22 déc', go('2026-12-22T18:00:00+01:00')); g.screenshot(path='/tmp/a1.png',full_page=True)
    print('lundi 18 janv', go('2027-01-18T09:00:00+01:00')); g.screenshot(path='/tmp/a2.png',full_page=True)
    g.click('details >> nth=0 >> summary'); g.wait_for_timeout(200); g.click('[data-nv=bulg][data-l=d]'); g.wait_for_timeout(300); print('ouvert après variante', g.evaluate("document.querySelector('details').open"))
    g.click('[data-tick="0"]'); g.wait_for_timeout(300); print('minuteur', g.inner_text('.tm').replace('\n',' '))
    g.locator('article.xb').first.screenshot(path='/tmp/a3.png')
    print('jeudi 21 janv', go('2027-01-21T09:00:00+01:00')); g.screenshot(path='/tmp/a4.png',full_page=True)
    g.click('.ft2 [data-v=sem]'); g.wait_for_timeout(200); g.screenshot(path='/tmp/a5.png')
    g.click('nav [data-v=guide]'); g.click('[data-j=eat]'); g.wait_for_timeout(200); g.screenshot(path='/tmp/a6.png')
    g.click('nav [data-v=exos]'); g.click('[data-grp=tirB]'); g.wait_for_timeout(300); g.screenshot(path='/tmp/a7.png',full_page=True)
    print(E)
