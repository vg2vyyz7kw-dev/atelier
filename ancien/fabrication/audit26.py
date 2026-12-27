import sys,json
from playwright.sync_api import sync_playwright
JS=r"""()=>{const P=s=>{const m=/rgba?\(([^)]+)\)/.exec(s);if(!m)return null;const a=m[1].split(',').map(parseFloat);return[a[0],a[1],a[2],a.length>3?a[3]:1]};
const L=c=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])};
const bgOf=e=>{let c=null,own='';for(let n=e;n&&n.nodeType===1;n=n.parentNode){if(n instanceof SVGElement&&n.tagName!=='svg')continue;const b=P(getComputedStyle(n).backgroundColor);if(b&&b[3]>.5){c=b;own=n.tagName+'.'+(n.className&&n.className.baseVal!==undefined?n.className.baseVal:n.className);break}}return[c||P(getComputedStyle(document.body).backgroundColor),own||'body']};
const out={};const W=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=W.nextNode()){const t=n.textContent.trim();if(!t)continue;const e=n.parentNode;if(!e||e.closest('script,style'))continue;const r=e.getBoundingClientRect();if(!r.width||!r.height)continue;const cs=getComputedStyle(e);if(cs.visibility==='hidden'||+cs.opacity===0)continue;
 const svg=e instanceof SVGElement;let col=P(svg?cs.fill:cs.color);if(!col||col[3]<.3)continue;const B=bgOf(e),a=L(col),b=L(B[0]),k=(Math.max(a,b)+.05)/(Math.min(a,b)+.05);if(k<3){const key=(svg?'SVG ':'')+e.tagName+'.'+(e.className&&e.className.baseVal!==undefined?e.className.baseVal:e.className)+' sur '+B[1].slice(0,40);if(!out[key])out[key]=[k.toFixed(1),t.slice(0,30),0];out[key][2]++}}return out}"""
steps=[('jour',[]),('jour ouvert',["js:[].forEach.call(document.querySelectorAll('details'),d=>d.open=true)"]),('sem',['nav [data-v=sem]']),('mois',['[data-v=mois]']),('vol',['[data-v=vol]']),('prog',['[data-v=prog]']),
 ('exos seq',['nav [data-v=exos]']),('exos ex',['[data-xm=ex]',"js:document.querySelectorAll('[data-xg]')[0].click()","js:document.querySelector('details.xl>summary').click()","js:[].forEach.call(document.querySelectorAll('details.xl[open] details'),d=>d.open=true)"]),
 ('veille',['nav [data-v=veille]',"js:[].forEach.call(document.querySelectorAll('details'),d=>d.open=true)"]),('offres',['nav [data-v=job]',"js:[].forEach.call(document.querySelectorAll('details'),d=>d.open=true)"]),('quiz',['nav [data-v=veille]','[data-vs=quiz]']),('guide',['nav [data-v=guide]',"js:[].forEach.call(document.querySelectorAll('details'),d=>d.open=true)"]),
 ('séance',['nav [data-v=jour]',"js:document.querySelector('[data-open]').click()"]),('intro',["js:document.querySelector('[data-ses=quit]').click()",'nav [data-v=exos]','[data-xm=seq]',"js:document.querySelector('.sqc[data-pl=abA]').click()"]),('pre',['[data-pl=go]','run:2000']),('hold',['run:7500']),('pause',['[data-pl=pz]']),('rest',['[data-pl=pz]','[data-pl=next]','run:1200']),('fin',["js:for(let i=0;i<40;i++){const b=document.querySelector('[data-pl=next]');if(b)b.click()}",'run:500'])]
th=sys.argv[1] if len(sys.argv)>1 else 'dark'
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris'); c.add_init_script("try{localStorage.setItem('cap-oleron-seed1','1');localStorage.setItem('cap-oleron-theme','%s')}catch(e){}"%th)
    g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
    g.clock.install(time='2026-12-27T10:00:00+01:00'); g.goto('http://localhost:8767/'); g.clock.run_for(1200)
    for n,acts in steps:
        for a in acts:
            if a.startswith('js:'): g.evaluate(a[3:])
            elif a.startswith('run:'): g.clock.run_for(int(a[4:]))
            else: g.click(a)
            g.clock.run_for(200)
        r=g.evaluate(JS)
        if r: print('##',n); [print('  ',k[:95],v) for k,v in sorted(r.items(),key=lambda x:x[1][0])[:14]]
    print('erreurs',E)
