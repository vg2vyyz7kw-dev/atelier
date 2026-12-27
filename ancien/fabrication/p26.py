# --- mode clair / sombre : suit le téléphone, ou choix manuel ---
_night=_svg("<rect x='-20' y='-20' width='440' height='190' fill='#1f4854' opacity='.75'/><ellipse cx='110' cy='60' rx='150' ry='60' fill='#2f6472' opacity='.5'/><ellipse cx='200' cy='205' rx='260' ry='42' fill='#163540' opacity='.8'/><ellipse cx='220' cy='262' rx='250' ry='30' fill='#6b5a3a' opacity='.45'/>",400,320,11,26,.012)
D='html[data-th=dark]'
DARK=f"""
/* ---- mode sombre ---- */
{D}{{color-scheme:dark;--bg:#101d23;--card:#1a2c34;--ink:#eef0ea;--mut:#a4b1ad;--line:#2d444d;--soft:#22363e;--run:#5b9bab;--bloc:#de5e42;--hot:#de5e42;--renfo:#e0b352;--calm:#35504a;--veg:#5d7f55;--rock:#8a9a96;--sh:#000;--sh1:0 1px 2px rgba(0,0,0,.3),0 6px 18px rgba(0,0,0,.28);--paper:#ece6d8}}
{D} body{{background:#101d23 {_night} top center/100% 440px no-repeat}}
{D} #ridge{{-webkit-filter:invert(1) hue-rotate(180deg) brightness(.9);filter:invert(1) hue-rotate(180deg) brightness(.9)}}
{D} .top p{{background:rgba(238,240,234,.92)!important;color:#101d23!important}}
{D} details.sx,{D} .xgh,{D} .sqc,{D} .pil,{D} .tot,{D} .go>button{{background:rgba(26,44,52,.92);box-shadow:inset 0 1px 0 rgba(255,255,255,.05),0 8px 24px rgba(0,0,0,.3)}}
{D} nav{{background:rgba(16,29,35,.88);border-top-color:rgba(255,255,255,.08)}}
{D} .seg{{background:rgba(26,44,52,.7)}}{D} .xsc button,{D} .ch button,{D} .jump button,{D} footer button,{D} .sh button,{D} .stp button{{background:rgba(26,44,52,.92)}}
{D} .ic{{color:#12222a!important}}
{D} .run{{background-color:#3f6470;color:#fff}}{D} .bloc{{background-color:#b23a22;color:#fff}}{D} .renfo{{background-color:#d9a441;color:#231803}}{D} .calm{{background-color:#35504a;color:#eef0ea}}
{D} .bg svg,{D} .te svg,{D} .ex svg,{D} .pth,{D} .gv svg,{D} .xlb .bg svg{{background-color:var(--paper)!important;border-radius:14px}}{D} .sqi{{background-color:var(--paper)!important}}
{D} .why dd{{color:#c9d2ce}}{D} .sqc>.sqe{{color:#8fa09c}}{D} .lnk{{text-decoration-color:rgba(122,184,198,.4);-webkit-text-decoration-color:rgba(122,184,198,.4)}}
{D} .cta{{box-shadow:0 6px 16px rgba(0,0,0,.35)}}
{D} #pl{{background:#101d23 {_night} top center/100% 62% no-repeat;color:#eef0ea}}{D} #pl.p-intro{{background:#101d23 {_night} top center/100% 300px no-repeat}}{D} #pl.p-pre{{background:#2b2410 {_big('#7a5a1c','#6b5a3a',8)} center 120px/150% 420px no-repeat}}{D} #pl.p-rest,{D} #pl.p-fin{{background:#1d3f4a {_deep} center/cover no-repeat}}{D} #pl.pz{{background:#1a2529}}
{D} .pfg,{D} #pl.p-rest .pfg{{background:var(--paper)}}{D} .ptb button,{D} .pcb{{background:rgba(255,255,255,.12)}}{D} .psg i{{background:rgba(255,255,255,.18)}}
{D} .prt,{D} #pl.p-hold .prt,{D} #pl.p-reps .prt{{stroke:rgba(255,255,255,.16)}}{D} #pl.p-pre .pph{{color:#e9c46a}}{D} #pl.p-pre .prv{{stroke:#e9c46a}}{D} #pl.p-rest .prv{{stroke:#fff}}
{D} .pcm{{background:#eef0ea;color:#101d23}}{D} .pft{{background:linear-gradient(rgba(16,29,35,0),#101d23 34%)}}{D} #pl.p-fin .pft{{background:none}}
{D} .c-actu{{--c:#7ab8c6}}{D} .c-energie{{--c:#e0b352}}{D} .c-culture{{--c:#93bd8a}}{D} .c-esprit{{--c:#ee8268}}{D} .c-travail{{--c:#cfd6d2}}{D} .c-offres{{--c:#c9a9cd}}
{D} .pnn [aria-pressed=true],{D} .pob[aria-pressed=true],{D} .xsc [aria-pressed=true],{D} .ch [aria-pressed=true],{D} .jump [aria-pressed=true],{D} .sqg{{color:#101d23}}{D} .xsc [aria-pressed=true],{D} .ch [aria-pressed=true],{D} .jump [aria-pressed=true]{{background:var(--ink);border-color:var(--ink)}}{D} .sqp::after{{border-left-color:#101d23}}
{D} .lnk{{color:#7ab8c6}}{D} details.sx[open]>summary b{{color:var(--ink)}}{D} .pph{{color:#ee8268}}{D} #pl.p-rest .pph{{color:#9fd3d6}}
/* bouton et réglage d'apparence */
#thb{{margin-left:auto;margin-right:8px;width:40px;height:40px;min-height:40px;border-radius:50%;padding:0;display:flex;align-items:center;justify-content:center;background:rgba(255,253,248,.55);flex:none}}#thb svg{{width:20px;height:20px;stroke:currentColor;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}}{D} #thb{{background:rgba(26,44,52,.8)}}
#thb .mo{{display:none}}{D} #thb .mo{{display:block}}{D} #thb .su{{display:none}}
.ths{{margin:0 0 12px;max-width:320px}}.ths button{{border:0!important;box-shadow:none!important;margin:0!important;border-radius:0!important;background:none!important;min-height:40px}}.ths [aria-pressed=true]{{background:var(--ink)!important;color:var(--bg)!important}}.thl{{margin:0 0 6px;font-weight:600;color:var(--ink)}}
"""
i=h.rindex('</style>');h=h[:i]+DARK+h[i:]
HEAD="""<script>(function(){var d=document.documentElement,m=window.matchMedia&&matchMedia('(prefers-color-scheme: dark)');function get(){try{return localStorage.getItem('cap-oleron-theme')||'auto'}catch(e){return'auto'}}function ap(){var t=get(),k=t==='auto'?(m&&m.matches?'dark':'light'):t;d.setAttribute('data-th',k);d.setAttribute('data-thp',t);var c=document.querySelector('meta[name=theme-color]');if(c)c.setAttribute('content',k==='dark'?'#16303a':'#c3dcde')}window.capTheme=function(t){if(t){try{localStorage.setItem('cap-oleron-theme',t)}catch(e){}}ap();return get()};ap();if(m){if(m.addEventListener)m.addEventListener('change',ap);else if(m.addListener)m.addListener(ap)}})()</script>"""
a='</style></head><body>';assert h.count(a)==1;h=h.replace(a,'</style>'+HEAD+'</head><body>')
h=R(h,[
('<header><div class="top"><h1>Cap sur Oléron</h1><p id="left"></p></div>','<header><div class="top"><h1>Cap sur Oléron</h1><button id="thb" aria-label="Passer en mode clair ou sombre"><svg class="su" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.500 10.500z"/></svg><svg class="mo" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.600 5.600L7 7M17 17l1.400 1.400M5.600 18.400L7 17M17 7l1.400-1.400"/></svg></button><p id="left"></p></div>'),
('<footer><button id="anim"></button>','<footer><p class="thl">Apparence</p><div class="seg ths"><button data-th="auto">Auto</button><button data-th="light">Clair</button><button data-th="dark">Sombre</button></div><button id="anim"></button>'),
(" if(b.id==='bil'){copy(bilan(),b);return}"," if(b.id==='thb'){capTheme(document.documentElement.getAttribute('data-th')==='dark'?'light':'dark');thUI();return}\n if(t.th){capTheme(t.th);thUI();return}\n if(b.id==='bil'){copy(bilan(),b);return}"),
("draw();ridge();link().catch(()=>{});","const thUI=()=>{const p=document.documentElement.getAttribute('data-thp')||'auto';[].forEach.call(document.querySelectorAll('.ths button'),x=>x.setAttribute('aria-pressed',x.dataset.th===p))};thUI();\ndraw();ridge();link().catch(()=>{});"),
])
h=_re.sub(r"Version du \d+ [a-zéû]+, \d+ h \d+",VER17,h)
open('shell9.html','w').write(h)
