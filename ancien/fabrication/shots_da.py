from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
N={'a':'1 · Carnet d’altitude','b':'2 · Estampe','c':'3 · Topo','d':'4 · Marée'}
DS={'a':'crêtes en lavis superposés, encre fine, titres en italique ; transition : coup de pinceau','b':'aplats et dégradés d’estampe, soleil vermillon, cadres nets ; transition : dégradé qui descend','c':'blanc, courbes de niveau, une seule tache de couleur, gros chiffres ; transition : tache qui s’étale','d':'ciel, mer et sable à l’aquarelle, phare ; transition : la marée monte'}
F1=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',44);F2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',26)
with sync_playwright() as p:
    b=p.chromium.launch(); E=[]
    for k in 'abcd':
        c=b.new_context(viewport={'width':375,'height':812},device_scale_factor=2); g=c.new_page(); g.on('pageerror',lambda e:E.append(str(e)))
        g.goto('http://localhost:8766/da/?da='+k); g.wait_for_timeout(1900); fs=[]
        def shot(n): f='/tmp/st/da-%s-%s.png'%(k,n); g.screenshot(path=f); fs.append(f)
        shot('jour'); g.evaluate("scrollTo(0,330)"); g.wait_for_timeout(200); shot('jour2'); g.evaluate("scrollTo(0,0)")
        g.click('nav [data-go=play]'); g.wait_for_timeout(170); shot('tr'); g.wait_for_timeout(1600); shot('play')
        g.click('nav [data-go=cult]'); g.wait_for_timeout(1500); shot('cult')
        ims=[Image.open(f) for f in fs]; W=750;H=1624;pad=24;top=150
        sh=Image.new('RGB',(len(ims)*(W+pad)+pad,H+top+pad),'#e9e4d8'); d=ImageDraw.Draw(sh); d.text((pad,28),'Piste '+N[k],font=F1,fill='#1e2422'); d.text((pad,96),DS[k],font=F2,fill='#555a52')
        for i,im in enumerate(ims): sh.paste(im,(pad+i*(W+pad),top))
        sh=sh.resize((sh.width//2,sh.height//2),Image.LANCZOS); sh.save('/home/claude/w/DA-%s.png'%{'a':'1-Carnet-d-altitude','b':'2-Estampe','c':'3-Topo','d':'4-Maree'}[k])
    print(E)
