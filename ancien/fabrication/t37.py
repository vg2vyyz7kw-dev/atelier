# le site entier (appli d'origine à la racine + pages Dessin) : une seule coque, liens croisés
import subprocess,time,io
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
def faux(w,h,c1,c2):
    im=Image.new('RGB',(w,h),c1);d=ImageDraw.Draw(im)
    for y in range(h): d.line([(0,y),(w,y)],fill=tuple(int(c1[i]+(c2[i]-c1[i])*y/h) for i in range(3)))
    d.ellipse([w*.55,h*.12,w*.8,h*.12+w*.25],fill=(250,240,215)); b=io.BytesIO(); im.save(b,'JPEG',quality=80); return b.getvalue()
FX=[faux(800,1000,(150,190,205),(225,200,150)),faux(800,560,(120,160,120),(50,80,60)),faux(800,800,(235,200,170),(150,100,110)),faux(800,640,(190,205,215),(110,130,150))]
srv=subprocess.Popen(['python3','-m','http.server','8773'],cwd='/tmp/s5',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
R=[];ok=lambda n,c,x='':R.append((n,bool(c),x))
try:
    with sync_playwright() as p:
        b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812},device_scale_factor=2); g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e)))
        n=[0]
        def img(route):
            n[0]+=1; route.fulfill(status=200,content_type='image/jpeg',body=FX[hash(route.request.url)%4])
        c.route('**/commons.wikimedia.org/**',img)
        U='http://localhost:8773/atelier/'
        wide=lambda:g.evaluate("document.documentElement.scrollWidth>innerWidth+1")
        bar=lambda:g.evaluate("[].map.call(document.querySelectorAll('nav.onglets a, #nav button'),b=>b.querySelector('span').textContent+(b.hasAttribute('aria-current')?'*':''))")
        mini=lambda:g.evaluate("(document.querySelector('#minis [aria-current]')||{textContent:''}).textContent.trim()")
        g.goto(U); g.wait_for_timeout(1800); ok('accueil : carte dessin avec photo',g.locator('main .fil .ph img').count()==1,g.locator('main .fil').nth(2).inner_text().replace('\n',' | ')); g.screenshot(path='/tmp/d-fil.png',full_page=True)
        g.click('#minis [data-mi=dessin]'); g.wait_for_load_state(); g.wait_for_timeout(900)
        ok('pastille dessin → défis',g.url==U+'dessin/' and mini()=='Dessin' and bar()==['Accueil','Défis*','Galerie','Réserve'],(g.url,mini(),bar())); ok('défis : cartes de la semaine',g.locator('.sem:not([hidden]) .dc').count()>=2,g.locator('.sem:not([hidden]) .dc').count()); ok('défis sans débordement',not wide()); g.screenshot(path='/tmp/d-mur.png')
        g.click('nav.onglets a:nth-child(3)'); g.wait_for_load_state(); g.wait_for_timeout(700); ok('galerie',g.url==U+'dessin/galerie/' and bar()[2]=='Galerie*',(g.url,bar())); ok('galerie sans débordement',not wide()); g.screenshot(path='/tmp/d-parcours.png')
        g.click('nav.onglets a:nth-child(4)'); g.wait_for_load_state(); g.wait_for_timeout(700); ok('réserve',g.url==U+'dessin/reserve/' and bar()[3]=='Réserve*',(g.url,bar())); ok('réserve : six thèmes',g.locator('.rs').count()==6,g.locator('.rs').count()); g.screenshot(path='/tmp/d-series.png')
        g.goto(U+'dessin/'); g.wait_for_timeout(700); g.click('.sem:not([hidden]) .dc-tete >> nth=0'); g.wait_for_timeout(400); ok('un défi s’ouvre',g.locator('.dc-corps').count()==1 and bar()[1]=='Défis*'); ok('défi ouvert sans débordement',not wide()); g.screenshot(path='/tmp/d-defi.png')
        i=g.evaluate("fetch('/atelier/dessin/fil.json').then(r=>r.json()).then(d=>d.defis[0].id)"); g.goto(U+'dessin/defi/'+i+'/'); g.wait_for_timeout(900); ok('lien court vers un défi',g.url.endswith('dessin/#d-'+i) and g.locator('.dc-corps').count()==1,g.url)
        g.click('nav.onglets .maison'); g.wait_for_load_state(); g.wait_for_timeout(600); ok('accueil depuis dessin',g.url==U and g.evaluate("document.documentElement.getAttribute('data-app')")=='fil',g.url)
        g.goto(U+'dessin/'); g.click('#minis .mi-sport'); g.wait_for_load_state(); g.wait_for_timeout(600); ok('sport depuis dessin',g.evaluate("document.documentElement.getAttribute('data-app')")=='sport' and mini()=='Sport',g.url)
        g.goto(U+'dessin/'); g.click('#minis .mi-offres'); g.wait_for_load_state(); g.wait_for_timeout(600); ok('offres depuis dessin',g.evaluate("document.documentElement.getAttribute('data-app')")=='offres',g.url)
        g.goto(U+'dessin/'); g.click('#minis .mi-veille'); g.wait_for_load_state(); g.wait_for_timeout(600); ok('veille depuis dessin',g.evaluate("document.documentElement.getAttribute('data-app')")=='veille',g.url)
        # mêmes mesures de coque des deux côtés
        m=lambda:g.evaluate("(()=>{const r=e=>{const b=document.querySelector(e).getBoundingClientRect();return[Math.round(b.top+scrollY),Math.round(b.height)]};return{titre:r('.top h1'),minis:r('#minis'),pastille:r('#minis .mp'),nav:Math.round(document.querySelector('nav').getBoundingClientRect().height)}})()")
        g.goto(U+'#sport'); g.wait_for_timeout(500); a=m(); g.goto(U+'dessin/'); g.wait_for_timeout(500); d=m(); ok('coque identique',a==d,(a,d))
        g.goto(U); g.wait_for_timeout(1500); g.click('#thb'); g.wait_for_timeout(300); g.screenshot(path='/tmp/d-fil-sombre.png'); g.goto(U+'dessin/'); g.wait_for_timeout(900); g.screenshot(path='/tmp/d-mur-sombre.png'); g.click('#thb')
        ok('aucune erreur de script',not E,E[:3]); print('images servies :',n[0])
finally:
    srv.terminate()
for r in R: print(('ok  ' if r[1] else 'RATÉ'),r[0],r[2] if not r[1] or r[0] in('accueil : carte dessin avec photo','coque identique') else '')
def planche(noms,out,h=1624):
    ims=[Image.open('/tmp/d-%s.png'%n).crop((0,0,750,h)) for n in noms]
    W=sum(i.width for i in ims)+20*(len(ims)-1); s=Image.new('RGB',(W,h),'#888'); x=0
    for i in ims: s.paste(i,(x,0)); x+=i.width+20
    s.resize((W//2,h//2),Image.LANCZOS).save(out)
planche(['mur','parcours','series','defi'],'/tmp/d-all.png'); planche(['fil','fil-sombre','mur-sombre'],'/tmp/d-all2.png',2000)
print('RATÉS:',len([r for r in R if not r[1]]))
