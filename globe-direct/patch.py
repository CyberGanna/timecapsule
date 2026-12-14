#!/usr/bin/env python3
"""Globe (World + landing hero): a click on a dot starts listening straight away, no card first,
and the listening player looks like the live cards of the phone Tables page (Gabriele 2026-12-13:
"I would skip the popup when I click. I would open directly the floater. Maybe add the avatars" /
"Maybe make it similar to the new list view on mobile cards").
Then "too big. Make it smaller. longer": the player is ONE LOW, WIDE STRIP in the card look
(#20264A, 16px corners, one shadow, no border): faces in a row on the left (host largest, "+N",
green ring on the speaker), LIVE + sound bars + who is speaking (+ free minutes when signed out)
over the question, the teal "Join on video" button, Pause and Close.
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
  'function setWho(n){{const fs=[...bar.querySelectorAll(".lb-faces .f")];if(n&&fs.length&&!fs.some(s=>s.dataset.n===n)){const vis=fs.filter(x=>x.offsetParent),l=vis[vis.length-1]||fs[fs.length-1];l.dataset.n=n;l.innerHTML=face(n)}fs.forEach(s=>s.classList.toggle("sp",!!n&&s.dataset.n===n))}const w=bar.querySelector(".lb-who");'),
]
BAR = '''<div id="lbar" hidden role="region" aria-label="Listening to a live table">
  <span class="lb-faces" aria-hidden="true"></span>
  <div class="lb-tx">
    <div class="lb-s" aria-live="polite"><b class="lb-live" data-noi18n>LIVE</b><span class="lb-eq" aria-hidden="true"><i></i><i></i><i></i><i></i></span><span class="lb-who">Listening</span><span class="lb-free" hidden> · <span>Free listen</span> <span class="lb-left mono">5:00</span></span></div>
    <button class="lb-t" type="button" title="Show this table"><i></i><span></span></button>
    <div class="lb-meta" hidden></div>
  </div>
  <a class="lb-chair" href="#" target="_top">Join on video</a>
  <button class="ic pp" type="button" aria-label="Pause"></button>
  <button class="ic lb-x" type="button" aria-label="Stop listening"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
</div>

'''
CSS = '''<style id="tc-globe-direct-css">
/* low, wide strip in the look of the live cards (Gabriele: "too big. Make it smaller. longer") */
#lbar{width:min(720px,calc(100vw - 24px));display:flex;align-items:center;gap:12px;padding:10px 8px 10px 14px;border:0;border-radius:16px;background:#20264A;backdrop-filter:none;box-shadow:0 14px 28px rgba(4,6,20,.5)}
#lbar[hidden]{display:none}
.lb-faces{flex:none;display:flex;align-items:center;pointer-events:none}
.lb-faces .f{width:32px;height:32px;border-radius:50%;overflow:hidden;margin-left:-9px;box-shadow:0 0 0 2.5px #20264A;transition:box-shadow .5s ease;position:relative}
.lb-faces .f:nth-child(1){margin-left:0;width:40px;height:40px;z-index:5}
.lb-faces .f:nth-child(2){z-index:4}.lb-faces .f:nth-child(3){z-index:3}.lb-faces .f:nth-child(4){z-index:2}
#lbar .lb-faces .f svg{width:100%;height:100%;display:block;stroke:none;fill:initial}
.lb-faces .f.sp{z-index:6;box-shadow:0 0 0 2.5px #20264A,0 0 0 4.5px #3DDC84,0 0 12px 2px rgba(61,220,132,.35)}
.lb-faces .more{margin-left:-9px;width:32px;height:32px;border-radius:50%;background:#2C3360;color:#B9C0E6;font-size:11.5px;font-weight:600;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 2.5px #20264A;position:relative;z-index:1}
#lbar.off .lb-faces,#lbar.paused .lb-faces{opacity:.6}
.lb-faces .more{z-index:7}
@media (max-width:1640px){body.lis .lp-down{opacity:0;pointer-events:none}}
#lbar .lb-tx{flex:1;min-width:0;display:grid;gap:3px}
#lbar .lb-s{display:flex;align-items:center;gap:6px;font-size:12.5px;color:var(--soft);white-space:nowrap;overflow:hidden}
.lb-live{flex:none;font-weight:700;letter-spacing:.04em;color:var(--live,#3DDC84)}
#lbar.paused .lb-live,#lbar.off .lb-live{color:var(--mute)}
#lbar .lb-eq{flex:none;width:14px;height:12px}
#lbar .lb-who{overflow:hidden;text-overflow:ellipsis}
#lbar .lb-free{flex:none;color:var(--mute)}
#lbar .lb-t{font-size:15.5px;line-height:1.25;font-weight:600;cursor:pointer}
#lbar .lb-t i{display:none}
#lbar .lb-chair{display:inline-flex!important;flex:none;height:36px;padding:0 16px;border:0;border-radius:10px;background:var(--teal,#17C3C8);color:#0E1430;font-size:14px;font-weight:600}
#lbar.off .lb-chair{display:none!important}
#lbar button.ic{width:32px;height:32px}
#lbar .pp{margin-left:-4px}#lbar .lb-x{margin-left:-10px}
@media (max-width:760px){
  #lbar{left:12px;right:12px;bottom:12px;width:auto;gap:10px;padding:10px 8px 10px 12px}
  .lb-faces .f:nth-child(n+4),.lb-faces .more{display:none}
  .lb-faces .f{width:28px;height:28px}.lb-faces .f:nth-child(1){width:34px;height:34px}
  #lbar .lb-free>span:first-child{display:none}
  #lbar .lb-chair{height:34px;padding:0 12px;font-size:13px}
}
@media (max-width:560px){
  #lbar{flex-wrap:wrap;row-gap:8px;padding:10px 8px 10px 12px}
  #lbar .lb-tx{order:1}#lbar .pp{order:2}#lbar .lb-x{order:3}.lb-faces{order:0}
  #lbar .lb-chair{order:4;flex:1 0 100%;justify-content:center;height:36px;font-size:14px;margin-right:4px}
  body.lis #lproto{bottom:128px}
}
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
