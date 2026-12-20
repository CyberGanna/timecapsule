#!/usr/bin/env python3
"""People page: person cards follow the card rule (Gabriele, 2026-12-20:
"make them more beautiful and readable and coherent with the rest").

- Card: no outline, one soft shadow, solid #20264A, 12px corners, lifts 3px on
  hover (same as Tables and Conversations cards). No space backdrop, no green
  outline on live cards.
- Top row: portrait left, Follow right (same shape as the Follow button in the
  person pop-up). Name in the serif used for card titles, Trusted badge beside
  it, then city, "Met at", bio, topics as colour dot + name (no pill), one
  quiet line for tables and TimeCoins.
- Next table sits under a neutral rule: green LIVE label or the time in a
  neutral colour (gold stays for TimeCoins), table title, Join / Save.
- Same real portraits as on Tables and Conversations, drawn inside the
  avatar's own svg; the drawn face shows if a portrait does not load.
- "You've sat with" tiles follow the same card rule.

Additive: a font link, one style block and one script that replaces card()
and wraps av(). Idempotent, marker "tc-pcards" (an older block is replaced).
Run after wavelength/, people-norating/ and the other People patches,
before lang-dormant/ and fouc/.
Usage: python3 people-cards/patch.py [files]
"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or ["help/live-pages/people.html", "invite/pages/people.html"]
FACES = {
 "Gregory": "1545167622-3a6ac756afa4", "Gabriele": "1500648767791-00dcc994a43e", "You": "1500648767791-00dcc994a43e",
 "Lena": "1508214751196-bcfd4ca60f91", "Tom": "1506277886164-e25aa3f4ef7f", "Ana": "1531123897727-8f129e1688ce",
 "Sofia": "1580489944761-15a19d654956", "Marco": "1547425260-76bcadfb4f2c", "Nikos": "1568602471122-7832951cc4c5",
 "Lea": "1544005313-94ddf0286df2", "Ines": "1607746882042-944635dfe10e", "Jonas": "1463453091185-61582044d556",
 "Maya": "1548142813-c348350df52b", "Yuki": "1534528741775-53994a69daeb", "Kofi": "1566492031773-4f4e44671857",
 "Mia": "1520813792240-56fc4a3765a7", "Elif": "1531746020798-e6953c6e8e04", "David": "1542909168-82c3e7fdca5c",
 "Amara": "1614174756993-80e8a9ca854b", "Omar": "1758874574397-e56dfcfc116d", "Priya": "1767607740661-05e668190cdc",
 "Elena": "1758686254563-5c5ab338c8b9", "Noah": "1472099645785-5658abf4ff4e",
}
FONT = ('<link id="tc-pcards-font" rel="stylesheet" href="https://fonts.googleapis.com/css2?'
        'family=Literata:opsz,wght@7..72,400;7..72,500&display=swap">')
CSS = """<style id="tc-pcards">
html .grid{grid-template-columns:repeat(auto-fill,minmax(272px,1fr));gap:22px}
html .pc,html .pc:hover,html .pc.live{border:0;border-radius:12px;background:#20264A;box-shadow:0 14px 28px rgba(4,6,20,.5);overflow:visible}
html .pc>a.cover{border-radius:12px}
html .pc{transition:none;transform:none}
@media (hover:hover) and (min-width:641px){html .pc{transition:transform .2s}html .pc:hover{transform:translateY(-3px)}}
@media (prefers-reduced-motion:reduce){html .pc:hover{transform:none}}
html .pc .pb{margin:0;padding:20px 20px 18px;gap:0}
.pc .ptop{display:flex;align-items:flex-start;justify-content:space-between;gap:12px}
html .pc .av{width:64px;height:64px;box-shadow:none;flex:none}
html .pc .av.tr{box-shadow:0 0 0 2px #20264A,0 0 0 4px #7FF0F2}
html .pc .fol{position:relative;z-index:2;top:auto;right:auto;height:34px;padding:0 13px;border-radius:10px;border:0;background:rgba(255,255,255,.08);
  -webkit-backdrop-filter:none;backdrop-filter:none;color:#EEF1FF;font-size:13px;font-weight:500;gap:7px}
html .pc .fol:hover{background:rgba(255,255,255,.14)}
html .pc .fol svg{width:15px;height:15px}
html .pc .fol[aria-pressed=true]{background:none;color:#A9B0D6;padding-right:2px}
html .pc .fol[aria-pressed=true]:hover{color:#EEF1FF;background:none}
html .pc .nm{margin-top:16px;gap:9px}
html .pc .nm b{font-family:Literata,Georgia,serif;font-weight:500;font-size:23px;line-height:1.2;letter-spacing:-.005em;color:#EEF1FF}
html .pc .loc{margin-top:4px;font-size:13px;line-height:1.45;color:#A9B0D6}
html .pc .bio{margin-top:12px;font-size:14.5px;line-height:1.5;color:#DCE0F7;min-height:3em}
html .pc .tags{margin-top:14px;gap:6px 16px}
html .pc .tag{height:auto;padding:0;border-radius:0;background:none;font-size:13px;color:#C9CFF0;gap:7px}
html .pc .stats{margin-top:12px;gap:0;font-size:13px;color:#A9B0D6;flex-wrap:wrap}
html .pc .stats span+span::before{content:"·";margin:0 8px;color:#6E76A8}
html .pc .stats .co b{font-weight:500}
html .pc .next,html .pc .next.idle{margin-top:auto;padding:14px 0 0;border:0;border-top:1px solid rgba(255,255,255,.09);border-radius:0;background:none;font-size:13.5px;min-height:51px}
html .pc .stats,html .pc .wl{margin-bottom:16px}
html .pc .next.idle{color:#A9B0D6;line-height:1.4}
html .pc .next .w small{color:#A9B0D6;font-size:12px;font-weight:500;letter-spacing:0;text-transform:none}
html .pc .next .w small.lv{color:var(--live);font-weight:600;letter-spacing:.06em;text-transform:uppercase;font-size:11.5px}
html .pc .next .w span{margin-top:2px;color:#EEF1FF}
html .pc .jb{height:36px;border-radius:10px;font-size:13px}
html .pc .jb.save{background:rgba(255,255,255,.08);border:0;color:#EEF1FF}
html .pc .jb.save:hover{background:rgba(255,255,255,.14)}
html .pc .jb.save[aria-pressed=true]{background:none;color:var(--lamp);padding:0 2px}
html .pc .wl{margin-top:14px;padding:12px 0 0;border:0;border-top:1px solid rgba(255,255,255,.09);border-radius:0;background:none}
html .pc .wl+.stats{margin-top:0}
html .pc .wlh svg{stroke:var(--lamp)}
html .pc .wl li{background:rgba(255,255,255,.07)}
/* You've sat with */
html .mc,html .mc:hover{border:0;border-radius:12px;background:#20264A;box-shadow:0 6px 14px rgba(4,6,20,.32);padding:14px}
html #met{padding-bottom:26px;margin-bottom:-26px}
html .mc b{font-size:15px}
html .mc small{font-size:12.5px;color:#A9B0D6;margin-top:2px}
@media (max-width:640px){html .grid{gap:16px}html .pc .bio{min-height:0}}
</style>"""
JS = """<script id="tc-pcards-js">/*tc-pcards*/(function(){
if(typeof card!=="function"||typeof av!=="function"||typeof render!=="function")return;
var RFACE=%s,UNS="https://images.unsplash.com/photo-",drawn=av;
av=function(n){var f=RFACE[n],s=drawn(n);return f?s.replace("</svg>",'<image href="'+UNS+f+'?w=160&h=160&fit=crop&crop=faces&q=80&auto=format" width="64" height="64" preserveAspectRatio="xMidYMid slice"/></svg>'):s};
card=function(u){
  var live=u.soon===0,fol=S.follow.has(u.n),sv=S.saved.has(u.n);
  var next=u.soon===null?'<div class="next idle">Joins tables. Not hosting right now.</div>':
   '<div class="next"><div class="w"><small class="'+(live?"lv":"")+'">'+(live?"<i></i>":"")+when(u.soon)+'</small><span>'+esc(u.nt)+'</span></div>'+
   (live?'<button class="jb" data-join="'+u.n+'">Join</button>':'<button class="jb save" data-save="'+u.n+'" aria-pressed="'+sv+'">'+(sv?"Saved":"Save")+'</button>')+'</div>';
  return '<article class="pc'+(live?" live":"")+'">'+
   '<a class="cover" href="'+PROFILE+'" target="_top" aria-label="Open '+u.n+'\\'s profile"></a>'+
   '<div class="pb"><div class="ptop"><div class="av'+(u.t?" tr":"")+'">'+av(u.n)+'</div>'+
   '<button class="fol" data-fol="'+u.n+'" aria-pressed="'+fol+'">'+(fol?CHECK+"Following":FADD+"Follow")+'</button></div>'+
   '<div class="nm"><b>'+u.n+'</b>'+(u.t?'<span class="trust">'+SHIELD+'Trusted</span>':"")+'</div>'+
   '<div class="loc">'+u.city+(u.met?' · Met at “'+esc(u.met)+'”':"")+'</div>'+
   '<p class="bio">'+esc(u.bio)+'</p>'+
   '<div class="tags">'+u.tags.map(function(t){return '<span class="tag"><i style="--c:'+C[t]+'"></i>'+t+'</span>'}).join("")+'</div>'+
   (S.f==="wave"&&typeof wlHTML==="function"?wlHTML(u):"")+
   '<div class="stats"><span><b>'+u.tb+'</b> tables</span><span class="co"><b>● '+u.co+'</b> TimeCoins</span></div>'+
   next+'</div></article>';
};
render();
})();</script>""" % json.dumps(FACES, separators=(",", ":"))
OLD = re.compile(r'<link id="tc-pcards-font"[^>]*>|<style id="tc-pcards">.*?</style>|<script id="tc-pcards-js">.*?</script>', re.S)
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = o = open(p, encoding="utf8").read()
    assert s.count("function card(u){") == 1 and "function render(){" in s, (rel, "card")
    s = OLD.sub("", s)
    k = s.rfind("</body>")
    assert k >= 0, rel
    new = s[:k] + FONT + CSS + JS + s[k:]
    open(p, "w", encoding="utf8").write(new)
    print("patched" if new != o else "unchanged", rel)
