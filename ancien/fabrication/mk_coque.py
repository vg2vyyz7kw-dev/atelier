# Produit site/src/styles/coque.css : la coque commune aux deux moteurs du site
# (mini-applis en haut, retour au fil du jour dans la barre du bas, cartes du fil).
# Les taches d'aquarelle reprennent la recette de site/src/lib/aquarelle.ts.
import json,os,urllib.parse as up
_AT=os.environ.get('ATELIER') or ('../..' if os.path.exists('../../site/src/lib/coque.json') else '/home/claude/atelier')
C=json.load(open(_AT+'/site/src/lib/coque.json'))
def tache(c,g,o=.85):
    s=("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100' preserveAspectRatio='xMidYMid meet'><filter id='w' x='-20%%' y='-20%%' width='140%%' height='140%%'>"
       "<feTurbulence type='fractalNoise' baseFrequency='0.05' numOctaves='4' seed='%d' result='n'/><feDisplacementMap in='SourceGraphic' in2='n' scale='14' result='d'/>"
       "<feGaussianBlur in='d' stdDeviation='.9' result='b'/><feColorMatrix in='n' type='matrix' values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1.6 .12' result='a'/>"
       "<feComposite in='b' in2='a' operator='in'/></filter><g filter='url(#w)'><ellipse cx='50' cy='50' rx='34' ry='31' fill='%s' opacity='%s'/></g></svg>")%(g,c,o)
    return 'url("data:image/svg+xml,'+up.quote(s,safe="-_.!~*'()")+'")'
css="""/* Coque commune aux deux moteurs du site : NE PAS modifier à la main.
   Produite par ancien/fabrication/mk_coque.py à partir de site/src/lib/coque.json. */
/* les quatre mini-applis, sous le titre */
.minis{display:flex;justify-content:space-between;box-sizing:border-box;max-width:560px;margin:0 auto;padding:4px 22px 12px}
.minis>*{display:flex;flex-direction:column;align-items:center;width:25%;margin:0;padding:0;border:0;background:none;box-shadow:none;font:600 11.5px/1.2 var(--sans);letter-spacing:0;color:var(--mut);text-decoration:none;-webkit-tap-highlight-color:transparent}
.mp{display:flex;align-items:center;justify-content:center;width:52px;height:52px;margin:0 0 3px;border-radius:50%;background:center/118% 118% no-repeat;color:#1e2422}
.mp svg{width:25px;height:25px;fill:none;stroke:currentColor;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
html[data-th=dark] .mp{color:#12222a}
.minis [aria-current]{color:var(--ink);font-weight:700}
.minis [aria-current] .mp{box-shadow:0 0 0 2px var(--ink)}
header .top{align-items:center;min-height:40px;padding-bottom:10px!important}
.top h1{margin:0;font-size:28px;line-height:1.05}
.top h1 a,.top h1 button{display:block;min-height:0;height:auto;width:auto;margin:0;padding:0;border:0;border-radius:0;background:none;box-shadow:none;font:inherit;line-height:inherit;letter-spacing:inherit;color:inherit;text-align:left;text-decoration:none;-webkit-tap-highlight-color:transparent}
/* barre du bas : le retour au fil du jour, séparé des écrans de la mini-appli */
nav .maison{flex:0 0 62px!important;position:relative}
nav .maison::after{content:'';position:absolute;right:0;top:13px;bottom:13px;width:1px;background:var(--line)}
nav .nb{position:absolute;top:5px;left:50%;margin-left:7px;min-width:17px;height:17px;padding:0 4px;box-sizing:border-box;border-radius:9px;background:var(--bloc);color:#fff;font:700 10.5px/17px var(--sans);font-style:normal;text-align:center}
/* le fil du jour */
.fdt{font:500 14px/1.3 var(--sans);color:var(--mut);margin:0 2px}
.titre-m{font:700 12px/1 var(--sans);letter-spacing:.1em;text-transform:uppercase;color:var(--mut);margin:22px 2px 8px}
.fil{display:block;box-sizing:border-box;width:100%;position:relative;overflow:hidden;margin:0;padding:15px 16px;border:0;border-radius:var(--r);background:var(--card);box-shadow:var(--sh1);text-align:left;text-decoration:none;font:inherit;color:inherit;-webkit-tap-highlight-color:transparent}
.fil .vk{display:flex;justify-content:space-between;align-items:baseline;font:500 13px/1.2 var(--sans);font-style:normal;color:var(--mut)}
.fil .vg{display:block;font:700 13.5px/1.2 var(--sans);letter-spacing:.07em;text-transform:uppercase}
.fil b{display:block;margin-top:5px;font:700 22px/1.16 var(--ser)}
.fil .m{display:block;margin-top:6px;font:400 16px/1.35 var(--ser)}
.fil .cta{display:flex;align-items:center;justify-content:center;box-sizing:border-box;width:100%;margin-top:13px;min-height:48px;text-align:center}
.fil .ph{display:block;height:150px;margin:-15px -16px 12px;background:var(--soft);overflow:hidden}
.fil .ph img{display:block;width:100%;height:100%;object-fit:cover}
.fil .ph.absente{display:none}
.fil>a{display:block;text-decoration:none;color:inherit}
.fil .suite{margin-top:12px;padding-top:11px;border-top:1px solid var(--line);font:600 14px/1.3 var(--sans);color:var(--mut)}
.fil .li2{display:flex;align-items:baseline;justify-content:space-between;margin-top:7px;font:400 16px/1.3 var(--ser)}
.fil .li2 span{font:500 13px var(--sans);color:var(--mut);margin-left:10px;white-space:nowrap}
"""
for m in C['minis']:
    css+=".mi-%s .mp{background-image:%s}\n"%(m['cle'],tache(m['couleur'],m['graine']))
open(_AT+'/site/src/styles/coque.css','w').write(css)
print(len(css))
