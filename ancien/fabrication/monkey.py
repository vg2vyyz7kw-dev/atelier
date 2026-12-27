import sys,random,re
from playwright.sync_api import sync_playwright
MOCK=re.search(r'MOCK="""(.*?)"""',open('t13.py').read(),re.S).group(1)
seed=int(sys.argv[1]) if len(sys.argv)>1 else 1; N=int(sys.argv[2]) if len(sys.argv)>2 else 400
T=sys.argv[3] if len(sys.argv)>3 else '2026-12-25T12:30:00+01:00'
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris'); c.add_init_script("sessionStorage.setItem('__db',sessionStorage.getItem('__db')||%r);"%open('/tmp/db.json').read()+MOCK)
    g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
    g.on('console',lambda m:E.append('console: '+m.text) if m.type=='error' and 'fonts' not in m.text and 'ERR_FAILED' not in m.text else None)
    g.clock.set_fixed_time(T); g.goto('file:///home/claude/cap/index.html#sport'); g.wait_for_timeout(300)
    r=g.evaluate("""async([seed,N])=>{let s=seed;const rnd=()=>(s=(s*1103515245+12345)&0x7fffffff)/0x7fffffff;const log=[],bad=[];window.addEventListener('error',e=>bad.push([log.slice(-4).join(' > '),e.message]));
      for(let i=0;i<N;i++){const B=[...document.querySelectorAll('button,summary,a[data-v]')].filter(x=>!x.closest('a[href]')&&x.offsetParent!==null);if(!B.length){bad.push(['no buttons',log.slice(-3).join(' > ')]);break}
        const b=B[Math.floor(rnd()*B.length)],d=Object.assign({},b.dataset),lab=(b.tagName[0]+JSON.stringify(d)+(b.innerText||'').slice(0,18)).replace(/\\n/g,' ');log.push(lab);
        try{b.click()}catch(e){bad.push([lab,String(e)])}
        await new Promise(r=>setTimeout(r,rnd()<.1?60:0));
        const H=document.querySelector('#main').innerHTML;if(/undefined|NaN|\\[object/.test(H)){const m=/.{60}(undefined|NaN|\\[object).{40}/.exec(H);bad.push(['TXT '+log.slice(-3).join(' > '),m&&m[0]]);}
        if(document.documentElement.scrollWidth>376)bad.push(['LARGE '+document.documentElement.scrollWidth,log.slice(-2).join(' > ')]);
        if(bad.length>6)break}
      return{bad,n:log.length,last:log.slice(-3)}}""",[seed,N])
    print(seed,r['n'],r['bad'][:6]); print([e[:200] for e in E[:5]])
