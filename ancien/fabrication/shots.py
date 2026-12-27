import sys,re
from playwright.sync_api import sync_playwright
from PIL import Image
FF=re.search(r'FF="(.*?)"\n',open('t9.py').read(),re.S).group(1)
MOCK=re.search(r'MOCK="""(.*?)"""',open('t13.py').read(),re.S).group(1)
T=sys.argv[2] if len(sys.argv)>2 else '2026-12-25T12:30:00+01:00'
steps=eval(sys.argv[3]) if len(sys.argv)>3 else [("jour",[]),("sem",["nav [data-v=sem]"]),("mois",[".sub [data-v=mois]"]),("vol",[".sub [data-v=vol]"]),("prog",[".sub [data-v=prog]"]),("guide",["nav [data-v=guide]"])]
H=int(sys.argv[4]) if len(sys.argv)>4 else 1500
DB=sys.argv[5] if len(sys.argv)>5 else '{}'
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':H},timezone_id='Europe/Paris',device_scale_factor=1); c.add_init_script("sessionStorage.setItem('__db',sessionStorage.getItem('__db')||%r);"%DB+MOCK)
    g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
    g.clock.set_fixed_time(T); g.goto('file:///home/claude/cap/index.html'); g.add_style_tag(content=FF); g.wait_for_timeout(500)
    ims=[]
    for name,cl in steps:
        for s in cl:
            if s.startswith('js:'): g.evaluate(s[3:])
            else: g.click(s)
            g.wait_for_timeout(150)
        g.wait_for_timeout(250); g.screenshot(path='/tmp/s_%s.png'%name); ims.append(Image.open('/tmp/s_%s.png'%name))
    W=sum(i.width for i in ims)+8*(len(ims)-1); out=Image.new('RGB',(W,H),'#888'); x=0
    for i in ims: out.paste(i,(x,0)); x+=i.width+8
    out.save(sys.argv[1]); print(E)
