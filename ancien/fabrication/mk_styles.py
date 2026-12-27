import sys,urllib.parse
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
def svg(body,w=400,h=200,seed=3,scale=18,freq=.025,par='none'):
    s=f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' preserveAspectRatio='{par}'><filter id='w' x='-20%' y='-20%' width='140%' height='140%'><feTurbulence type='fractalNoise' baseFrequency='{freq}' numOctaves='4' seed='{seed}' result='n'/><feDisplacementMap in='SourceGraphic' in2='n' scale='{scale}' result='d'/><feGaussianBlur in='d' stdDeviation='.9' result='b'/><feColorMatrix in='n' type='matrix' values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1.6 .12' result='a'/><feComposite in='b' in2='a' operator='in'/></filter><g filter='url(#w)'>{body}</g></svg>"
    return 'url("data:image/svg+xml,'+urllib.parse.quote(s)+'")'
blob=lambda c,seed=3,o=.75:svg(f"<ellipse cx='50' cy='50' rx='34' ry='31' fill='{c}' opacity='{o}'/>",100,100,seed,14,.05,'xMidYMid meet')
stroke=lambda c,seed=5:svg(f"<rect x='8' y='6' width='184' height='8' rx='4' fill='{c}' opacity='.8'/>",200,20,seed,6,.06)
band=svg("<ellipse cx='200' cy='20' rx='230' ry='16' fill='#9fc6cc' opacity='.6'/><ellipse cx='250' cy='44' rx='210' ry='9' fill='#e2c489' opacity='.75'/><ellipse cx='120' cy='34' rx='150' ry='8' fill='#5f93a0' opacity='.45'/>",400,60,9,12,.03)
sky=svg("<rect x='-20' y='-20' width='440' height='190' fill='#a9cdd3' opacity='.55'/><ellipse cx='110' cy='60' rx='150' ry='60' fill='#cfe3e4' opacity='.6'/><ellipse cx='200' cy='205' rx='260' ry='42' fill='#5f93a0' opacity='.5'/><ellipse cx='220' cy='262' rx='250' ry='30' fill='#e2c489' opacity='.7'/>",400,320,11,26,.012)
bigw=lambda c1,c2,seed=4:svg(f"<ellipse cx='200' cy='120' rx='190' ry='110' fill='{c1}' opacity='.5'/><ellipse cx='210' cy='236' rx='170' ry='22' fill='{c2}' opacity='.7'/>",400,280,seed,24,.016)
deep=svg("<rect x='-20' y='-20' width='440' height='840' fill='#1d3f4a'/><ellipse cx='120' cy='180' rx='220' ry='150' fill='#2f6472' opacity='.7'/><ellipse cx='300' cy='560' rx='240' ry='200' fill='#163540' opacity='.8'/><ellipse cx='200' cy='760' rx='260' ry='60' fill='#3f7f8c' opacity='.45'/>",400,800,21,40,.008)
grain="url(\"data:image/svg+xml,"+urllib.parse.quote("<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='g'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' seed='2'/><feColorMatrix values='0 0 0 0 .35 0 0 0 0 .3 0 0 0 0 .2 0 0 0 .09 0'/></filter><rect width='160' height='160' filter='url(#g)'/></svg>")+"\")"
IC=f".ic{{background:none!important;color:#2b2a26!important;width:46px!important;height:46px!important;border-radius:0!important;background-size:118% 118%!important;background-position:center!important;background-repeat:no-repeat!important}}.ic.run{{background-image:{blob('#5f93a0',3)}!important}}.ic.bloc{{background-image:{blob('#c5553c',6)}!important}}.ic.renfo{{background-image:{blob('#e0b352',8)}!important}}.ic.calm,.ic.x,.ic.etir{{background-image:{blob('#a9c3a0',12)}!important}}"
A=f"""body{{background:#f6f0e0 {grain}}}
html:not([data-v=jour]) header{{background:{band} center bottom/100% 46px no-repeat;padding-bottom:22px}}html[data-v=jour] #ridge{{margin:-6px 0 -18px!important}}
.top h1{{font-style:italic}}.top p{{background:none!important;color:#2b2a26!important;border:1.4px solid #2b2a26;border-radius:14px 9px 13px 8px/9px 13px 8px 14px}}
h2,.go h2,#pl h2{{font-style:italic;font-weight:400!important}}
details.sx,.xgh,.sqc,.pil,.tot,.go>button{{background:rgba(255,252,243,.6)!important;box-shadow:none!important;border:1.3px solid #2b2a26!important;border-radius:20px 13px 18px 11px/12px 19px 11px 20px!important}}.go>button{{border-radius:50%!important}}
{IC}
.dh{{font:italic 400 21px/1.2 var(--ser)!important;text-transform:none!important;letter-spacing:0!important;color:#2b2a26!important;background:{stroke('#e0b352')} left bottom/88px 9px no-repeat;padding-bottom:9px!important}}.fam{{font:italic 400 19px/1.2 var(--ser)!important;text-transform:none!important;letter-spacing:0!important;color:#2b2a26!important}}
.cta,.pgo,.pcw{{background:#b9432a!important;color:#fff!important;border:1.3px solid #2b2a26!important;border-radius:18px 12px 17px 11px/12px 17px 11px 18px!important;box-shadow:3px 4px 0 rgba(43,42,38,.14)!important}}.cta.alt{{background:none!important;color:#2b2a26!important}}
.seg{{border:1.3px solid #2b2a26!important;background:none!important;border-radius:14px 10px 13px 9px/10px 13px 9px 14px!important}}.seg [aria-pressed=true]{{background:#2b2a26!important}}
.xsc button,.ch button,.jump button,.pob,.pmat span{{background:none!important;border:1.2px solid #2b2a26!important;border-radius:16px 10px 15px 9px/10px 15px 9px 16px!important}}.xsc [aria-pressed=true],.pob[aria-pressed=true]{{background:#e0b352!important;color:#231803!important}}
nav{{background:#f6f0e0!important;border-top:1.3px solid #2b2a26!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}}nav [aria-current]{{color:#2b2a26!important}}nav [aria-current] svg{{background:{blob('#e0b352',4,.9)} center/190% 190% no-repeat;overflow:visible}}
.sqi{{background:#f6f0e0 {bigw('#9fc6cc','#e2c489')} center/150% 150% no-repeat!important;border-bottom:1.3px solid #2b2a26}}.sqc.f1 .sqi,.sqc.f4 .sqi{{background-image:{bigw('#e9c27a','#d9a98a',8)}!important}}.sqp{{background:#b9432a!important;border:1.3px solid #2b2a26}}
.wkp .vbar,.vbar{{background:none!important;border-bottom:1.3px solid #2b2a26;height:9px!important;border-radius:0!important}}.vbar i{{filter:url(#wc)}}
#pl{{background:#f6f0e0 {grain}!important}}#pl.p-pre{{background:#f3e2b3 {grain}!important}}#pl.p-rest{{background:#1d3f4a {deep} center/cover no-repeat!important}}
.pfg{{background:none!important;box-shadow:none!important}}#pl.p-rest .pfg{{background:#f6f0e0!important;border:1.3px solid #10262d;border-radius:22px 14px 20px 12px/14px 20px 12px 22px}}
.prv,.prt{{filter:url(#wc)}}.prv{{stroke-width:9!important}}.pcm{{border-radius:44% 50% 46% 52%!important}}.ptb button,.pcb{{background:none!important;border:1.3px solid currentColor}}"""
B=f"""header{{background:{band} center 58%/100% 52px no-repeat}}html[data-v=jour] header{{background:none}}html[data-v=jour] #ridge{{margin:-6px 0 -18px!important}}html:not([data-v=jour]) .top{{padding-bottom:26px}}
{IC}
.dh{{background:{stroke('#9fc6cc',7)} left bottom/64px 8px no-repeat;padding-bottom:10px!important}}
.sqi{{background:#fbf8f1 {bigw('#9fc6cc','#e2c489')} center/140% 140% no-repeat!important}}.sqc.f1 .sqi{{background-image:{bigw('#edd08e','#e2c489',8)}!important}}.sqc.f2 .sqi{{background-image:{bigw('#d9b99a','#e2c489',5)}!important}}.sqc.f3 .sqi{{background-image:{bigw('#9fc6cc','#b7cfc0',13)}!important}}.sqc.f4 .sqi{{background-image:{bigw('#e3b3a2','#e2c489',15)}!important}}.sqc.f5 .sqi{{background-image:{bigw('#b7cfa9','#e2c489',17)}!important}}
.vbar i{{filter:url(#wc)}}.xgh{{background:#fffdf8 {blob('#9fc6cc',9,.5)} right -18px center/110px 110px no-repeat!important}}
#pl{{background:#fbf8f1 {bigw('#9fc6cc','#e2c489',6)} center 150px/135% 330px no-repeat!important}}#pl.p-pre{{background:#f6ecd0 {bigw('#edd08e','#e2c489',8)} center 150px/135% 330px no-repeat!important}}#pl.p-rest{{background:#1d3f4a {deep} center/cover no-repeat!important}}
.pfg{{background:none!important;box-shadow:none!important}}#pl.p-rest .pfg{{background:#fbf8f1!important}}.prv{{filter:url(#wc);stroke-width:8!important}}
.pgo,.cta{{background-image:{svg("<rect x='-20' y='-20' width='440' height='240' fill='#fff' opacity='.0'/><ellipse cx='120' cy='60' rx='160' ry='70' fill='#fff' opacity='.12'/>",400,200,31,30,.02)}!important;background-size:cover!important}}"""
C=f"""body{{background:#f4f1ea {sky} top center/100% 440px no-repeat}}header{{background:none}}html[data-v=jour] #ridge{{margin:-6px 0 -18px!important}}html:not([data-v=jour]) .top{{padding-bottom:34px}}
.top p{{background:rgba(30,36,34,.82)!important}}h2{{text-shadow:0 1px 0 rgba(255,255,255,.5)}}
details.sx,.xgh,.sqc,.pil,.tot,.go>button{{background:rgba(255,253,248,.8)!important;-webkit-backdrop-filter:blur(12px) saturate(140%);backdrop-filter:blur(12px) saturate(140%);box-shadow:0 1px 0 rgba(255,255,255,.7) inset,0 8px 24px rgba(30,60,70,.1)!important}}
{IC}
.seg{{background:rgba(255,253,248,.6)!important}}.xsc button{{background:rgba(255,253,248,.8)!important}}
.sqi{{background:{bigw('#9fc6cc','#e2c489')} center/150% 150% no-repeat!important}}.sqc.f1 .sqi,.sqc.f4 .sqi{{background-image:{bigw('#edd08e','#e3b3a2',8)}!important}}
nav{{background:rgba(250,248,242,.78)!important}}
#pl{{background:#f4f1ea {sky} top center/100% 62% no-repeat!important}}#pl.p-pre{{background:#f3e2b3 {bigw('#f0cf85','#e2c489',8)} center 120px/150% 420px no-repeat!important}}#pl.p-rest{{background:#1d3f4a {deep} center/cover no-repeat!important}}
.pfg{{background:rgba(255,253,248,.72)!important;-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px)}}#pl.p-rest .pfg{{background:rgba(255,253,248,.94)!important}}.prt{{stroke:rgba(255,255,255,.7)!important}}"""
ST=[('A','Carnet de voyage','papier grainé, encre, cadres tracés à la main, lavis derrière les icônes',A),('B','Moderne et lavis','les cartes actuelles, avec des touches d’aquarelle : en-tête, icônes, vignettes, lecteur',B),('C','Grand large','un ciel et une mer à l’aquarelle derrière chaque page, cartes translucides par-dessus',C)]
F1=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',44);F2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',28)
with sync_playwright() as p:
    b=p.chromium.launch()
    for key,name,desc,css in ST:
        c=b.new_context(viewport={'width':375,'height':812},timezone_id='Europe/Paris',device_scale_factor=2); c.add_init_script("try{localStorage.setItem('cap-oleron-seed1','1')}catch(e){}")
        g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e))); g.route('**/fonts.g*',lambda r:r.abort())
        g.clock.install(time='2026-12-27T10:00:00+01:00'); g.goto('http://localhost:8767/'); g.clock.run_for(1000); g.add_style_tag(content=css); g.clock.run_for(300)
        fs=[]
        def shot(n): f='/tmp/st/%s-%s.png'%(key,n); g.screenshot(path=f); fs.append(f)
        shot('jour'); g.click('nav [data-v=exos]'); g.clock.run_for(300); shot('seq'); g.click('[data-xm=ex]'); g.clock.run_for(200); shot('ex')
        g.click('[data-xm=seq]'); g.evaluate("document.querySelector('.sqc[data-pl=abA]').click()"); g.clock.run_for(200); g.click('[data-pl=go]'); g.clock.run_for(9500); shot('tenue')
        g.click('[data-pl=next]'); g.clock.run_for(1500); shot('repos')
        ims=[Image.open(f) for f in fs]; W=750;H=1624;pad=24;top=150
        sh=Image.new('RGB',(len(ims)*(W+pad)+pad,H+top+pad),'#e9e4d8'); d=ImageDraw.Draw(sh); d.text((pad,28),'Piste %s · %s'%(key,name),font=F1,fill='#1e2422'); d.text((pad,92),desc,font=F2,fill='#555a52')
        for i,im in enumerate(ims): sh.paste(im,(pad+i*(W+pad),top))
        sh=sh.resize((sh.width//2,sh.height//2),Image.LANCZOS); sh.save('/home/claude/w/Style-%s.png'%key); print(key,sh.size,E)
