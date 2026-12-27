import sys
from playwright.sync_api import sync_playwright
from PIL import Image
INIT="""window.__snd=[];window.__vox=[];try{const s=OscillatorNode.prototype.start;OscillatorNode.prototype.start=function(t){__snd.push(Math.round(this.frequency.value));return s.apply(this,arguments)}}catch(e){}
try{const k=window.speechSynthesis;k.speak=u=>{__vox.push(u.text)};k.cancel=()=>{}}catch(e){}try{localStorage.setItem('cap-oleron-seed1','1')}catch(e){}"""
shots=[]
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris',device_scale_factor=2); c.add_init_script(INIT)
    g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
    g.clock.install(time='2026-12-27T10:00:00+01:00'); g.goto('http://localhost:8767/#sport'); g.clock.run_for(900)
    def shot(n,full=False):
        f='/tmp/s23-%s.png'%n; g.screenshot(path=f,full_page=False); shots.append(f)
    shot('jour'); g.evaluate("scrollTo(0,520)"); g.clock.run_for(100); shot('jour2')
    g.click('nav [data-v=exos]'); g.clock.run_for(200); g.evaluate("scrollTo(0,330)"); g.clock.run_for(100); shot('exos')
    print('cartes :',g.evaluate("[].map.call(document.querySelectorAll('.sqc b'),e=>e.textContent).join(' | ')"))
    print('durées :',g.evaluate("[].map.call(document.querySelectorAll('.sqc>span:not(.sqe)'),e=>e.textContent).join(' | ')"))
    g.evaluate("document.querySelector('.sqc[data-pl=abC]').click()"); g.clock.run_for(200); shot('intro')
    g.click('[data-pl=n1]'); g.clock.run_for(100); print('intro :',g.inner_text('.pm'))
    g.click('[data-pl=go]'); g.clock.run_for(1500); shot('pre'); print('pre :',g.inner_text('.pph'),'|',g.inner_text('#pl h2'),'|',g.inner_text('#pln'))
    seen=[]
    for q in range(400):
        st=g.evaluate("document.querySelector('#pl').className")
        if st.startswith('p-fin'): break
        key=st.split(' ')[0][2:]
        if key not in seen:
            seen.append(key); g.clock.run_for(1200); shot(key)
            w=g.evaluate("(()=>{const e=document.querySelector('#pl .pw');return [document.querySelector('#pl').scrollHeight,innerHeight,e.scrollWidth]})()"); print(key,'hauteur',w)
        if q%25==0: print(q,st,g.evaluate("(document.querySelector('#pl h2')||{}).textContent+' / '+(document.querySelector('#pln')||{}).textContent"))
        if g.locator('[data-pl=ok]').count(): g.click('[data-pl=ok]'); g.clock.run_for(300)
        else: g.clock.run_for(2000)
    shot('fin'); print('fin :',g.inner_text('.pfc').replace('\n',' | '))
    print('sons :',g.evaluate("__snd.join(' ')")[:400]); print('voix :',g.evaluate("__vox.join(' / ')")[:700])
    g.click('[data-pl=log]'); g.clock.run_for(400); print('journée :',g.evaluate("[].map.call(document.querySelectorAll('details.sx[id^=s-b-]>summary'),e=>e.innerText.replace(/\\n/g,' ')).join(' || ')"))
    # séance du jour : lancement, pause, fermeture, reprise
    g.evaluate("(()=>{const d=document.querySelector('#s-b-abB');d.open=true;d.querySelector('[data-pl=abB]').click()})()"); g.clock.run_for(200); print('intro jour :',g.inner_text('.ptb span'),'|',g.inner_text('#pl h2'),'|',g.inner_text('.pgo'))
    g.click('[data-pl=go]'); g.clock.run_for(2500); g.click('[data-pl=ok]') if g.locator('[data-pl=ok]').count() else None; g.clock.run_for(8000)
    g.click('[data-pl=x]'); g.clock.run_for(300); print('séries cochées jour :',g.evaluate("[].map.call(document.querySelectorAll('#s-b-abB .sets button[aria-pressed=true]'),e=>e.dataset.x).join(',')"))
    g.evaluate("(()=>{const d=document.querySelector('#s-b-abB');d.open=true;d.querySelector('[data-pl=abB]').click()})()"); g.clock.run_for(200); print('reprise :',g.inner_text('.pgo')); g.click('[data-pl=x]'); g.clock.run_for(200)
    g.click('nav [data-v=exos]'); g.clock.run_for(200); g.evaluate("document.querySelector('.sqc[data-pl=abA]').click()"); g.clock.run_for(200); g.click('[data-pl=go]'); g.clock.run_for(12000)
    g.click('[data-pl=pz]'); g.clock.run_for(5000); a=g.inner_text('#pln'); g.clock.run_for(3000); print('pause stable :',a==g.inner_text('#pln'),g.inner_text('.pph')); shot('pause')
    g.click('[data-pl=pz]'); g.clock.run_for(30000); g.click('[data-pl=next]'); g.clock.run_for(500); g.click('[data-pl=prev]'); g.clock.run_for(300); g.click('[data-pl=tb]'); g.clock.run_for(200); g.click('[data-pl=x]'); g.clock.run_for(300)
    print('fermé :',g.evaluate("getComputedStyle(document.querySelector('#pl')).display"), g.evaluate("document.documentElement.className"))
    print(E)
W=375*2+12; ims=[Image.open(f) for f in shots]; cols=7; rows=(len(ims)+cols-1)//cols
sh=Image.new('RGB',(cols*W,rows*(812*2+12)),'#888')
for i,im in enumerate(ims): sh.paste(im,((i%cols)*W,(i//cols)*(812*2+12)))
sh=sh.resize((sh.width*2//5,sh.height*2//5)); sh.save('/tmp/sheet23.png'); print(len(ims),sh.size,[f.split('-')[1] for f in shots])
