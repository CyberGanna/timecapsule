#!/usr/bin/env python3
"""Globe (World + landing hero): a click on a dot starts listening straight away, no card first,
and the listening player looks like the live cards of the phone Tables page (Gabriele 2026-12-13:
"I would skip the popup when I click. I would open directly the floater. Maybe add the avatars" /
"Maybe make it similar to the new list view on mobile cards").
Player = one card (#20264A, 16px corners, one shadow, no border): LIVE + who is speaking + moving
sound bars, Pause and Close; the question in full; topic and host; a cluster of up to four faces
(host largest, "+N", green ring on the speaker); bottom line: free minutes (signed out) and the
teal "Join on video" button.
The old details card still opens for a table that cannot be listened to, for a signed-out visitor
whose free minutes are over, and from the question in the player.
Re-run after rebuilding World or the landing (after listen-voice/, globe-join/). Idempotent."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['world/timecapsule-world.html', 'landing/world-base.html', 'landing/timecapsule-landing.html',
         'landing/timecapsule-landing-artifact.html']
R = [
 # 1. click = listen
 ('  if(!best){card.hidden=true;return}\n  showCard(best,x,y);\n}',
  '  if(!best){card.hidden=true;return}\n  /*tc-globe-direct*/if(typeof LIS!=="undefined"&&best.lis&&!(SO&&freeUsed&&LIS.left<=0)){card.hidden=true;if(LIS.T!==best)lisStart(best);else if(!LIS.on)lisPause();return}\n  showCard(best,x,y);\n}'),
 # 2. faces, topic and host in the player
 ('  bar.querySelector(".lb-t span").textContent=T.t;\n',
  '  bar.querySelector(".lb-t span").textContent=T.t;\n'
  '  {const lf=bar.querySelector(".lb-faces");if(lf&&lf.dataset.t!==T.t){lf.dataset.t=T.t;lf.innerHTML=T.p.slice(0,4).map(([n])=>`<span class="f" data-n="${n}">${face(n)}</span>`).join("")+(T.p.length>4?`<span class="more">+${T.p.length-4}</span>`:"");'
  'bar.querySelector(".lb-meta").innerHTML=`<i></i><span>${T.th}</span><span> · </span><span>with</span> <b data-noi18n>${T.p[0][0]}</b>`}}\n'),
 ('function setWho(n){const w=bar.querySelector(".lb-who");',
  'function setWho(n){{const fs=[...bar.querySelectorAll(".lb-faces .f")];if(n&&fs.length&&!fs.some(s=>s.dataset.n===n)){const l=fs[fs.length-1];l.dataset.n=n;l.innerHTML=face(n)}fs.forEach(s=>s.classList.toggle("sp",!!n&&s.dataset.n===n))}const w=bar.querySelector(".lb-who");'),
]
BAR = '''<div id="lbar" hidden role="region" aria-label="Listening to a live table">
  <div class="lb-top"><b class="lb-live" data-noi18n>LIVE</b><div class="lb-s" aria-live="polite"><span class="lb-who">Listening</span></div><span class="lb-eq" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></span>
    <button class="ic pp" type="button" aria-label="Pause"></button>
    <button class="ic lb-x" type="button" aria-label="Stop listening"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>
  <div class="lb-mid"><div class="lb-tx">
    <button class="lb-t" type="button" title="Show this table"><i></i><span></span></button>
    <div class="lb-meta"></div></div>
    <span class="lb-faces" aria-hidden="true"></span></div>
  <div class="lb-bot"><span class="lb-free" hidden><span>Free listen</span> <span class="lb-left mono">5:00</span></span>
    <a class="lb-chair" href="#" target="_top">Join on video</a></div>
</div>

'''
CSS = '''<style id="tc-globe-direct-css">
#lbar{display:block;width:min(372px,calc(100vw - 24px));padding:14px 16px 14px;border:0;border-radius:16px;background:#20264A;backdrop-filter:none;box-shadow:0 14px 28px rgba(4,6,20,.5)}
#lbar[hidden]{display:none}
.lb-top{display:flex;align-items:center;gap:8px;min-height:28px}
.lb-live{flex:none;font-size:12.5px;font-weight:700;letter-spacing:.04em;color:var(--live,#3DDC84)}
#lbar.paused .lb-live,#lbar.off .lb-live{color:var(--mute)}
#lbar .lb-s{flex:1;min-width:0;font-size:12.5px;color:var(--soft)}
#lbar .lb-eq{flex:none;width:auto;height:16px;align-items:center;gap:2.5px;margin-right:2px}
#lbar .lb-eq i{flex:none;width:2.5px;border-radius:2px;background:#3DDC84;transform-origin:center}
#lbar .lb-eq i:nth-child(1){height:7px}#lbar .lb-eq i:nth-child(2){height:14px}#lbar .lb-eq i:nth-child(3){height:9px}#lbar .lb-eq i:nth-child(4){height:16px}#lbar .lb-eq i:nth-child(5){height:11px;animation-delay:-.7s}#lbar .lb-eq i:nth-child(6){height:5px;animation-delay:-.35s}
#lbar button.ic{width:30px;height:30px;margin-right:-4px}
.lb-mid{display:grid;grid-template-columns:minmax(0,1fr) 104px;column-gap:10px;align-items:start;margin-top:8px}
#lbar .lb-tx{display:block;min-width:0}
#lbar .lb-t{display:block;width:100%;font-size:18px;line-height:1.3;font-weight:600;color:var(--fg);text-align:left;cursor:pointer}
#lbar .lb-t i{display:none}
#lbar .lb-t span{display:block;white-space:normal;overflow:visible;text-overflow:clip;text-wrap:balance}
.lb-meta{margin-top:8px;font-size:14px;line-height:1.45;color:var(--mute)}
.lb-meta i{display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--c);margin-right:7px;vertical-align:1px}
.lb-meta b{font-weight:500;color:var(--soft)}
.lb-faces{display:block;position:relative;width:104px;height:92px;margin:2px -4px 0 0;pointer-events:none}
.lb-faces .f{position:absolute;border-radius:50%;overflow:hidden;box-shadow:0 0 0 2.5px #20264A;transition:box-shadow .5s ease}
#lbar .lb-faces .f svg{width:100%;height:100%;display:block;stroke:none;fill:initial}
.lb-faces .f.sp{box-shadow:0 0 0 2.5px #20264A,0 0 0 4.5px #3DDC84,0 0 14px 3px rgba(61,220,132,.35)}
.lb-faces .f:nth-child(1){left:38px;top:22px;width:50px;height:50px;z-index:5}
.lb-faces .f:nth-child(2){left:4px;top:6px;width:34px;height:34px;z-index:4}
.lb-faces .f:nth-child(3){left:70px;top:0;width:32px;height:32px;z-index:3}
.lb-faces .f:nth-child(4){left:8px;top:52px;width:30px;height:30px;z-index:2}
.lb-faces .more{position:absolute;left:74px;top:60px;width:30px;height:30px;z-index:6;border-radius:50%;background:#2C3360;color:#B9C0E6;font-size:11.5px;font-weight:600;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 2.5px #20264A}
#lbar.off .lb-faces,#lbar.paused .lb-faces{opacity:.6}
.lb-bot{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:8px;min-height:40px}
#lbar .lb-free{font-size:14px;color:var(--mute)}
#lbar .lb-chair{display:inline-flex!important;margin-left:auto;height:40px;min-width:104px;justify-content:center;padding:0 22px;border:0;border-radius:10px;background:var(--teal,#17C3C8);color:#0E1430;font-size:15px;font-weight:600}
#lbar.off .lb-chair{display:none!important}
@media (max-width:900px) and (min-width:761px){body.lis #lproto{bottom:246px}}
@media (max-width:760px){#lbar{left:12px;right:12px;bottom:12px;width:auto;padding:14px 16px}body.lis #lproto{bottom:236px}}
@media (prefers-reduced-motion:reduce){#lbar .lb-eq i{animation:none;transform:none}}
</style>'''
for rel in FILES:
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p): continue
    s = open(p, encoding='utf-8').read()
    if 'tc-globe-direct' in s: print('already patched', rel); continue
    for old, new in R:
        assert s.count(old) == 1, (rel, old[:50], s.count(old))
        s = s.replace(old, new)
    i = s.find('<div id="lbar"'); j = s.find('<div id="lgate"'); assert 0 < i < j, rel
    s = s[:i] + CSS + '\n' + BAR + s[j:]
    open(p, 'w', encoding='utf-8').write(s); print('patched', rel)
