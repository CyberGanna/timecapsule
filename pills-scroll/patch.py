"""Filter pills in ONE row that scrolls sideways (Gabriele 2026-11-28, thread "Make topic pills scroll in one row").
Same behaviour on every page with filter pills: Conversations, My conversations, My universe, Tables I hosted,
People, Search, Notifications. No visible scrollbar; a soft fade appears only on the side that has more pills;
mouse wheel and click-drag scroll the row on desktop; the selected pill (aria-pressed="true") is kept in view.
Replaces the wrapping topic chips on Conversations (library/patch_disc_chips.py, patch_disc_sort.py).
Idempotent. Re-run LAST after rebuilding or re-patching any of these pages."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = {  # page: selector of its filter row
    "help/live-pages/discussions.html": "#pills",
    "help/live-pages/myconversations.html": "#dpills",
    "help/live-pages/myuniverse.html": "#rpills",
    "help/live-pages/hosttables.html": "#tp",
    "help/live-pages/people.html": "#pills",
    "help/live-pages/search.html": "#pills",
    "help/live-pages/notifications.html": "#filters",
}
CSS = """<style id="tc-pillscroll">
SEL.tc-ps{display:flex;flex-wrap:nowrap!important;overflow-x:auto!important;overflow-y:hidden!important;scrollbar-width:none;-ms-overflow-style:none;overscroll-behavior-x:contain;
-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 var(--tc-fl,0px),#000 calc(100% - var(--tc-fr,0px)),transparent 100%)!important;
mask-image:linear-gradient(90deg,transparent 0,#000 var(--tc-fl,0px),#000 calc(100% - var(--tc-fr,0px)),transparent 100%)!important}
SEL.tc-ps::-webkit-scrollbar{display:none;width:0;height:0}
SEL.tc-ps>*{flex:0 0 auto}
.tc-ps.tc-drag,.tc-ps.tc-drag>*{cursor:grabbing!important;user-select:none}
SEL.tc-ps.tc-conv{flex:1 1 100%!important;min-width:0}
@media (max-width:640px){SEL.tc-ps.tc-conv{margin:0 -20px!important;padding:2px 20px!important}}
</style>"""
JS = """<script id="tc-pillscroll-js">(function(){
var SEL=%s,F=36;
function setup(el){if(!el||el.__tcps)return;el.__tcps=1;el.classList.add('tc-ps');if(el.closest('.dp .tools'))el.classList.add('tc-conv');
 function fade(){var max=el.scrollWidth-el.clientWidth;el.style.setProperty('--tc-fl',el.scrollLeft>2?F+'px':'0px');el.style.setProperty('--tc-fr',el.scrollLeft<max-2?F+'px':'0px');}
 function show(b,smooth){if(!b||el.scrollWidth<=el.clientWidth)return;var l=b.offsetLeft-el.offsetLeft,r=l+b.offsetWidth,pad=F+8,t=null;
  if(b.getBoundingClientRect().left<el.getBoundingClientRect().left+pad)t=l-pad;else if(b.getBoundingClientRect().right>el.getBoundingClientRect().right-pad)t=r-el.clientWidth+pad;
  if(t!==null)el.scrollTo({left:Math.max(0,t),behavior:smooth?'smooth':'auto'});}
 function sel(){return el.querySelector('[aria-pressed="true"]');}
 el.addEventListener('scroll',fade,{passive:true});window.addEventListener('resize',function(){fade();show(sel());});
 el.addEventListener('wheel',function(e){if(Math.abs(e.deltaX)>Math.abs(e.deltaY))return;var max=el.scrollWidth-el.clientWidth;if(max<=0)return;
  if((e.deltaY<0&&el.scrollLeft<=0)||(e.deltaY>0&&el.scrollLeft>=max-1))return;e.preventDefault();el.scrollLeft+=e.deltaY;},{passive:false});
 var x0=null,s0=0,moved=false;
 el.addEventListener('pointerdown',function(e){if(e.pointerType!=='mouse'||e.button!==0||el.scrollWidth<=el.clientWidth)return;x0=e.clientX;s0=el.scrollLeft;moved=false;});
 window.addEventListener('pointermove',function(e){if(x0===null)return;var d=e.clientX-x0;if(!moved&&Math.abs(d)>5){moved=true;el.classList.add('tc-drag');}if(moved)el.scrollLeft=s0-d;});
 window.addEventListener('pointerup',function(){if(x0===null)return;x0=null;el.classList.remove('tc-drag');if(moved)setTimeout(function(){moved=false;},0);});
 el.addEventListener('click',function(e){if(moved){e.stopPropagation();e.preventDefault();moved=false;}},true);
 new MutationObserver(function(m){fade();if(m.some(function(r){return r.type==='childList'||(r.attributeName==='aria-pressed'&&r.target.getAttribute('aria-pressed')==='true');}))show(sel(),true);})
  .observe(el,{childList:true,subtree:true,attributes:true,attributeFilter:['aria-pressed']});
 fade();show(sel());}
function go(){setup(document.querySelector(SEL));}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();window.addEventListener('load',function(){go();var el=document.querySelector(SEL);if(el)el.dispatchEvent(new Event('scroll'));});
})();</script>"""
for rel, sel in PAGES.items():
    p = os.path.join(ROOT, rel); s = open(p, encoding="utf8").read()
    s = re.sub(r'<style id="tc-pillscroll">.*?</style>|<script id="tc-pillscroll-js">.*?</script>', "", s, flags=re.S)
    i = s.rfind("</body>")
    s = s[:i] + CSS.replace('SEL', sel) + JS % ('"%s"' % sel) + s[i:]
    open(p, "w", encoding="utf8").write(s); print(rel)
