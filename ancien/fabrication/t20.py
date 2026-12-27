import re,json
from playwright.sync_api import sync_playwright
MOCK=re.search(r'MOCK="""(.*?)"""',open('t13.py').read(),re.S).group(1)
X='<img src=x onerror="window.__x=1">'
V=[{"type":"bar","title":X,"unit":X,"data":[[X,5],[X,"9"],[X,-1],[X,None],[X,3]]},{"type":"part","value":150,"total":100,"label":X},{"type":"part","value":34,"total":0,"label":X},{"type":"time","data":[[X,X],[X,X]]},{"type":"steps","data":[X,X,{"a":1},None]},{"type":"vs","a":{"t":X,"l":[X]},"b":{"t":X,"l":[X,5]}},{"type":"zzz"},"texte",{"type":"bar","data":"non"}]
DB=json.dumps({"veille/2026-12-25":{"date":"2026-12-25","items":[dict(c="actu",t="T%d"%i,x="x",r="r",m=X,v=v) for i,v in enumerate(V)]+[dict(c="offres",g=X,t="O "+X,n=X,x=X,u="javascript:1",s=X)]}})
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris'); c.add_init_script("sessionStorage.setItem('__db',%r);"%DB+MOCK)
    g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
    g.clock.set_fixed_time('2026-12-25T12:30:00+01:00'); g.goto('file:///home/claude/cap/index.html#sport'); g.wait_for_timeout(400)
    g.click('#minis [data-v=veille]'); g.wait_for_timeout(200)
    print(g.evaluate("()=>({img:document.querySelectorAll('#main img').length,x:window.__x||0,fig:[...document.querySelectorAll('.vz')].map(f=>f.firstElementChild.nextElementSibling?f.lastElementChild.className:f.firstElementChild.className),liens:document.querySelectorAll('#main a').length,large:document.documentElement.scrollWidth,nan:/NaN|undefined|Infinity/.test(document.querySelector('#main').innerText)})"))
    for s in ['kp','arch','quiz','ed']:
        g.click('[data-vs=%s]'%s); g.wait_for_timeout(80)
    print(E)
