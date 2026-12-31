# coque « fil du jour » : accueil, mini-applis, barres du bas, retour, adresse
import subprocess,time,sys
from playwright.sync_api import sync_playwright
from PIL import Image
srv=subprocess.Popen(['python3','-m','http.server','8773'],cwd='/tmp/s5',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
R=[];ok=lambda n,c,x='':R.append((n,bool(c),x))
try:
    with sync_playwright() as p:
        b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812},device_scale_factor=2); g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e)))
        g.clock.install(time='2026-12-27T17:45:00+01:00'); g.goto('http://localhost:8773/atelier/'); g.clock.run_for(1500); g.wait_for_timeout(600)
        A=lambda:g.evaluate("document.documentElement.getAttribute('data-app')")
        bar=lambda:g.evaluate("[].map.call(document.querySelectorAll('#nav button, #nav a'),b=>b.querySelector('span').textContent+(b.hasAttribute('aria-current')?'*':''))")
        wide=lambda:g.evaluate("document.documentElement.scrollWidth>innerWidth+1")
        ok('accueil au départ',A()=='fil',A()); ok('quatre pastilles',g.locator('#minis>*').count()==4)
        ok('barre du bas masquée à l’accueil',not g.locator('nav').is_visible())
        ok('cartes du fil',g.locator('main .fil').count()>=5,g.locator('main .fil').count()); ok('titres',g.locator('.titre-m').all_text_contents())
        ok('pas de débordement accueil',not wide()); g.screenshot(path='/tmp/c-fil.png')
        g.click('#minis [data-mi=sport]'); ok('sport',A()=='sport' and bar()==['Accueil','Séance*','Plan','Exos','Cuisine'],bar()); ok('adresse #sport',g.url.endswith('#sport'),g.url); g.screenshot(path='/tmp/c-sport.png')
        g.click('#nav [data-v=sem]'); ok('plan',bar()[2]=='Plan*',bar()); ok('pas de débordement plan',not wide())
        g.click('#nav [data-v=exos]'); ok('exos',bar()[3]=='Exos*'); g.click('#nav [data-v=cuisine]'); ok('cuisine',bar()[4]=='Cuisine*')
        U0=g.url; g.click('#minis [data-mi=veille]'); g.wait_for_load_state(); g.wait_for_timeout(600); nb=g.eval_on_selector_all('nav.onglets a','e=>e.map(x=>x.innerText.trim()+(x.getAttribute("aria-current")?"*":""))')
        ok('apprendre (pages Astro)',g.url.endswith('/atelier/apprendre/') and nb==['Accueil','Ce matin*','À lire','Biblio','Listes'],(g.url,nb)); g.screenshot(path='/tmp/c-veille.png')
        g.click('nav.onglets a:has-text("Listes")'); g.wait_for_load_state(); g.clock.run_for(800); g.wait_for_timeout(300); ok('listes dans l’ancienne appli',A()=='veille' and bar()[-1]=='Listes*' and bar()[1:4]==['Ce matin','À lire','Biblio'],bar())
        g.goto('http://localhost:8773/atelier/#sport'); g.clock.run_for(800)
        g.click('#minis [data-mi=offres]'); ok('offres',A()=='offres' and [x.rstrip('*') for x in bar()]==['Accueil','À voir','Retenues','Postulé','Entretien'],bar()); g.screenshot(path='/tmp/c-offres.png')
        n0=g.locator('main .vjc').inner_text(); g.click('#nav button:nth-child(2)'); ok('filtre à voir',bar()[1]=='À voir*',g.locator('main .vjc').inner_text()); g.click('#nav button:nth-child(2)'); ok('filtre relâché',bar()[1]=='À voir')
        g.evaluate("scrollTo(0,600)"); g.click('#nav .maison'); ok('retour accueil',A()=='fil' and g.evaluate('scrollY')==0); ok('adresse nue',g.url.endswith('/atelier/'),g.url)
        g.click('main .fil[data-fgo]'); g.wait_for_load_state(); g.wait_for_timeout(500); ok('carte veille ouvre Ce matin',g.url.endswith('/atelier/apprendre/'),g.url)
        g.goto('http://localhost:8773/atelier/'); g.clock.run_for(800); g.click('#minis [data-mi=sport]'); g.click('.top h1 button'); ok('titre ramène à l’accueil',A()=='fil')
        g.click('main .fil[data-v=job]'); ok('carte offres',A()=='offres'); g.click('#nav .maison')
        t=g.locator('main .fil .cta').first.inner_text(); g.click('main .fil .cta'); g.wait_for_timeout(300); ok('bouton sport : '+t,True,g.evaluate("document.body.className+' / '+document.documentElement.getAttribute('data-v')")); g.screenshot(path='/tmp/c-lance.png')
        for h_,a_ in (('sport','sport'),('offres','offres'),('listes','veille')):
            g.goto('about:blank'); g.goto('http://localhost:8773/atelier/#'+h_); g.clock.run_for(300); ok('arrivée directe #'+h_,A()==a_,A())
        g.goto('about:blank'); g.goto('http://localhost:8773/atelier/'); g.clock.run_for(1500); g.click('#thb'); g.wait_for_timeout(200); g.screenshot(path='/tmp/c-fil-sombre.png'); g.click('#minis [data-mi=veille]'); g.wait_for_load_state(); g.wait_for_timeout(600); g.screenshot(path='/tmp/c-veille-sombre.png'); g.click('#thb')
        ok('aucune erreur de script',not E,E[:3])
finally:
    srv.terminate()
bad=[r for r in R if not r[1]]
for r in R: print(('ok  ' if r[1] else 'RATÉ'),r[0],r[2] if (not r[1] or isinstance(r[2],(list,str)) and r[2] and r[0] in('titres','biblio chargée','filtre à voir') or r[0].startswith('bouton')) else '')
ims=[Image.open('/tmp/c-%s.png'%n) for n in ('fil','sport','veille','offres')]
W=sum(i.width for i in ims)+60; s=Image.new('RGB',(W,ims[0].height),'#888'); x=0
for i in ims: s.paste(i,(x,0)); x+=i.width+20
s.resize((W//2,ims[0].height//2),Image.LANCZOS).save('/tmp/c-all.png')
print('RATÉS:',len(bad))
