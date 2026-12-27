import re,json
from playwright.sync_api import sync_playwright
MOCK=re.search(r'MOCK="""(.*?)"""',open('t13.py').read(),re.S).group(1)
X='<img src=x onerror="window.__x=1"><b>gras</b>"\'&'
it=lambda u:dict(c="actu",g=X,t="T "+X+u[:6],n=X,x=X+"\n"+X,r=X,p=X,q=X,a=X,u=u,s=X)
DB=json.dumps({"veille/2026-12-25":{"date":"2026-12-25","items":[it("javascript:alert(1)"),it("http://exemple.org"),it("https://exemple.org/ok"),it('https://a.b/"onmouseover="x'),{"c":"zzz","t":"sans rien"},{"t":5},None]}})
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris'); c.add_init_script("sessionStorage.setItem('__db',%r);"%DB+MOCK)
    g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
    g.clock.set_fixed_time('2026-12-25T12:30:00+01:00'); g.goto('file:///home/claude/cap/index.html#sport'); g.wait_for_timeout(400)
    for m in ['jour','lecture','express','quiz']:
        if m=='jour': g.evaluate("()=>{document.querySelector('[data-dk^=V]').open=true}")
        else:
            g.click('#minis [data-v=veille]'); g.click('[data-vs=quiz]') if m=='quiz' else (g.click('[data-vs=ed]'),g.evaluate("document.querySelector('.va1').click()"))
            g.evaluate("()=>document.querySelectorAll('#main details').forEach(d=>d.open=true)")
        g.wait_for_timeout(150)
        print(m,g.evaluate("()=>({img:document.querySelectorAll('#main img').length,b:document.querySelectorAll('#main .vit b,#main .vb b').length,x:window.__x||0,liens:[...document.querySelectorAll('#main a')].map(a=>a.getAttribute('href')),n:document.querySelectorAll('.vit,.vb li,.vq2').length,large:document.documentElement.scrollWidth})"))
    print(E)
