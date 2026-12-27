# --- style « Grand large » : ciel et mer à l'aquarelle derrière les pages ---
import urllib.parse as _up
def _svg(body,w=400,h=200,seed=3,scale=18,freq=.025,par='none'):
    s=f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' preserveAspectRatio='{par}'><filter id='w' x='-20%' y='-20%' width='140%' height='140%'><feTurbulence type='fractalNoise' baseFrequency='{freq}' numOctaves='4' seed='{seed}' result='n'/><feDisplacementMap in='SourceGraphic' in2='n' scale='{scale}' result='d'/><feGaussianBlur in='d' stdDeviation='.9' result='b'/><feColorMatrix in='n' type='matrix' values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1.6 .12' result='a'/><feComposite in='b' in2='a' operator='in'/></filter><g filter='url(#w)'>{body}</g></svg>"
    return 'url("data:image/svg+xml,'+_up.quote(s)+'")'
_blob=lambda c,seed=3,o=.75:_svg(f"<ellipse cx='50' cy='50' rx='34' ry='31' fill='{c}' opacity='{o}'/>",100,100,seed,14,.05,'xMidYMid meet')
_sky=_svg("<rect x='-20' y='-20' width='440' height='190' fill='#a9cdd3' opacity='.55'/><ellipse cx='110' cy='60' rx='150' ry='60' fill='#cfe3e4' opacity='.6'/><ellipse cx='200' cy='205' rx='260' ry='42' fill='#5f93a0' opacity='.5'/><ellipse cx='220' cy='262' rx='250' ry='30' fill='#e2c489' opacity='.7'/>",400,320,11,26,.012)
_big=lambda c1,c2,seed=4:_svg(f"<ellipse cx='200' cy='120' rx='190' ry='110' fill='{c1}' opacity='.5'/><ellipse cx='210' cy='236' rx='170' ry='22' fill='{c2}' opacity='.7'/>",400,280,seed,24,.016)
_deep=_svg("<rect x='-20' y='-20' width='440' height='840' fill='#1d3f4a'/><ellipse cx='120' cy='180' rx='220' ry='150' fill='#2f6472' opacity='.7'/><ellipse cx='300' cy='560' rx='240' ry='200' fill='#163540' opacity='.8'/><ellipse cx='200' cy='760' rx='260' ry='60' fill='#3f7f8c' opacity='.45'/>",400,800,21,40,.008)
_top=_svg("<rect x='-20' y='-30' width='440' height='150' fill='#a9cdd3' opacity='.55'/><ellipse cx='120' cy='50' rx='160' ry='55' fill='#cfe3e4' opacity='.6'/>",400,200,11,26,.012)
CSS=f"""
/* ---- style Grand large ---- */
body{{background:#f4f1ea {_sky} top center/100% 440px no-repeat}}header{{background:none}}
html[data-v=jour] #ridge{{display:block!important;margin:0}}html:not([data-v=jour]) .top{{padding-bottom:24px}}
.top p{{background:rgba(30,36,34,.84)!important}}
details.sx,.xgh,.sqc,.pil,.tot,.go>button{{background:rgba(255,253,248,.86);box-shadow:inset 0 1px 0 rgba(255,255,255,.7),0 8px 24px rgba(30,60,70,.1)}}
.ic{{background-color:transparent!important;color:var(--ink)!important;width:46px!important;height:46px!important;border-radius:0!important;background-size:118% 118%;background-position:center;background-repeat:no-repeat}}
.ic.run{{background-image:{_blob('#5f93a0',3)}}}.ic.bloc{{background-image:{_blob('#c5553c',6)}}}.ic.renfo{{background-image:{_blob('#e0b352',8)}}}.ic.calm,.ic.x,.ic.etir{{background-image:{_blob('#a9c3a0',12)}}}
.seg{{background:rgba(255,253,248,.6)}}.xsc button,.ch button,.jump button{{background:rgba(255,253,248,.86)}}
.sqi{{background:{_big('#9fc6cc','#e2c489')} center/150% 150% no-repeat!important}}.sqc.f1 .sqi{{background-image:{_big('#edd08e','#e2c489',8)}!important}}.sqc.f2 .sqi{{background-image:{_big('#d9b99a','#e2c489',5)}!important}}.sqc.f4 .sqi{{background-image:{_big('#e3b3a2','#e2c489',15)}!important}}.sqc.f5 .sqi{{background-image:{_big('#b7cfa9','#e2c489',17)}!important}}
nav{{background:rgba(250,248,242,.84)}}
#pl{{background:#f4f1ea {_sky} top center/100% 62% no-repeat}}#pl.p-intro{{background:#f4f1ea {_top} top center/100% 230px no-repeat}}#pl.p-pre{{background:#f3e2b3 {_big('#f0cf85','#e2c489',8)} center 120px/150% 420px no-repeat}}#pl.p-rest,#pl.p-fin{{background:#1d3f4a {_deep} center/cover no-repeat;color:#fff}}
#pl.pz .pbody{{opacity:.6}}#pl.p-rest.pz .pph{{color:#9fd3d6}}
.pfg{{background:rgba(255,253,248,.8)}}#pl.p-rest .pfg{{background:rgba(255,253,248,.95)}}#pl.p-hold .prt,#pl.p-reps .prt{{stroke:rgba(255,255,255,.75)}}
.pft{{background:linear-gradient(rgba(244,241,234,0),#f4f1ea 34%)}}#pl.p-fin .pck{{color:#1d3f4a}}#pl.p-fin .pgo{{color:#1d3f4a}}
"""
i=h.rindex('</style>');h=h[:i]+CSS+h[i:]
h=h.replace('<meta name="theme-color" content="#f4f1ea">','<meta name="theme-color" content="#c3dcde">')
h=_re.sub(r"Version du \d+ [a-zéû]+, \d+ h \d+",VER17,h)
open('shell9.html','w').write(h)
