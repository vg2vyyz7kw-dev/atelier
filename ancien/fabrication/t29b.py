from playwright.sync_api import sync_playwright
INIT="""try{Object.defineProperty(Navigator.prototype,'wakeLock',{get:()=>undefined})}catch(e){};window.__snd=[];try{const s=OscillatorNode.prototype.start;OscillatorNode.prototype.start=function(t){__snd.push(Math.round(this.frequency.value)+'@'+(this.context.state));return s.apply(this,arguments)}}catch(e){}"""
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':375,'height':812}); c.add_init_script(INIT); g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
    g.clock.install(time='2026-12-27T10:00:00+01:00'); g.goto('http://localhost:8767/'); g.clock.run_for(900)
    g.click('nav [data-v=exos]'); g.evaluate("document.querySelector('.sqc[data-pl=abA]').click()"); g.clock.run_for(200)
    g.click('[data-pl=tb]'); print('bips coupés :',g.evaluate("document.querySelector('[data-pl=tb]').getAttribute('aria-pressed')"))
    g.click('[data-pl=ts]'); g.clock.run_for(200); print('test son :',g.evaluate("__snd.join(' ')"),'| bips :',g.evaluate("document.querySelector('[data-pl=tb]').getAttribute('aria-pressed')"))
    g.evaluate("__snd.length=0"); g.click('[data-pl=go]'); g.clock.run_for(9000); print('départ :',g.evaluate("__snd.join(' ')"))
    print('vidéo :',g.evaluate("(()=>{const v=document.querySelector('video');return v?[v.muted,v.loop,v.paused]:'aucune (wakeLock)'})()"))
    g.evaluate("__snd.length=0"); g.clock.run_for(31000); print('30 s plus tard :',g.evaluate("__snd.join(' ')")); print(E)
