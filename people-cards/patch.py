#!/usr/bin/env python3
"""People page: person cards take the feel of the Profile header and follow
the card rule (Gabriele, 2026-12-20: "more beautiful and readable and coherent
with the rest"; then "no serif. Keep background photos. Maybe center avatar
like in the profile. Try to match a bit more the feel of profile").

- Card: no outline, one soft shadow, solid #20264A, 12px corners, lifts 3px on
  hover (same as Tables and Conversations cards). No green outline when live.
- Like the Profile header: space backdrop fading into the card, portrait
  centred on it, name in Sora (no serif) with the Trusted badge, city, bio,
  topics as colour dot + name (no pill), then numbers over small capital
  labels (tables, TimeCoins in gold). Follow stays top right on the backdrop.
- Next table sits under a neutral rule: green LIVE label or the time in a
  neutral colour (gold stays for TimeCoins), table title, Join / Save.
- Same real portraits as on Tables and Conversations, drawn inside the
  avatar's own svg; the drawn face shows if a portrait does not load.
- "You've sat with" tiles follow the same card rule.

Additive: one style block and one script that replaces card() and wraps av().
Idempotent, marker "tc-pcards" (an older block is replaced).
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
CSS = """<style id="tc-pcards">
html .grid{grid-template-columns:repeat(auto-fill,minmax(272px,1fr));gap:22px}
html .pc,html .pc:hover,html .pc.live{border:0;border-radius:12px;background:#20264A;box-shadow:0 14px 28px rgba(4,6,20,.5);overflow:hidden}
html .pc>a.cover{border-radius:12px}
html .pc{transition:none;transform:none}
@media (hover:hover) and (min-width:641px){html .pc{transition:transform .2s}html .pc:hover{transform:translateY(-3px)}}
@media (prefers-reduced-motion:reduce){html .pc:hover{transform:none}}
/* backdrop kept, fading into the card like the Profile header */
html .pc .bd{height:150px}
html .pc .bd::after{background:linear-gradient(180deg,rgba(32,38,74,0) 0%,rgba(32,38,74,.55) 55%,#20264A 100%)}
html .pc .pb{margin-top:-104px;padding:0 20px 18px;gap:0;align-items:center;text-align:center}
html .pc .av{width:76px;height:76px;flex:none;box-shadow:0 0 0 2.5px rgba(255,255,255,.28),0 8px 20px rgba(4,6,20,.45)}
html .pc .av.tr{box-shadow:0 0 0 2.5px #7FF0F2,0 8px 20px rgba(4,6,20,.45)}
html .pc .fol{height:32px;padding:0 12px;border-radius:10px;font-size:12.5px}
html .pc .fol[aria-pressed=true]{background:rgba(14,18,48,.55);color:#C9CFF0;border-color:rgba(255,255,255,.18)}
html .pc .bd.ecl{background:radial-gradient(circle at 20% 34%,#0B0F2A 15px,rgba(255,236,190,.95) 16px,rgba(242,193,78,.35) 22px,transparent 40px),radial-gradient(1px 1px at 62% 22%,#fff 50%,transparent),radial-gradient(1px 1px at 84% 60%,#fff 50%,transparent),#070A1E}
html .pc .nm{margin-top:14px;gap:8px;justify-content:center}
html .pc .nm b{font-family:inherit;font-weight:600;font-size:20px;line-height:1.2;letter-spacing:-.015em;color:#fff}
html .pc .loc{margin-top:5px;font-size:12.5px;line-height:1.45;color:#A9B0D6}
html .pc .bio{margin-top:10px;font-size:14px;line-height:1.5;color:#DCE0F7;min-height:3em;max-width:30em}
html .pc .tags{margin-top:12px;gap:6px 16px;justify-content:center}
html .pc .tag{height:auto;padding:0;border-radius:0;background:none;font-size:13px;color:#EEF1FF;gap:7px}
html .pc .stats{margin:16px 0 18px;gap:0;justify-content:center;align-items:stretch;color:#A9B0D6}
html .pc .stats span{display:flex;flex-direction:column;align-items:center;padding:0 16px;font-size:10px;font-weight:500;letter-spacing:.09em;text-transform:uppercase;line-height:1.3}
html .pc .stats span+span{border-left:1px solid rgba(255,255,255,.14)}
html .pc .stats b{font-size:21px;font-weight:500;letter-spacing:0;line-height:1.15;color:#EEF1FF}
html .pc .stats .co b{color:var(--gold)}
html .pc .next,html .pc .next.idle{align-self:stretch;text-align:left;margin-top:auto;padding:14px 0 0;border:0;border-top:1px solid rgba(255,255,255,.09);border-radius:0;background:none;font-size:13.5px;min-height:51px}
html .pc .next.idle{color:#A9B0D6;line-height:1.4;justify-content:center;text-align:center}
html .pc .next .w small{color:#A9B0D6;font-size:12px;font-weight:500;letter-spacing:0;text-transform:none}
html .pc .next .w small.lv{color:var(--live);font-weight:600;letter-spacing:.06em;text-transform:uppercase;font-size:11.5px}
html .pc .next .w span{margin-top:2px;color:#EEF1FF}
html .pc .jb{height:36px;border-radius:10px;font-size:13px}
html .pc .jb.save{background:rgba(255,255,255,.08);border:0;color:#EEF1FF}
html .pc .jb.save:hover{background:rgba(255,255,255,.14)}
html .pc .jb.save[aria-pressed=true]{background:none;color:var(--lamp);padding:0 2px}
html .pc .wl{align-self:stretch;margin:14px 0 0;padding:12px 0 0;border:0;border-top:1px solid rgba(255,255,255,.09);border-radius:0;background:none}
html .pc .wl ul{justify-content:center}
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
   '<div class="bd '+u.bd+'"></div>'+
   '<button class="fol" data-fol="'+u.n+'" aria-pressed="'+fol+'">'+(fol?CHECK+"Following":FADD+"Follow")+'</button>'+
   '<div class="pb"><div class="av'+(u.t?" tr":"")+'">'+av(u.n)+'</div>'+
   '<div class="nm"><b>'+u.n+'</b>'+(u.t?'<span class="trust">'+SHIELD+'Trusted</span>':"")+'</div>'+
   '<div class="loc">'+u.city+(u.met?' · Met at “'+esc(u.met)+'”':"")+'</div>'+
   '<p class="bio">'+esc(u.bio)+'</p>'+
   '<div class="tags">'+u.tags.map(function(t){return '<span class="tag"><i style="--c:'+C[t]+'"></i>'+t+'</span>'}).join("")+'</div>'+
   (S.f==="wave"&&typeof wlHTML==="function"?wlHTML(u):"")+
   '<div class="stats"><span><b>'+u.tb+'</b> tables</span><span class="co"><b>'+u.co+'</b> TimeCoins</span></div>'+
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
    new = s[:k] + CSS + JS + s[k:]
    open(p, "w", encoding="utf8").write(new)
    print("patched" if new != o else "unchanged", rel)
