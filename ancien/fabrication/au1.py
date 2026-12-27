import sys
from playwright.sync_api import sync_playwright
src=open('/home/claude/cap/index.html').read()
a="  link().catch(() => {"
assert a in src
src=src.replace(a,"window.__T={get P(){return P},SETS,plSteps,X,VA,dose,setsOf,rest,GR,DO};"+a,1)
open('/tmp/au.html','w').write(src)
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris').new_page(); E=[]
    g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
    g.clock.set_fixed_time(sys.argv[1] if len(sys.argv)>1 else '2026-12-25T12:30:00+01:00'); g.goto('file:///tmp/au.html'); g.wait_for_timeout(300)
    r=g.evaluate("""()=>{const T=__T,o={},P=T.P;for(let i=0;i<P.length;i++)for(const s of P[i].s){if(!T.SETS[s.k]||!s.m)continue;const st=T.plSteps(s.k,i);let t=0;st.forEach(a=>{t+=a.c==='reps'?40:a.d});t+=T.SETS[s.k].length*15;const e=Math.round(t/60),key=s.k+' n'+T.setsOf(s)+' m'+s.m;(o[key]=o[key]||{est:[],w:[]});o[key].est.push(e);o[key].w.push(P[i].w)}
      return Object.keys(o).sort().map(k=>k+' | est '+Math.min(...o[k].est)+'-'+Math.max(...o[k].est)+' min | S'+[...new Set(o[k].w)].join(','))}""")
    print('\n'.join(r)); print(E)
