# --- articles longs : texte jusqu'à 6000 caractères, intertitres, listes, plusieurs sources ---
p=RA(p,"x:S(x.x,1400),","x:S(x.x,6000),")
p=RA(p,"if(Array.isArray(x.k)&&x.k.length===5){","if(Array.isArray(x.l)){const ls=x.l.slice(0,8).map(z=>Array.isArray(z)&&typeof z[1]==='string'&&/^https:\\/\\/[^\\s\"'<>]+$/.test(z[1])?[S(z[0],80)||'source',z[1]]:null).filter(Boolean);if(ls.length)o.l=ls}if(Array.isArray(x.k)&&x.k.length===5){")
p=RA(p,"const vBody=x=>x.x.split(/\\n+/).filter(q=>q.trim()).map(q=>`<p>${esc(q)}</p>`).join('');","const vBody=x=>{let o='',ul=0;x.x.split(/\\n+/).forEach(q=>{q=q.trim();if(!q)return;const li=/^[-•–]\\s+/.test(q),hd=/^#{1,3}\\s+/.test(q);if(li&&!ul){o+='<ul>';ul=1}if(!li&&ul){o+='</ul>';ul=0}o+=li?`<li>${esc(q.replace(/^[-•–]\\s+/,''))}</li>`:hd?`<h4>${esc(q.replace(/^#{1,3}\\s+/,''))}</h4>`:`<p>${esc(q)}</p>`});return o+(ul?'</ul>':'')};")
p=RA(p,"const vSrc=x=>x.u?`<p class=\"vs2\">Source : <a href=\"${esc(x.u)}\" target=\"_blank\" rel=\"noopener noreferrer\">${esc(x.s||'lire l’article')}</a></p>`:x.s?`<p class=\"vs2\">Source : ${esc(x.s)}</p>`:'';","const vSrc=x=>(x.u?`<p class=\"vs2\">Source : <a href=\"${esc(x.u)}\" target=\"_blank\" rel=\"noopener noreferrer\">${esc(x.s||'lire l’article')}</a></p>`:x.s?`<p class=\"vs2\">Source : ${esc(x.s)}</p>`:'')+(x.l?`<div class=\"vsl\"><b>Pour aller plus loin</b>${x.l.map(z=>`<a href=\"${esc(z[1])}\" target=\"_blank\" rel=\"noopener noreferrer\">${esc(z[0])}</a>`).join('')}</div>`:'');")
open('plan9.js','w').write(p)
CSS="""
/* articles longs */
.vt h4{font:700 17px/1.3 var(--sans);margin:20px 0 6px}.vt ul{margin:8px 0 8px 20px;padding:0}.vt li{margin:5px 0;line-height:1.5}.vart .vt li{font-size:17px;line-height:1.55}
.vsl{margin-top:14px;font-size:14px}.vsl b{display:block;font:700 12px/1 var(--sans);letter-spacing:.1em;text-transform:uppercase;color:var(--mut);margin-bottom:6px}.vsl a{display:block;padding:7px 0;color:var(--run);border-top:1px solid var(--line);word-break:break-word}
"""
i=h.rindex('</style>');h=h[:i]+CSS+h[i:]
h=_re.sub(r"Version du \\d+ [a-zéû]+, \\d+ h \\d+",VER17,h)
open('shell9.html','w').write(h)
