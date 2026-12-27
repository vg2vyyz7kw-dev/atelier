from playwright.sync_api import sync_playwright
import datetime
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris').new_page()
    g.route('**/fonts.g*',lambda r:r.abort())
    g.on('pageerror',lambda e:print('ERR',e))
    g.clock.set_fixed_time('2026-12-22T16:15:00+01:00'); g.goto('file:///home/claude/cap/index.html')
    for v in ['jour','sem','vol','mois','exos','guide']:
        g.click(f'[data-v={v}]'); print(v,'écrans:',round(g.evaluate('document.documentElement.scrollHeight')/812,1))
    for w in (0,4,8,11,13):
        for d in range(7):
            dt=datetime.date(2026,12,21)+datetime.timedelta(days=w*7+d)
            g.clock.set_fixed_time(dt.isoformat()+'T09:00:00+01:00'); g.reload()
            h=g.inner_text('#main'); n=g.eval_on_selector_all('article','e=>e.length')
            tot=g.evaluate("(()=>{const m=document.querySelector('#main').innerText.match(/([\\dh min]+) au total[^\\n]*/);return m?m[0]:''})()")
            first=g.evaluate("(()=>{const e=document.querySelector('.blk h3');return Math.round(e.getBoundingClientRect().top+scrollY)})()")
            print('S%d'%(w+1),dt.strftime('%a'),'| écrans',round(g.evaluate('document.documentElement.scrollHeight')/812,1),'| exos',n,'| 1re séance à',first,'px |',tot[:150])
