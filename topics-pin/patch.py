"""Tables page on phones: the topic menu stands apart from the row of days (Gabriele 2026-12-26, with
a picture of "... This week  My tables  All topics": "How can we differentiate the topics from the
regular titles?").
- The days (All, Live now, Today, ... My tables) keep sliding sideways, on the left.
- "All topics" no longer slides with them: it is pinned at the right end, after a thin upright line,
  with its small arrow right next to the word. A long topic name is cut with "…" so the days keep room.
- No teal line under it after a topic is chosen ("I don't think we need the teal underline once we
  selected"); the chosen topic simply turns white.
- Not a round pill: round pills show a table's topic (controls rule).
Phones only (<=640px); desktop unchanged. Idempotent, marker tc-topicpin.
ORDER after a rebuild of help/live-pages/agenda.html: after tables-phone-v2/, pills-scroll/,
controls-rule/ and calm-rows/; before lang-dormant/ and fouc/.
  python3 topics-pin/patch.py
"""
import os, re
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'help', 'live-pages', 'agenda.html')
CSS = """@media (max-width:640px){
html body.tp2 .nav .navrow{display:flex!important;flex-wrap:nowrap!important;align-items:center;overflow:visible!important;padding:0 0 0 20px!important;-webkit-mask:none!important;mask:none!important}
html body.tp2 .nav .navrow > .days{flex:1 1 auto!important;min-width:0!important;width:auto!important;overflow-x:auto!important;overflow-y:hidden!important;scrollbar-width:none;-webkit-overflow-scrolling:touch;padding:0 26px 0 0!important;
  -webkit-mask:linear-gradient(to right,#000 calc(100% - 28px),transparent)!important;mask:linear-gradient(to right,#000 calc(100% - 28px),transparent)!important}
html body.tp2 .nav .navrow > .days::-webkit-scrollbar{display:none}
html body.tp2 .nav .navrow > .days > .day{flex:none}
html body.tp2 .nav .navrow > .sels{flex:none!important;display:flex!important;align-items:center;margin:0!important;padding:0 16px 0 14px!important;gap:0!important;position:relative;border-left:0!important}
html body.tp2 .nav .navrow > .sels:before{content:"";position:absolute;left:0;top:50%;height:20px;margin-top:-10px;width:1px;background:rgba(255,255,255,.22)}
html body.tp2 .nav .navrow > .sels select.tc-qm{max-width:34vw!important;padding-right:18px!important;text-overflow:ellipsis}
html body.tp2 .nav .navrow > .sels select.tc-qm.on{color:#fff!important}
html body.tp2 .nav .navrow > .sels select,html body.tp2 .nav .navrow > .sels select:focus,html body.tp2 .nav .navrow > .sels select:focus-visible{box-shadow:none!important;outline:0!important}
}"""
JS = r"""(function(){var d=document.getElementById('days');if(!d||d.__pin)return;d.__pin=1;
function see(){if(!matchMedia('(max-width:640px)').matches)return;var b=d.querySelector('.day[aria-pressed="true"]');if(!b)return;
 var r=b.getBoundingClientRect(),q=d.getBoundingClientRect();if(r.left<q.left+4||r.right>q.right-30)d.scrollLeft+=r.left-q.left-(q.width-r.width)/2}
/* the menu is as wide as its chosen word, so the arrow sits right next to it */
var t=document.getElementById('topic'),cv=document.createElement('canvas').getContext('2d');
function fit(){if(!t)return;if(!matchMedia('(max-width:640px)').matches){t.style.removeProperty('width');if(t.__w){t.style.width=t.__w;t.__w=''}return}
 var cs=getComputedStyle(t),o=t.options[t.selectedIndex];cv.font=cs.fontStyle+' '+cs.fontWeight+' '+cs.fontSize+' '+cs.fontFamily;
 if(!t.__w)t.__w=t.style.width;t.style.setProperty('width',Math.ceil(cv.measureText(o?o.textContent:'').width)+22+'px','important')}
if(t){t.addEventListener('change',function(){setTimeout(fit,0)});addEventListener('resize',fit);addEventListener('load',fit);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);setTimeout(fit,0);setTimeout(fit,400)}
d.addEventListener('click',function(){setTimeout(see,60)});new MutationObserver(function(){setTimeout(see,0)}).observe(d,{childList:true});setTimeout(see,300)})();"""
s = open(P, encoding='utf-8').read()
s = re.sub(r'<!--tc-topicpin-->.*?<!--/tc-topicpin-->\n?', '', s, flags=re.S)
i = s.rindex('</body>')
s = s[:i] + '<!--tc-topicpin--><style id="tc-topicpin">' + CSS + '</style><script>' + JS + '</script><!--/tc-topicpin-->\n' + s[i:]
open(P, 'w', encoding='utf-8').write(s); print('patched agenda')
