# --- sans en-tête illustré : fonds et icônes à l'aquarelle, épuré ---
p=R(p,[("document.documentElement.setAttribute('data-v',v);","document.documentElement.setAttribute('data-v',v);document.documentElement.setAttribute('data-pg',/^(sem|mois|vol|prog)$/.test(v)?'plan':/^(exos|veille|guide)$/.test(v)?v:'jour');")])
open('plan9.js','w').write(p)
def _bg(c1,c2,seed=5):
    return _svg(f"<ellipse cx='300' cy='70' rx='190' ry='110' fill='{c1}' opacity='.5'/><ellipse cx='70' cy='160' rx='150' ry='66' fill='{c2}' opacity='.42'/>",400,320,seed,26,.012)
D='html[data-th=dark]'
FAM=[('Gainage','#e0b352',8),('Jambes','#c5553c',6),('Dévers et tirage','#5f93a0',3),('Poussée','#d99a86',15),('Étirements et rouleau','#a9c3a0',12),('Autres exercices','#b9b2a2',20)]
RUB=[('actu','#7ab8c6',3),('energie','#e0b352',8),('culture','#a9c3a0',12),('esprit','#d98a72',6),('travail','#b9b2a2',20),('offres','#c3a3c7',17)]
CSS=f"""
/* ---- sans en-tête illustré : fonds et icônes à l'aquarelle ---- */
html #ridge,html[data-v=jour] #ridge,#plate{{display:none!important}}.top,html[data-v=jour] .top,html:not([data-v=jour]) .top{{padding-bottom:12px}}
body{{background:#f4f1ea {_bg('#a9cdd3','#e2c489',5)} top center/100% 380px no-repeat}}
html[data-pg=plan] body{{background-image:{_bg('#9db8c9','#cfdde2',9)}}}html[data-pg=exos] body{{background-image:{_bg('#ecd0a4','#e6bcab',13)}}}html[data-pg=veille] body{{background-image:{_bg('#a9cfc4','#bcd9dc',17)}}}html[data-pg=guide] body{{background-image:{_bg('#bcd3ad','#e6cf9c',21)}}}
{D} body,{D}[data-pg] body{{background:#101d23 {_bg('#1f4854','#2f6472',5)} top center/100% 380px no-repeat}}
nav button svg{{box-sizing:content-box;padding:5px;margin:-5px 0 -2px;background-repeat:no-repeat;background-position:center;background-size:100% 100%}}nav [aria-current] svg{{background-image:{_blob('#e9b65c',4,.7)}}}{D} nav [aria-current] svg{{background-image:{_blob('#e9b65c',4,.28)}}}
.xgh::before{{content:'';flex:none;width:30px;height:30px;margin-right:10px;background:center/100% 100% no-repeat}}
"""+''.join(".xgh[data-xg=\"%s\"]::before{background-image:%s}"%(n,_blob(c,s,.8)) for n,c,s in FAM)+''.join(".c-%s .vi2{background-image:%s}"%(n,_blob(c,s,.8)) for n,c,s in RUB)+f"""
.vi2{{border:0!important;background:center/118% 118% no-repeat;border-radius:0!important;width:34px!important;height:34px!important;color:var(--ink)!important}}{D} .vi2{{color:#12222a!important}}
"""
i=h.rindex('</style>');h=h[:i]+CSS+h[i:]
h=_re.sub(r"Version du \d+ [a-zéû]+, \d+ h \d+",VER17,h)
open('shell9.html','w').write(h)
