from playwright.sync_api import sync_playwright
import re,json
FF=re.search(r'FF="(.*?)"\n',open('t9.py').read(),re.S).group(1)
VE={"veille/2026-12-22":{"date":"2026-12-22","items":[{"c":"energie","t":"Titre énergie <b>test</b>","x":"Résumé en deux phrases. Avec un chiffre daté.","u":"https://example.org/a","s":"Source A"},{"c":"actu","t":"Titre actu","x":"Texte.","u":"javascript:alert(1)","s":"Source B"},{"c":"culture","t":"Le fetch","x":"Distance sur laquelle le vent souffle."},{"c":"travail","t":"3 offres retenues","x":"Détail."}]}}
MOCK="window.__db="+json.dumps(VE)+""";window.claude={use:async n=>{if(n!=='db')return null;const snap=p=>({metadata:{fromCache:false},docs:Object.keys(__db).filter(k=>k.startsWith(p+'/')).map(k=>({id:k.slice(p.length+1),exists:true,data:()=>__db[k]}))});return{doc:k=>({set:async v=>{__db[k]=JSON.parse(JSON.stringify(v))},onSnapshot:f=>setTimeout(()=>f({exists:k in __db,data:()=>__db[k],metadata:{fromCache:false}}),20)}),collection:p=>({onSnapshot:f=>setTimeout(()=>f(snap(p)),20)})}}}"""
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris',device_scale_factor=2,accept_downloads=True); c.add_init_script(MOCK)
    E=[]
    def NP(date):
        g=c.new_page(); g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort()); g.clock.install(time=date); g.goto('file:///home/claude/cap/index.html'); g.add_style_tag(content=FF); g.clock.run_for(600); g.click('#anim'); g.clock.run_for(200); return g
    g=NP('2026-12-22T22:30:00+01:00')
    print('titre',g.inner_text('.go h2'),'|',g.inner_text('.go .m'),'| lignes:',g.locator('details.sx').count(),'ouvertes:',g.locator('details.sx[open]').count(),'| lancer:',g.locator('.cta[data-pl]').count())
    g.screenshot(path='/tmp/j1.png',full_page=True)
    # lecteur sur demain (pas aujourd'hui)
    sk=g.evaluate("[].map.call(document.querySelectorAll('.cta[data-pl]'),b=>b.dataset.pl).join()"); print('séances lançables demain:',sk)
    last=sk.split(',')[-1]; g.evaluate(f"document.querySelector('.cta[data-pl=\"{last}\"]').click()"); g.clock.run_for(7000)
    print('lecteur:',g.inner_text('#pl .ypt').replace('\n',' | '),'| ouvert:',g.evaluate(f"document.getElementById('s-b-{last}').open"),'| now:',g.locator('.xb.now h3').inner_text())
    g.screenshot(path='/tmp/j2.png'); g.click('[data-pl=x]')
    # export Garmin
    # veille, repas
    g.evaluate("document.querySelector('details[data-dk^=V] summary').click()"); g.clock.run_for(200)
    print('veille:',g.evaluate("document.querySelector('details[data-dk^=V] .sxb').innerText").replace('\n',' / ')[:260]); print('liens:',g.evaluate("[].map.call(document.querySelectorAll('details[data-dk^=V] a'),a=>a.getAttribute('href')).join()"),'| balise injectée:',g.locator('details[data-dk^=V] .vi b b').count())
    g.evaluate("document.querySelector('[data-vl]').click()"); g.clock.run_for(600); print('lue:',g.evaluate("document.querySelector('details[data-dk^=V] .zst').className"), g.evaluate("JSON.stringify(Object.keys(__db))"), 'reste ouvert:',g.evaluate("document.querySelector('details[data-dk^=V]').open"))
    g.evaluate("document.querySelector('details[data-dk^=E] summary').click();document.querySelector('details[data-dk^=T] summary').click()"); g.clock.run_for(200); g.evaluate("document.querySelector('details.rc summary').click()"); g.clock.run_for(200)
    g.screenshot(path='/tmp/j3.png',full_page=True)
    g.click('nav [data-v=veille]'); g.clock.run_for(200); g.screenshot(path='/tmp/j4.png')
    g.click('nav [data-v=exos]'); g.clock.run_for(100); g.click('[data-grp=etirG]'); g.clock.run_for(200); g.screenshot(path='/tmp/j5.png',full_page=True)
    g.click('nav [data-v=exos]'); g.click('[data-grp=tirA]'); g.clock.run_for(200); g.screenshot(path='/tmp/j6.png',full_page=True)
    g2=NP('2027-01-19T10:00:00+01:00'); g2.screenshot(path='/tmp/j7.png',full_page=True); print('mardi 19 janv:',g2.evaluate("[].map.call(document.querySelectorAll('details.sx>summary b, .gap'),e=>e.textContent).join(' || ')"))
    g2.click('nav [data-v=sem]'); g2.clock.run_for(200); print('semaine:',g2.inner_text('.tot')[:200].replace('\n',' '))
    print('erreurs',E)
