import sys,json
from playwright.sync_api import sync_playwright
from PIL import Image
out=sys.argv[1]; steps=eval(sys.argv[2]); date=sys.argv[3] if len(sys.argv)>3 else '2026-12-27T10:00:00+01:00'
shots=[]
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris',device_scale_factor=2); c.add_init_script("try{localStorage.setItem('cap-oleron-seed1','1');localStorage.setItem('cap-oleron-theme',(location.search.indexOf('sombre')>0?'dark':'light'))}catch(e){}")
    g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
    g.clock.install(time=date); g.goto('http://localhost:8767/'); g.clock.run_for(1200)
    for n,acts in steps:
        for a in acts:
            if a.startswith('js:'): g.evaluate(a[3:])
            elif a.startswith('run:'): g.clock.run_for(int(a[4:]))
            else: g.click(a)
            g.clock.run_for(250)
        f='/tmp/s5-%s.png'%n; g.screenshot(path=f); shots.append(f)
    print(E)
W=762; ims=[Image.open(f) for f in shots]; cols=min(7,len(ims)); rows=(len(ims)+cols-1)//cols
sh=Image.new('RGB',(cols*W,rows*1636),'#888')
for i,im in enumerate(ims): sh.paste(im,((i%cols)*W,(i//cols)*1636))
sh=sh.resize((sh.width*2//5,sh.height*2//5)); sh.save(out)
