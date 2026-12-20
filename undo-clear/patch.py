#!/usr/bin/env python3
"""My universe: the "Removed · Undo" note is easier to see (Gabriele, 2026-12-20:
keep Undo, make it clearer; no "Are you sure?" pop-up). Removing stays one tap.
The note is bigger, names the book or film, Undo is a teal outlined button,
and it stays 10 seconds (was 5); it waits while the pointer or focus is on it.
"Book added" keeps its 5 seconds.

Idempotent. Run after the other My universe patches, before lang-dormant/ and fouc/."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["help/live-pages/myuniverse.html"]
SUBS = [
 ('undoTimer=setTimeout(()=>{$("undo").hidden=true;undoFn=null},5000)}',
  'undoTimer=setTimeout(()=>{$("undo").hidden=true;undoFn=null},fn?10000:5000)}/*tc-undoclear*/'),
 ('  toast("Removed",()=>{R[ti].b.splice(bi,0,it);save();renderRead()})});',
  '  toast("Removed",()=>{R[ti].b.splice(bi,0,it);save();renderRead()});window.tcUndoName(it.t)});'),
]
BLOCK = '''<style id="tc-undoclear-css">
.mu .undo{font-size:16px;padding:14px 14px 14px 22px;gap:18px;border-radius:16px;border:0;background:#2B3260;box-shadow:0 16px 40px rgba(0,0,0,.5);max-width:calc(100vw - 32px);box-sizing:border-box}
.mu .undo #undoT{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.mu .undo #undoT b{font-weight:600;margin-left:6px}
.mu .undo button{flex:none;font-size:16px;padding:9px 18px;border-radius:11px;border:1.5px solid var(--teal)}
.mu .undo button:hover{background:rgba(23,195,200,.14)}
.mu .undo button:focus-visible{outline:2px solid var(--fg);outline-offset:2px}
.mu .undo:not([hidden]){animation:tcundoin .22s ease}
@keyframes tcundoin{from{opacity:0;transform:translate(-50%,12px)}}
@media (prefers-reduced-motion:reduce){.mu .undo:not([hidden]){animation:none}}
</style>
<script id="tc-undoclear-js">
(function(){
var u=document.getElementById("undo"),t=document.getElementById("undoT"),hold=0;if(!u||!t)return;
window.tcUndoName=function(name){var b=document.createElement("b");b.setAttribute("data-noi18n","");b.textContent=name;t.appendChild(b)};
/* keep the note while the pointer or focus is on it */
function stay(){clearTimeout(hold);hold=0;u.dataset.stay="1"}
function go(){delete u.dataset.stay}
u.addEventListener("pointerenter",stay);u.addEventListener("pointerleave",go);
u.addEventListener("focusin",stay);u.addEventListener("focusout",go);
new MutationObserver(function(){if(u.hidden&&u.dataset.stay&&t.querySelector("b")){u.hidden=false}}).observe(u,{attributes:true,attributeFilter:["hidden"]});
document.getElementById("undoB").addEventListener("click",function(){go()},true);
})();
</script>'''
BLK = re.compile(r'<style id="tc-undoclear-css">.*?<script id="tc-undoclear-js">.*?</script>', re.S)
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if "/*tc-undoclear*/" not in s:
        for a, b in SUBS:
            if a not in s: sys.exit("not found in %s: %s" % (rel, a[:40]))
            s = s.replace(a, b)
    s = BLK.sub("", s)
    i = s.rfind("</body>")
    open(p, "w", encoding="utf8").write(s[:i] + BLOCK + s[i:])
    print("patched", rel)
