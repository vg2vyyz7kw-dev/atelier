from playwright.sync_api import sync_playwright
import re,sys
FF=re.search(r'FF="(.*?)"\n',open('t9.py').read(),re.S).group(1)
AU="""window.__b=[];const F=function(){this.state='running';this.currentTime=0;this.destination={}};F.prototype.resume=function(){};F.prototype.createOscillator=function(){const o={frequency:{value:0},connect(){},start(){window.__b.push(o.frequency.value)},stop(){}};return o};F.prototype.createGain=function(){return{gain:{value:0},connect(){}}};window.AudioContext=F;window.webkitAudioContext=F;"""
def NP(c,date):
    g=c.new_page(); g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort()); g.clock.install(time=date); return g
E=[]
def run(g,date,sk,maxs,taps=True):
    g.goto('file:///home/claude/cap/index.html'); g.add_style_tag(content=FF); g.clock.run_for(400); g.click('#anim'); g.clock.run_for(200)
    g.evaluate(f"document.getElementById('s-b-{sk}').open=true"); g.click(f'.cta[data-pl="{sk}"]'); log=[]; last=None; t=0; nr=0
    while t<maxs:
        st=g.evaluate("(()=>{const e=document.getElementById('pl');if(e.style.display==='none')return null;const s=e.querySelector('strong'),p=e.querySelectorAll('.ypt span');return [e.className,s?s.textContent:'',p[0]?p[0].textContent:'',p[1]?p[1].textContent:'',Math.round(scrollY),(document.querySelector('.xb.now h3')||{}).textContent||'',(document.getElementById('plt')||{}).textContent||'']})()")
        if st is None: log.append((t,'fermé')); break
        key=tuple(st[:4])
        if key!=last: log.append((t,st,g.evaluate('window.__b.splice(0).join(",")'))); last=key
        if st[0]=='fin': break
        if st[0]=='rest' and nr>0: g.click('[data-pl=next]'); g.clock.run_for(300); continue
        if st[0]=='rest': nr+=1
        if taps and st[0]=='reps': g.clock.run_for(2000); t+=2; g.click('[data-pl=ok]'); continue
        n=g.evaluate("(()=>{const x=(document.getElementById('pln')||{}).textContent||'';const m=x.split(':');return m.length>1?+m[0]*60+ +m[1]:+x||0})()"); d=n-3 if n>6 else 1
        g.clock.run_for(d*1000); t+=d
    return log
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris',device_scale_factor=2); c.add_init_script(AU)
    g=NP(c,'2027-01-21T09:00:00+01:00'); g.goto('file:///home/claude/cap/index.html'); SK=g.evaluate("[].map.call(document.querySelectorAll('.cta[data-pl]'),b=>b.dataset.pl).join()"); print('jeudi:',SK); SK=SK.split(',')[0]
    for date,sk,mx in [('2027-01-18T09:00:00+01:00','jambes',60)]:
        g=NP(c,date); L=run(g,date,sk,mx); print(date,sk,len(L),'étapes')
        g.screenshot(path='/tmp/p_reps.png'); g.set_viewport_size({'width':375,'height':600}); g.click('[data-pl=next]'); g.clock.run_for(400); g.screenshot(path='/tmp/p_rest.png'); g.set_viewport_size({'width':375,'height':812})
        print('  bips fin:',g.evaluate('window.__b.join(",")'),'| DN:',g.evaluate("localStorage.getItem('cap-oleron-seance')"), '| vis:',g.evaluate("(()=>{const e=document.querySelector('.xb.now .bg');if(!e)return 'aucun';const r=e.getBoundingClientRect(),p=document.getElementById('pl').getBoundingClientRect();return [Math.round(r.top),Math.round(r.bottom),Math.round(p.top)]})()"))
    # pause / précédent / passer / fermer, sur un jour de gainage
    g=NP(c,'2026-12-22T18:00:00+01:00'); g.goto('file:///home/claude/cap/index.html'); g.add_style_tag(content=FF); g.clock.run_for(400); g.click('#anim'); g.clock.run_for(200)
    g.evaluate("document.getElementById('s-b-etirR').open=true"); g.click('.cta[data-pl="etirR"]'); g.clock.run_for(9000); g.screenshot(path='/tmp/p_hold.png')
    T=lambda:g.evaluate("[document.getElementById('pln').textContent,document.querySelector('#pl strong').textContent,document.querySelector('#pl .ypt span').textContent,document.getElementById('plt').textContent]")
    print('t+9',T()); g.click('[data-pl=pz]'); g.clock.run_for(20000); print('pause 20 s',T()); g.click('[data-pl=pz]'); g.clock.run_for(2000); print('repris +2',T())
    g.click('[data-pl=next]'); g.click('[data-pl=next]'); g.clock.run_for(1000); print('2× passer',T()); g.screenshot(path='/tmp/p_pre.png')
    g.click('[data-pl=prev]'); g.clock.run_for(500); print('préc.',T()); g.click('[data-pl=prev]'); g.clock.run_for(500); print('préc.',T())
    g.click('nav [data-v=exos]'); g.clock.run_for(3000); print('sur Exos',T(), g.evaluate("getComputedStyle(document.querySelector('footer')).paddingBottom"))
    g.click('nav [data-v=jour]'); g.clock.run_for(500); print('bouton:',g.inner_text('.cta[data-pl=etirR]'),'| now:',g.locator('.xb.now').count())
    g.click('[data-pl=next]');g.click('[data-pl=next]'); g.clock.run_for(500); g.screenshot(path='/tmp/p_now.png'); g.click('[data-pl=x]'); g.clock.run_for(500); print('fermé:',g.evaluate("[document.getElementById('pl').style.display,document.documentElement.className]"),g.inner_text('.cta[data-pl=etirR]'))
    print('erreurs',E)
