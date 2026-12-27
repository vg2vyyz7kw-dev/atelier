from playwright.sync_api import sync_playwright
import re
MOCK=re.search(r'c\.add_init_script\("""(.*?)"""\)',open('t5.py').read(),re.S).group(1)
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris'); c.add_init_script(MOCK)
    g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.on('console',lambda m:m.type=='error' and 'fonts' not in m.text and 'Failed to load' not in m.text and print('C',m.text))
    g.clock.install(time='2027-01-18T09:00:00+01:00'); g.route('**/fonts.g*',lambda r:r.abort()); g.goto('file:///home/claude/cap/index.html'); g.clock.run_for(500)
    n=[0]
    def shot(full=False): n[0]+=1; g.screenshot(path=f'/tmp/s{n[0]:02d}.png',full_page=full); print(n[0],g.evaluate('[document.documentElement.scrollWidth,Math.round(document.documentElement.scrollHeight/81.2)/10]'))
    shot(True)
    g.click('[data-open=run]'); g.clock.run_for(100); shot(); g.click('[data-ses=fin]'); g.click('[data-fd="5"]'); g.click('[data-fe="4"]'); shot(); g.click('[data-ses=save]'); g.clock.run_for(100)
    g.click('.day .cta'); g.clock.run_for(100); shot(True); g.click('[data-ses=go]'); g.clock.run_for(1500); g.click('[data-tick="0"]'); g.clock.run_for(20000); shot(True)
    g.click('[data-nv][data-l=d]'); g.clock.run_for(1800); shot(); 
    for _ in range(4): g.click('.bt .cta')
    g.click('[data-fe="9"]'); g.click('[data-fp=genou]'); g.click('[data-ses=save]'); g.clock.run_for(100); shot()
    print(g.evaluate('JSON.stringify(__db)'))
    g.click('nav [data-v=sem]'); shot(True); g.click('.sub [data-v=prog]'); g.click('[data-te=susp][data-dl="5"]'); g.click('[data-te=susp][data-dl="5"]'); shot(True)
    g.click('[data-v=exos]'); shot(True); g.click('[data-grp=abA]'); g.click('[data-exo=plan]'); g.clock.run_for(200); shot(True); g.click('[data-ses=quit]')
    g.click('[data-v=guide]'); shot(True)
    # chronomètre d'une planche latérale mercredi
    g.click('[data-v=jour]'); g.click('[data-s="1"]'); g.click('[data-s="1"]'); g.click('[data-open=abA]'); g.click('[data-ses=go]'); g.click('.bt .cta'); g.click('[data-hold]'); g.clock.run_for(5000); print('chrono',g.inner_text('#tm').replace('\n',' ')); g.clock.run_for(36000); print(g.inner_text('#tm').replace('\n',' ')); g.clock.run_for(40000); print('séries',g.eval_on_selector_all('.sets [aria-pressed=true]','e=>e.length'),g.inner_text('#tm').replace('\n',' '))
    g.clock.set_system_time('2027-01-19T09:00:00+01:00'); g.reload(); g.clock.run_for(500); print('lendemain:',g.inner_text('.pil.hot') if g.query_selector('.pil.hot') else 'RIEN'); shot(True)
    g.clock.set_system_time('2027-01-23T09:00:00+01:00'); g.reload(); g.clock.run_for(300); g.click('[data-open=run]'); g.clock.run_for(100); shot(True)
    g.clock.set_system_time('2026-12-29T09:00:00+01:00'); g.reload(); g.clock.run_for(300); g.click('[data-open=bloc]'); g.clock.run_for(100); shot(True); g.click('[data-ses=quit]'); g.click('[data-open=tests]'); g.clock.run_for(100); shot(True)
