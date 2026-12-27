# --- onglet Dessin : défis et techniques ---
i=p.index("const veTab=()=>{const K=veK(),T=fmtD(today);")
p=p[:i]+open('dessin34.js').read()+p[i:]
p=RA(p,"};\nV.job=()=>veJob();\nconst PV=","};\nV.job=()=>veJob();\nV.dessin=()=>veDes();\nconst PV=")
p=RA(p,"/^(exos|veille|guide|job)$/.test(v)?v:'jour');","/^(exos|veille|guide|job|dessin)$/.test(v)?v:'jour');")
open('plan9.js','w').write(p)
h=RA(h,'<button data-v="guide"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/>','<button data-v="dessin"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.500 19.500l1-4L16 5l3 3L8.500 18.500zM14 7l3 3M4.500 19.500h15"/></svg><span>Dessin</span></button><button data-v="guide"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/>')
h=RA(h," if(t.bth!==undefined){",""" if(t.dc!==undefined){DS.c=t.dc;DS.n=0;DCU='';dSave();const y=scrollY;draw();scrollTo(0,y);return}
 if(t.dt!==undefined){DS.t=+t.dt||0;DS.n=0;DCU='';dSave();const y=scrollY;draw();scrollTo(0,y);return}
 if(t.dnx){DS.n=(DS.n+1)%1000;DCU='';dSave();const y=scrollY;draw();scrollTo(0,y);return}
 if(t.ddn){if(DS.d[t.ddn])delete DS.d[t.ddn];else DS.d[t.ddn]=fmtD(today);dSave();const y=scrollY;draw();scrollTo(0,y);return}
 if(t.dte){OP['DT'+t.dte]=true;draw();const e9=$('dte-'+t.dte);if(e9)scrollTo(0,e9.getBoundingClientRect().top+scrollY-70);return}
 if(t.bth!==undefined){""")
D='html[data-th=dark]'
CSS=f"""
/* onglet Dessin */
nav button{{font-size:10px;letter-spacing:-.02em}}nav button svg{{width:22px;height:22px}}
html[data-pg=dessin] body{{background-image:{_bg('#e6c3a8','#b9d4cf',29)}}}
.dsg{{margin-top:10px}}
.dcd{{position:relative;margin-top:16px;padding:16px 16px 14px;background:var(--card);border-radius:18px;box-shadow:var(--sh1);overflow:hidden}}
.dcd::before{{content:'';position:absolute;right:-40px;top:-44px;width:150px;height:150px;border-radius:50%;background:var(--dc,#d98a72);opacity:.16}}
.d-pay{{--dc:#5f93a0}}.d-aqu{{--dc:#c5553c}}.d-por{{--dc:#d99a86}}.d-car{{--dc:#e0b352}}.d-cro{{--dc:#7f8a5a}}
.dk{{position:relative;display:flex;justify-content:space-between;align-items:baseline}}.dk b{{font:700 12px/1 var(--sans);letter-spacing:.1em;text-transform:uppercase}}.dk span{{font:500 13px var(--sans);color:var(--mut)}}
.dcd h3{{position:relative;font-size:24px;line-height:1.15;margin:8px 0 6px}}.dco{{font-size:17px;line-height:1.45}}
.dsk{{margin:14px 0 4px}}.dsk svg{{display:block;width:100%;height:auto}}.dsk text{{font:9.5px var(--sans);fill:#2b2a26}}
.dst{{margin:12px 0 0;padding-left:24px}}.dst li{{margin:7px 0;font-size:16.5px;line-height:1.4}}
.dtip{{margin-top:12px;padding:11px 13px;border-radius:12px;background:var(--soft);font-size:15.5px;line-height:1.4}}.dtip b,.dle p b,.dex b{{display:block;font:700 11.5px/1 var(--sans);letter-spacing:.1em;text-transform:uppercase;color:var(--mut);margin-bottom:5px}}
.dle{{display:flex;align-items:center;justify-content:space-between;margin-top:14px}}.dle p{{font-size:16px;font-weight:600;line-height:1.25;min-width:0}}.dle .lnk{{flex:none;margin-left:10px}}
.dac{{display:flex;margin-top:14px}}.dac .cta{{flex:1 1 0;margin:0;min-height:50px;font-size:16px;border-radius:14px}}.dac .cta.alt{{margin-right:8px;border-width:1.5px}}.dac [aria-pressed=true]{{background:#3f8a55}}
.dvh{{margin-top:34px}}
.dtf{{background:var(--card);border-radius:14px;box-shadow:var(--sh1);margin-top:8px;padding:0 14px}}.dtf>summary{{display:flex;align-items:center;justify-content:space-between;list-style:none;min-height:52px;font-style:normal;color:var(--ink)}}.dtf>summary::-webkit-details-marker{{display:none}}.dtf>summary b{{font-size:16.5px;font-weight:600}}.dtf>div{{padding:0 0 14px}}.dtf p{{font-size:16px;line-height:1.5}}.dex{{margin-top:10px;padding:11px 13px;border-radius:12px;background:var(--soft)}}
.dyt{{margin-top:12px;border-radius:12px;border-width:1.5px;font-size:15px;font-weight:600}}
.ddl{{margin-top:22px}}.ddr{{display:flex;justify-content:space-between;align-items:baseline;padding:8px 0;border-top:1px solid var(--line)}}.ddr b{{font-weight:600;font-size:15.5px;min-width:0}}.ddr span{{flex:none;margin-left:10px;font-size:13px;color:var(--mut)}}
.dnt{{margin-top:18px;font-size:13.5px}}
"""
i=h.rindex('</style>');h=h[:i]+CSS+h[i:]
open('shell9.html','w').write(h)
