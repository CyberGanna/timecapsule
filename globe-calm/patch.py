#!/usr/bin/env python3
"""Globe (World + home page hero), Gabriele 2026-12-14: "we don't need the bubbles of people talking
when I don't do any actions. Let's push people to click on the dots. Maybe the stop listening should
have the square icon."
1. No speech bubbles while nothing is being listened to. (The bubble of the table you ARE listening
   to is unchanged.)
2. The invitation to click moves from a tiny line at the bottom right to the headline block:
   a pulsing teal dot + "Click a dot to listen in" ("Tap a dot..." on phones) under the Join button.
   The old line in the legend is hidden; the legend keeps its two keys.
3. The hosts' dots breathe a little more visibly (ring 1.5px, wider, brighter).
4. "Stop listening" carries the square stop icon; the small pill's close cross becomes the same square.
Idempotent, marker "tc-globe-calm". Re-run after rebuilding World or the landing: after listen-voice/,
globe-join/, globe-direct/, globe-faces/, globe-touch/; before lang-dormant/ and fouc/.
  python3 globe-calm/patch.py
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['world/timecapsule-world.html', 'landing/world-base.html', 'landing/timecapsule-landing.html',
         'landing/timecapsule-landing-artifact.html']
R = [
 ('for(const b of (W<760?[]:bubbles)){if(!card.hidden||(FOCT&&b.T!==FOCT))continue;',
  'for(const b of (W<760?[]:bubbles)){if(!FOCT/*tc-globe-calm: no bubbles at rest*/||!card.hidden||b.T!==FOCT)continue;'),
 ('ctx.strokeStyle=`rgba(127,240,242,${(1-k)*.6})`;ctx.lineWidth=1;ctx.beginPath();ctx.arc(x,y,r+2+k*10,0,7);ctx.stroke()}',
  'ctx.strokeStyle=`rgba(127,240,242,${(1-k)*.85})`;ctx.lineWidth=1.5;ctx.beginPath();ctx.arc(x,y,r+2+k*14,0,7);ctx.stroke()}'),
 ('<path d="M6 6l12 12M18 6L6 18"/></svg></button></div>',
  '<rect x="7" y="7" width="10" height="10" rx="2" fill="currentColor" stroke="none"/></svg></button></div>'),
]
HINT = ('  <p class="gc-hint"><i aria-hidden="true"></i><span class="dk">Click a dot to listen in</span>'
        '<span class="mb">Tap a dot to listen in</span></p>\n')
HUD_END = '</div>\n<div class="count">'
CSS = '''<style id="tc-globe-calm">
.hud p.gc-hint{display:flex;align-items:center;gap:12px;margin:22px 0 0;font-size:15px;line-height:1.3;color:#EEF1FF;max-width:none}
.gc-hint i{position:relative;flex:none;width:9px;height:9px;margin-left:5px;border-radius:50%;background:#17C3C8;box-shadow:0 0 8px rgba(23,195,200,.7)}
.gc-hint i:after{content:"";position:absolute;inset:-1px;border-radius:50%;border:1.5px solid #7FF0F2;animation:gcring 2.4s ease-out infinite}
@keyframes gcring{0%{transform:scale(1);opacity:.9}100%{transform:scale(3.2);opacity:0}}
#glg .glg-h{display:none!important}
#lbar .lb-x{display:inline-flex;align-items:center;gap:9px}
#lbar .lb-x:before{content:"";flex:none;width:10px;height:10px;border-radius:2px;background:currentColor}
@media (max-width:759px){.hud p.gc-hint{margin-top:14px;font-size:14px}}
@media (prefers-reduced-motion:reduce){.gc-hint i:after{animation:none;transform:scale(1.9);opacity:.5}}
</style>'''
for rel in FILES:
    f = os.path.join(ROOT, rel)
    s = open(f, encoding='utf-8').read()
    for old, new in R:
        if new in s: continue
        assert s.count(old) == 1, (rel, old[:60])
        s = s.replace(old, new)
    if 'class="gc-hint"' not in s:
        assert s.count(HUD_END) == 1, (rel, 'hud end')
        s = s.replace(HUD_END, HINT + HUD_END)
    s = re.sub(r'<style id="tc-globe-calm">.*?</style>', '', s, flags=re.S)
    i = s.rindex('</body>')
    s = s[:i] + CSS + s[i:]
    open(f, 'w', encoding='utf-8').write(s)
    print('globe-calm patched', rel)
