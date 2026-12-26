#!/usr/bin/env python3
"""Globe (World + landing hero): a click on a dot starts listening straight away, no card first, and
THE HEADLINE BECOMES THE TABLE (Gabriele 2026-12-13, option C of globe-direct/ideas/, after he
rejected a tall card ("too big") and a low strip ("doesn't work")).
While listening, "The world, talking" and its line give way, in the same place, to:
  LIVE + sound bars + who is speaking (+ free minutes when signed out)
  the question, large (three sizes by length, at most three lines, then "...")
  topic and host
  faces in a row (host first, "+N"; they do NOT move, only the green ring moves to the speaker;
  a speaker who is not shown takes the last place)
  teal "Join on video" + outlined "Stop listening"
Nothing floats and there is no X. Ways to stop: "Stop listening", Esc, a mouse click on an empty
part of the globe (not on touch, where taps miss too easily), or a click on another dot (moves on).
On the landing, once the hero is scrolled away, a small pill at the bottom right keeps the question
and a stop button in reach.
The old details card still opens for a table that cannot be listened to, for a signed-out visitor
whose free minutes are over, and from the question.
Re-run after rebuilding World or the landing (after listen-voice/, globe-join/). Idempotent."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['world/timecapsule-world.html', 'landing/world-base.html', 'landing/timecapsule-landing.html',
         'landing/timecapsule-landing-artifact.html']
R = [
 # 1. click on a dot = listen; mouse click on empty globe = stop
 ('  if(!best){card.hidden=true;return}\n  showCard(best,x,y);\n}',
  '  if(!best){/*tc-globe-direct*/if(!touch&&card.hidden&&typeof LIS!=="undefined"&&LIS.T&&!bar.classList.contains("off"))lisStop();card.hidden=true;return}\n  if(typeof LIS!=="undefined"&&best.lis&&!(SO&&freeUsed&&LIS.left<=0)){card.hidden=true;if(LIS.T!==best)lisStart(best);else if(!LIS.on)lisPause();return}\n  showCard(best,x,y);\n}'),
 # 2. question size, faces, topic and host
 ('  bar.querySelector(".lb-t span").textContent=T.t;\n',
  '  bar.querySelector(".lb-t span").textContent=T.t;\n'
  '  {const lf=bar.querySelector(".lb-faces");if(lf&&lf.dataset.t!==T.t){lf.dataset.t=T.t;bar.dataset.sz=T.t.length<=30?"l":T.t.length<=60?"m":"s";lf.innerHTML=T.p.slice(0,5).map(([n])=>`<span class="f" data-n="${n}">${face(n)}</span>`).join("")+(T.p.length>5?`<span class="more">+${T.p.length-5}</span>`:"");'
  'bar.querySelector(".lb-meta").innerHTML=`<i></i><span>${T.th}</span><span> · </span><span>with</span> <b data-noi18n>${T.p[0][0]}</b>`;const mt=document.querySelector("#lmini .t");if(mt)mt.textContent=T.t}}\n'),
 ('function setWho(n){const w=bar.querySelector(".lb-who");',
  'function setWho(n){{const fs=[...bar.querySelectorAll(".lb-faces .f")];if(n&&fs.length&&!fs.some(s=>s.dataset.n===n)){const vis=fs.filter(x=>x.offsetParent),l=vis[vis.length-1]||fs[fs.length-1];l.dataset.n=n;l.innerHTML=face(n)}fs.forEach(s=>s.classList.toggle("sp",!!n&&s.dataset.n===n))}const w=bar.querySelector(".lb-who");'),
]
BAR = '''<div id="lbar" hidden role="region" aria-label="Listening to a live table">
  <div class="lb-s" aria-live="polite"><b class="lb-live" data-noi18n>LIVE</b><span class="lb-eq" aria-hidden="true"><i></i><i></i><i></i><i></i></span><span class="lb-who">Listening</span><span class="lb-free" hidden> · <span>Free listen</span> <span class="lb-left mono">5:00</span></span></div>
  <button class="lb-t" type="button" title="Show this table"><i></i><span></span></button>
  <div class="lb-meta"></div>
  <span class="lb-faces" aria-hidden="true"></span>
  <div class="lb-btns"><a class="lb-chair" href="#" target="_top">Join on video</a><button class="lb-x" type="button">Stop listening</button><button class="ic pp" type="button" aria-label="Pause"></button></div>
</div>
<div id="lmini" role="region" aria-label="Listening to a live table"><span class="lb-eq" aria-hidden="true"><i></i><i></i><i></i><i></i></span><button class="t" type="button"></button><button class="x" type="button" aria-label="Stop listening"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>
<script id="tc-globe-direct-js">(function(){
  var mini=document.getElementById("lmini");
  function far(){document.body.classList.toggle("lis-far",window.scrollY>window.innerHeight*.55)}
  window.addEventListener("scroll",far,{passive:true});far();
  mini.addEventListener("click",function(e){if(e.target.closest(".x")){if(typeof lisStop==="function")lisStop()}else if(e.target.closest(".t"))window.scrollTo({top:0,behavior:"smooth"})});
  document.addEventListener("keydown",function(e){if(e.key!=="Escape"||typeof LIS==="undefined"||!LIS.T)return;var c=document.getElementById("card"),g=document.getElementById("lgate");if((c&&!c.hidden)||(g&&!g.hidden))return;if(document.querySelector("#tch [data-tchp]:not([hidden])"))return;lisStop()});
})();</script>

'''
CSS = '''<style id="tc-globe-direct-css">
/* the headline becomes the table you listen to */
body.lis .hud{visibility:hidden}
#lbar{position:fixed;z-index:5;left:40px;right:auto;top:clamp(88px,11vh,124px);bottom:auto;width:min(520px,calc(100vw - 80px));display:block;padding:0;border:0;border-radius:0;background:none;backdrop-filter:none;box-shadow:none;animation:tclbin .35s ease-out}
#lbar[hidden]{display:none}
@keyframes tclbin{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
#lbar .lb-s{display:flex;align-items:center;gap:8px;font-size:14px;color:#D5DAF5;white-space:nowrap;overflow:hidden}
#lbar .lb-s .lb-live{flex:none;font-size:13px;font-weight:700;letter-spacing:.04em;color:var(--live,#3DDC84)}
#lbar.paused .lb-s .lb-live,#lbar.off .lb-s .lb-live{color:var(--mute)}
#lbar .lb-eq,#lmini .lb-eq{flex:none;width:16px;height:13px}
#lbar .lb-who b{color:#fff;font-weight:600}
#lbar .lb-free{color:var(--mute)}
#lbar .lb-t{display:block;width:100%;margin:14px 0 0;padding:0;border:0;background:none;text-align:left;color:var(--fg);cursor:pointer;font-weight:300;letter-spacing:-.02em;line-height:1.12;font-size:clamp(34px,calc(3vw + 6px),48px);text-shadow:0 2px 18px #060818}
#lbar[data-sz=m] .lb-t{font-size:clamp(28px,calc(2vw + 8px),36px);line-height:1.16}
#lbar[data-sz=s] .lb-t{font-size:clamp(24px,calc(1.4vw + 8px),29px);line-height:1.2;letter-spacing:-.01em}
#lbar .lb-t i{display:none}
#lbar .lb-t span{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:3;overflow:hidden;white-space:normal;text-wrap:balance}
#lbar .lb-t:hover span{text-decoration:none}
.lb-meta{margin-top:14px;font-size:16px;line-height:1.45;color:#D5DAF5;text-shadow:0 1px 10px #060818}
.lb-meta i{display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--c);margin-right:8px;vertical-align:1px}
.lb-meta b{font-weight:500;color:#fff}
.lb-faces{display:flex;align-items:center;margin-top:18px;pointer-events:none}
.lb-faces .f{width:36px;height:36px;border-radius:50%;overflow:hidden;margin-left:-9px;box-shadow:0 0 0 2.5px #060818;transition:box-shadow .5s ease;position:relative}
.lb-faces .f:first-child{margin-left:0}
#lbar .lb-faces .f svg{width:100%;height:100%;display:block;stroke:none;fill:initial}
.lb-faces .f.sp{z-index:3;box-shadow:0 0 0 2.5px #060818,0 0 0 4.5px #3DDC84,0 0 14px 3px rgba(61,220,132,.35)}
.lb-faces .more{margin-left:10px;font-size:13.5px;color:var(--mute)}
#lbar.off .lb-faces,#lbar.paused .lb-faces{opacity:.6}
.lb-btns{display:flex;align-items:center;gap:10px;margin-top:22px}
#lbar .lb-chair{display:inline-flex!important;flex:none;align-items:center;justify-content:center;height:40px;padding:0 20px;border:0;border-radius:10px;background:var(--teal,#17C3C8);color:#0E1430;font-size:15px;font-weight:600;white-space:nowrap;text-decoration:none}
#lbar.off .lb-chair{display:none!important}
#lbar .lb-x{height:40px;padding:0 16px;border-radius:10px;border:1px solid rgba(255,255,255,.28);background:rgba(6,8,24,.35);color:var(--fg);font:inherit;font-size:15px;font-weight:500;white-space:nowrap;cursor:pointer}
#lbar .lb-x:hover{background:rgba(255,255,255,.08)}
#lbar .pp{display:none!important}
/* small pill once the hero is scrolled away (landing) */
#lmini{display:none;position:fixed;z-index:9;right:24px;bottom:24px;max-width:min(360px,calc(100vw - 24px));align-items:center;gap:10px;padding:8px 8px 8px 14px;border-radius:14px;background:#20264A;box-shadow:0 14px 28px rgba(4,6,20,.5)}
body.lis.lis-far #lmini{display:flex}
#lmini .lb-eq{display:flex;align-items:flex-end;gap:2px}
#lmini .t{flex:1;min-width:0;border:0;background:none;padding:0;color:var(--fg);font:inherit;font-size:13.5px;font-weight:600;text-align:left;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;cursor:pointer}
#lmini .x{flex:none;width:32px;height:32px;display:grid;place-items:center;border:0;border-radius:10px;background:none;color:var(--soft);padding:0;cursor:pointer}
#lmini .x:hover{background:rgba(255,255,255,.07)}
#lmini svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round}
@media (max-width:760px){
  #lbar{left:20px;right:20px;top:78px;bottom:auto;width:auto;padding:0;gap:0}
  #lbar .lb-s{font-size:13px}
  #lbar .lb-t{margin-top:10px;font-size:30px}
  #lbar[data-sz=m] .lb-t{font-size:25px}
  #lbar[data-sz=s] .lb-t{font-size:21px}
  .lb-meta{margin-top:10px;font-size:15px}
  .lb-faces{margin-top:14px}.lb-faces .f{width:32px;height:32px}
  .lb-btns{margin-top:16px}
  #lbar .lb-chair,#lbar .lb-x{height:40px;font-size:15px;padding:0 16px}
  body.lis #lproto{bottom:24px}
  #lmini{right:12px;bottom:12px}
}
@media (prefers-reduced-motion:reduce){#lbar{animation:none}}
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
