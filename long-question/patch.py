"""Long questions in the phone Tables rows (Gabriele 2026-12-27: "How do we handle a situation where the
description of the table is very long in terms of preview? We can put ... but shall we do an animation
where you can actually read the whole thing?").
No preview shows a description; the only text that is cut is the QUESTION, in the phone list rows of the
Tables page (two lines, then "…"). No moving text. Instead:
- a question that does not fit keeps its two lines, ends in a soft fade and a small teal arrow pointing down
  (Gabriele 2026-12-27, after trying the words "more" / "less": "Can we have an arrow instead?");
- the arrow lets the row grow gently to show the whole question, the rows below slide down; it then points
  up and closes it;
- the cut second line never runs further right than the top line: the fade and arrow end where the top line
  ends (Gabriele 2026-12-27: "Can you avoid to go past the top line?", then a close-up: "Align it with the t
  in this case", the last letter of the top line), at most 40% short;
- tapping the arrow never opens the table (the rest of the row still does);
- an opened question stays open when the list is redrawn (filters, countdown).
Phones only (max-width 640px, body.tp2). Questions that fit are untouched.
Cards (desktop and tablet): a question may take FOUR lines instead of three, so a 90-character question is
shown whole and never ends in "…" (Gabriele 2026-12-27 "Ok" to "let the card show a fourth line"; no arrow
there). Phone live cards already show the whole question. IT/ES words included (dormant).
Page: help/live-pages/agenda.html (like calm-rows/). Idempotent (style id tc-longq).
ORDER after a rebuild: after tables-phone-v2/ and calm-rows/; before lang-dormant/ and fouc/.
  python3 long-question/patch.py
"""
import os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
BG = '#20264A'   # the list background on phones (calm-rows/)
H = 'body.tp2 main#main .agenda .ev h3'
CSS = f"""
{H}.lq-cut{{position:relative}}
{H} .lq-more{{all:unset;display:none;box-sizing:border-box;color:#17C3C8;font-family:inherit;font-size:14px;font-weight:500;line-height:20.9px;height:20.9px;cursor:pointer;-webkit-tap-highlight-color:transparent}}
{H} .lq-more:focus-visible{{outline:2px solid #17C3C8;outline-offset:2px;border-radius:3px}}
{H} .lq-more svg{{display:block;width:16px;height:16px;margin-top:3px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;transition:transform .24s ease}}
{H}.lq-cut .lq-more{{display:block;position:absolute;right:0;bottom:0;padding-left:34px;background:linear-gradient(90deg,rgba(32,38,74,0),{BG} 30px)}}
{H}.lq-cut .lq-more:after{{content:"";position:absolute;left:14px;right:-10px;top:-10px;bottom:-12px}}
{H}.lq-open,{H}.lq-closing{{display:block!important;-webkit-line-clamp:unset!important;overflow:hidden}}
{H}.lq-open .lq-more{{display:inline-block;vertical-align:top;position:relative;padding-left:0;padding-right:0!important;margin-left:6px;background:none}}
{H}.lq-open .lq-more svg{{transform:rotate(180deg)}}
{H}.lq-open .lq-more:after{{left:-10px}}
{H}.lq-closing .lq-more{{display:none}}
{H}.lq-anim{{transition:height .24s ease}}
@media (prefers-reduced-motion:reduce){{{H}.lq-anim{{transition:none}}}}
"""
CARDS = 'html body main .live .tbl h3,html body .tbl .tb h3{-webkit-line-clamp:4!important}'
JS = r"""(function(){
var OPEN={},ARROW='<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 6l4.5 4.5L12.5 6"/></svg>',A={en:["Show the whole question","Show less"],it:["Mostra tutta la domanda","Mostra meno"],es:["Mostrar toda la pregunta","Mostrar menos"]},busy=0,mq=window.matchMedia("(max-width:640px)");
function lang(){var l=(window.TCI18N&&TCI18N.lang)||"en";return A[l]?l:"en"}
function key(h){var a=h.querySelector("a");return(a||h).textContent.replace(/\s+/g," ").trim()}
function label(h,open){var b=h.querySelector(".lq-more"),l=lang();if(!b.firstChild)b.innerHTML=ARROW;
 b.setAttribute("aria-expanded",open?"true":"false");
 var pad="";if(!open&&h.classList.contains("lq-cut")){var a=h.querySelector("a"),rs=a&&a.getClientRects();
  if(rs&&rs.length){var off=Math.round(Math.min(h.getBoundingClientRect().right-rs[0].right,h.clientWidth*.4))-3;if(off>0)pad=off+"px"}}
 if(b.style.paddingRight!==pad)b.style.paddingRight=pad;b.setAttribute("aria-label",A[l][open?1:0])}
function mark(){if(!document.body||!document.body.classList.contains("tp2"))return;
 var hs=document.querySelectorAll("main#main .agenda .ev h3");
 for(var i=0;i<hs.length;i++){var h=hs[i];if(h.classList.contains("lq-anim"))continue;
  if(!mq.matches){if(h.classList.contains("lq-cut")||h.classList.contains("lq-open")){h.classList.remove("lq-cut","lq-open")}continue}
  var b=h.querySelector(".lq-more");
  if(!b){b=document.createElement("button");b.type="button";b.className="lq-more";b.setAttribute("data-noi18n","");h.appendChild(b)}
  var open=!!OPEN[key(h)];
  if(open){if(!h.classList.contains("lq-open"))h.classList.add("lq-cut","lq-open")}
  else{if(h.classList.contains("lq-open"))h.classList.remove("lq-open");
   var cut=h.scrollHeight>h.clientHeight+1;if(cut!==h.classList.contains("lq-cut"))h.classList.toggle("lq-cut",cut)}
  label(h,open)}}
function later(){if(busy)return;busy=1;(window.requestAnimationFrame||setTimeout)(function(){busy=0;mark()})}
function toggle(h){var k=key(h),open=!OPEN[k],from=h.offsetHeight,to;
 if(open){OPEN[k]=1;h.classList.add("lq-open");label(h,true);to=h.scrollHeight}
 else{delete OPEN[k];h.classList.remove("lq-open");to=h.offsetHeight;h.classList.add("lq-closing")}
 function end(){h.removeEventListener("transitionend",end);clearTimeout(tm);h.classList.remove("lq-anim","lq-closing");h.style.height="";label(h,open)}
 var tm=setTimeout(end,400);
 if(from===to||(window.matchMedia&&matchMedia("(prefers-reduced-motion:reduce)").matches)){end();return}
 h.style.height=from+"px";h.classList.add("lq-anim");void h.offsetHeight;h.style.height=to+"px";h.addEventListener("transitionend",end)}
document.addEventListener("click",function(e){var b=e.target&&e.target.closest&&e.target.closest(".lq-more");if(!b)return;
 e.preventDefault();e.stopPropagation();toggle(b.parentNode)},true);
function start(){mark();var m=document.getElementById("main");
 if(m&&window.MutationObserver)new MutationObserver(later).observe(m,{childList:true,subtree:true});
 addEventListener("resize",later);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(later);setTimeout(mark,600);setTimeout(mark,2000)}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",start);else start()})();"""
PAGES = ['help/live-pages/agenda.html']   # like calm-rows/: the invite/pages copy has no calm rows
if __name__ == '__main__':
    for name in PAGES:
        P = os.path.join(ROOT, name)
        s = open(P, encoding='utf-8').read()
        s = re.sub(r'<style id="tc-longq">.*?</style><script id="tc-longq-js">.*?</script>', '', s, flags=re.S)
        i = s.find('<style id="tc-fouc"')
        if i < 0: i = s.rfind('</body>')
        assert i > 0
        block = '<style id="tc-longq">@media (max-width:640px){' + CSS + '}' + CARDS + '</style><script id="tc-longq-js">' + JS + '</script>'
        open(P, 'w', encoding='utf-8').write(s[:i] + block + s[i:]); print('patched', name)
