# --- le fichier .html embarque les éditions de veille connues au moment où il est créé ---
import json as _j,glob as _g
_E={}
for f in sorted(_g.glob('veille-20*.json')):
    d=_j.load(open(f))
    if f>='veille-2026-12-25': _E[d['date']]=d
_S=_j.dumps(_E,ensure_ascii=False).replace("<","\\u003c")
p=R(p,[
("let DBOK=false,VD='',","const VE0={};{const z="+_S+";Object.keys(z).forEach(k=>{VE0[k]=okV(z[k])})}VE=Object.assign({},VE0);\nlet DBOK=false,VD='',"),
])
h=R(h,[("const m=Object.assign({},n);","const m=Object.assign({},VE0,n);"),
("'Copie hors ligne : ton suivi reste sur cet appareil et la veille n’arrive pas. Ouvre plutôt le lien claude.ai dans Safari.'","'Fichier hors ligne : ton suivi reste sur cet appareil. La veille est celle incluse dans ce fichier.'")])
h=_re.sub(r"Version du \d+ [a-zéû]+, \d+ h \d+",VER17,h)
open('plan9.js','w').write(p); open('shell9.html','w').write(h)
