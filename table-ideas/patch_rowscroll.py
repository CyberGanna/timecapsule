# "Tables people are asking for" row (Gabriele 2026-11-29): no visible scrollbar; soft edge fade on the side
# that has more cards (same as pills-scroll); small arrow buttons at the edges on desktop (mouse) only,
# shown only when there is more that way; phone stays swipe-only. Cards in the row are equal height,
# with their buttons at the bottom. Idempotent; re-run after table-ideas/patch.py.
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
A, B = "<!--tc-ideas-rowscroll-->", "<!--/tc-ideas-rowscroll-->"
BLOCK = r"""<style>
#tc-ideas{position:relative}
#tc-ideas .tci-row{align-items:stretch;padding-bottom:2px;scrollbar-width:none;-ms-overflow-style:none;
-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 var(--tc-fl,0px),#000 calc(100% - var(--tc-fr,0px)),transparent 100%);
mask-image:linear-gradient(90deg,transparent 0,#000 var(--tc-fl,0px),#000 calc(100% - var(--tc-fr,0px)),transparent 100%)}
#tc-ideas .tci-row::-webkit-scrollbar{display:none;width:0;height:0}
@media (hover:none),(max-width:640px){#tc-ideas .tci-row{-webkit-mask-image:none;mask-image:none;scroll-snap-type:x mandatory;scroll-padding-left:2px}#tc-ideas .tci-c{scroll-snap-stop:always}}
#tc-ideas .tci-c>.tci-act:last-child,#tc-ideas .tci-c>:last-child:not(:first-child){margin-top:auto}
.tci-arr{display:none}
@media (hover:hover) and (pointer:fine){
.tci-arr{position:absolute;z-index:3;width:34px;height:34px;margin-top:-17px;border-radius:50%;display:grid;place-items:center;padding:0;cursor:pointer;
background:var(--surface,#232A55);border:1px solid var(--line,#3A4175);color:var(--text,#EEF1FF);box-shadow:0 4px 14px rgba(5,8,25,.45);transition:opacity .15s}
.tci-arr:hover,.tci-arr:focus-visible{border-color:rgba(238,241,255,.4);outline:none}
.tci-arr[hidden]{display:none!important}
.tci-arr svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.tci-arr.l{left:-12px}.tci-arr.r{right:-12px}}
</style>
<script>(function(){
var F=28;
function setup(sec){var row=sec&&sec.querySelector(".tci-row");if(!row||row.__tcr)return;row.__tcr=1;
 var mk=function(d){var b=document.createElement("button");b.type="button";b.className="tci-arr "+d;b.hidden=true;b.setAttribute("aria-label",d==="l"?"Previous":"Next");
  b.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="'+(d==="l"?"M15 5l-7 7 7 7":"M9 5l7 7-7 7")+'"/></svg>';
  b.addEventListener("click",function(e){e.stopPropagation();row.scrollBy({left:(d==="l"?-1:1)*Math.max(200,row.clientWidth*.8),behavior:"smooth"})});sec.appendChild(b);return b};
 sec.querySelectorAll(".tci-arr").forEach(function(x){x.remove()});
 var L=mk("l"),R=mk("r");
 function upd(){var max=row.scrollWidth-row.clientWidth,a=row.scrollLeft>2,z=row.scrollLeft<max-2;
  row.style.setProperty("--tc-fl",a?F+"px":"0px");row.style.setProperty("--tc-fr",z?F+"px":"0px");
  L.hidden=!a;R.hidden=!z;var top=row.offsetTop+row.offsetHeight/2+"px";L.style.top=top;R.style.top=top}
 row.addEventListener("scroll",upd,{passive:true});window.addEventListener("resize",upd);upd();setTimeout(upd,0);setTimeout(upd,300)}
function go(){setup(document.getElementById("tc-ideas"))}
new MutationObserver(go).observe(document.documentElement,{childList:true,subtree:true});
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go();window.addEventListener("load",go);
})();</script>"""
for rel in ["help/live-pages/agenda.html", "help/live-pages/create.html"]:
    f = root / rel; s = f.read_text()
    if "tcIdeasHTML" not in s: continue
    if A in s:
        e = s.index(B) + len(B)
        if s[e:e+1] == "\n": e += 1
        s = s[:s.index(A)] + s[e:]
    i = s.rindex("</body>"); s = s[:i] + A + BLOCK + B + "\n" + s[i:]
    f.write_text(s); print("patched", rel)
