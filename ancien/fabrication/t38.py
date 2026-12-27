# références, listes, notes, parcours
import subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
srv=subprocess.Popen(['python3','-m','http.server','8773'],cwd='/tmp/s5',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
R=[];ok=lambda n,c,x='':R.append((n,bool(c),x))
try:
    with sync_playwright() as p:
        b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812},device_scale_factor=2); g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e)))
        U='http://localhost:8773/atelier/'
        def ouvre():
            g.goto('about:blank'); g.goto(U); g.clock.run_for(1800); g.wait_for_timeout(500)
        def article():
            g.click('main .fil[data-fgo]'); g.clock.run_for(200); g.locator('[data-va]',has_text='Comment un arbre').first.click(); g.clock.run_for(300)
        wide=lambda:g.evaluate("document.documentElement.scrollWidth>innerWidth+1")
        g.clock.install(time='2026-12-30T08:00:00+01:00'); ouvre()
        t=g.locator('main .fil').first.inner_text(); ok('accueil annonce la leçon','Leçon · Arbres et forêts · 1/5' in t,t.replace('\n',' | '))
        article(); ok('étiquette de leçon',g.locator('.vart .vak').inner_text().replace('\n',' '),g.locator('.vart .vak').inner_text().replace('\n',' '))
        ok('deux références gardées, la troisième refusée',g.locator('.vrfi').count()==2,g.locator('.vrfi').count()); ok('pas de balise injectée',g.locator('.vrfi b b').count()==0 and 'gras' in g.locator('.vrfi').first.inner_text())
        g.locator('[data-lad]').first.click(); g.clock.run_for(200); ok('ajout aux listes',g.locator('[data-lad]').first.is_disabled() and 'Dans tes listes' in g.locator('[data-lad]').first.inner_text())
        g.fill('#vno','La sève monte parce que les feuilles tirent.\nDeuxième ligne <i>'); g.clock.run_for(1000)
        g.locator('.vnob').scroll_into_view_if_needed(); g.evaluate("scrollBy(0,-260)"); ok('article sans débordement',not wide()); g.screenshot(path='/tmp/e-article.png')
        ouvre(); article(); ok('note gardée après rechargement',g.input_value('#vno').startswith('La sève monte'),g.input_value('#vno')[:40])
        g.click('#nav [data-vs=kp]'); g.clock.run_for(200); ok('barre : Listes',g.locator('#nav [aria-current]').inner_text()=='Listes'); ok('une carte dans les listes',g.locator('.lic').count()==1,g.locator('.lic').first.inner_text().replace('\n',' | ')[:120])
        ok('compteurs',g.locator('.xsc').inner_text().replace('\n',' '),g.locator('.xsc').inner_text().replace('\n',' '))
        g.click('.lic [data-ls=c]'); g.clock.run_for(200); ok('état en cours',g.locator('.lic [data-ls=c]').get_attribute('aria-pressed')=='true')
        g.fill('.lno','Très clair sur la sève'); g.locator('.lno').dispatch_event('change'); g.clock.run_for(200)
        g.click('.lnw summary'); g.select_option('#ln-k','film'); g.fill('#ln-t','Mon film à voir'); g.fill('#ln-a','Quelqu’un'); g.click('[data-lnew]'); g.clock.run_for(200); ok('ajout à la main',g.locator('.lic').count()==2,g.locator('.lic').count())
        ok('note listée',g.locator('.noc').count()==1 and '<i>' in g.locator('.noc p').inner_text(),g.locator('.noc').count()); ok('listes sans débordement',not wide()); g.screenshot(path='/tmp/e-listes.png')
        ouvre(); g.click('#minis [data-mi=veille]'); g.click('#nav [data-vs=kp]'); g.clock.run_for(200); ok('tout est gardé après rechargement',g.locator('.lic').count()==2 and g.input_value('.lic.ls-c .lno')=='Très clair sur la sève' and g.locator('.noc').count()==1,(g.locator('.lic').count(),g.locator('.noc').count()))
        g.click('[data-lkf=film]'); g.clock.run_for(150); ok('filtre films',g.locator('.lic').count()==1 and g.locator('.noc').count()==0); g.click('.lic [data-ldel]'); g.clock.run_for(150); ok('retirer',g.locator('.lic').count()==0); g.click('[data-lkf=\"\"]'); g.clock.run_for(150)
        g.click('.noc [data-lop]'); g.clock.run_for(200); ok('note → article',g.locator('.vart h2').inner_text().startswith('Comment un arbre'))
        g.click('#nav [data-vs=arch]'); g.clock.run_for(900); g.wait_for_timeout(500); ok('parcours en tête de Biblio',g.locator('.prc details.prf').count()==3,g.locator('.prc').inner_text().replace('\n',' | ')[:260] if g.locator('.prc').count() else 'absent')
        ok('leçon parue cliquable, suivantes en attente',g.locator('.prc .prl[data-lop]').count()==1 and g.locator('.prc .prl.at').count()>=10,(g.locator('.prc .prl[data-lop]').count(),g.locator('.prc .prl.at').count())); ok('biblio sans débordement',not wide()); g.screenshot(path='/tmp/e-parcours.png')
        g.click('#thb'); g.wait_for_timeout(200); g.screenshot(path='/tmp/e-parcours-sombre.png'); g.click('#nav [data-vs=kp]'); g.clock.run_for(150); g.screenshot(path='/tmp/e-listes-sombre.png'); g.click('#thb')
        ok('aucune erreur de script',not E,E[:3])
finally:
    srv.terminate()
for r in R: print(('ok  ' if r[1] else 'RATÉ'),r[0],r[2] if (not r[1] or r[0] in('accueil annonce la leçon','étiquette de leçon','compteurs','parcours en tête de Biblio','une carte dans les listes')) else '')
ims=[Image.open('/tmp/e-%s.png'%n) for n in ('article','listes','parcours','listes-sombre')]
W=sum(i.width for i in ims)+60; s=Image.new('RGB',(W,ims[0].height),'#888'); x=0
for i in ims: s.paste(i,(x,0)); x+=i.width+20
s.resize((W//2,ims[0].height//2),Image.LANCZOS).save('/tmp/e-all.png')
print('RATÉS:',len([r for r in R if not r[1]]))
