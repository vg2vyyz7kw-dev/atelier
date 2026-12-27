from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris').new_page(); E=[]
    g.on('pageerror',lambda e:E.append(str(e))); g.on('console',lambda m:m.type=='error' and 'fonts' not in m.text and 'ERR_' not in m.text and E.append('C '+m.text))
    g.route('**/fonts.g*',lambda r:r.abort()); g.goto('file:///home/claude/'+sys.argv[1]); g.wait_for_timeout(700)
    for i in range(9):
        g.evaluate('scrollTo(0,%d)'%(i*700)); g.wait_for_timeout(250)
    for d in range(6):
        g.evaluate('scrollTo(0,0)'); g.click('[data-s="1"]'); 
        for i in range(8): g.evaluate('scrollTo(0,%d)'%(i*800)); g.wait_for_timeout(200)
    g.evaluate('scrollTo(0,0)'); g.click('nav [data-v=exos]')
    for grp in ['jambes','jamB','tirA','tirB','abA','abB','etirR','etirB','etirS']:
        g.evaluate('scrollTo(0,0)'); g.click(f'[data-grp={grp}]')
        for i in range(7): g.evaluate('scrollTo(0,%d)'%(i*800)); g.wait_for_timeout(200)
    g.evaluate('scrollTo(0,0)'); g.click('nav [data-v=guide]'); g.wait_for_timeout(300)
    print(sys.argv[1],'erreurs:',len(E),set(E))
