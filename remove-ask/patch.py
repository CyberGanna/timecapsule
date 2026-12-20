#!/usr/bin/env python3
"""My universe: the x on a book or film asks "Are you sure?" before removing
(Gabriele, 2026-12-20). The row is no longer removed at once with a
"Removed · Undo" note: a small pop-up names the book, with Cancel and Remove.
Esc, Cancel or a click outside keeps the book. After Remove a short "Removed"
note shows, without Undo.

Idempotent. Run after the other My universe patches, before lang-dormant/ and fouc/."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["help/live-pages/myuniverse.html"]
OLD = ('const it=R[ti].b.splice(bi,1)[0];save();renderRead();\n'
       '  toast("Removed",()=>{R[ti].b.splice(bi,0,it);save();renderRead()})});')
NEW = ('/*tc-rmask*/const it=R[ti].b[bi];if(!it)return;'
       'window.tcRmAsk(it,b,()=>{const k=R[ti].b.indexOf(it);if(k<0)return;'
       'R[ti].b.splice(k,1);save();renderRead();toast("Removed",null)})});')
BLOCK = '''<style id="tc-rmask-css">
#tc-rmask{position:fixed;inset:0;z-index:90;display:grid;place-items:center;padding:20px;background:rgba(10,13,34,.62);font-family:"Sora",ui-sans-serif,system-ui,sans-serif}
#tc-rmask[hidden]{display:none}
#tc-rmask .bx{width:min(360px,100%);box-sizing:border-box;background:#20264A;color:#EEF1FF;border-radius:18px;padding:24px 22px 20px;box-shadow:0 24px 60px rgba(0,0,0,.45)}
#tc-rmask h2{margin:0 0 8px;font:600 19px/1.3 "Sora",ui-sans-serif,system-ui,sans-serif;letter-spacing:0}
#tc-rmask p{margin:0;font-size:15px;line-height:1.5;color:#C9CFF0}
#tc-rmask p b{color:#EEF1FF;font-weight:600}
#tc-rmask .ac{display:flex;gap:10px;margin-top:22px}
#tc-rmask .ac button{all:unset;box-sizing:border-box;cursor:pointer;flex:1;height:44px;border-radius:12px;text-align:center;font-size:15px;font-weight:600}
#tc-rmask .ac button.no{border:1px solid #3A4175;color:#EEF1FF}
#tc-rmask .ac button.no:hover{background:#252B52}
#tc-rmask .ac button.yes{background:rgba(255,138,150,.14);border:1px solid rgba(255,138,150,.4);color:#FF8A96}
#tc-rmask .ac button.yes:hover{background:rgba(255,138,150,.22)}
#tc-rmask .ac button:focus-visible{outline:2px solid #17C3C8;outline-offset:2px}
</style>
<div id="tc-rmask" hidden><div class="bx" role="alertdialog" aria-modal="true" aria-labelledby="tc-rmask-h" aria-describedby="tc-rmask-p"><h2 id="tc-rmask-h">Are you sure?</h2><p id="tc-rmask-p"><span>Remove</span> <b data-noi18n id="tc-rmask-t"></b> <span>from your universe?</span></p><div class="ac"><button type="button" class="no">Cancel</button><button type="button" class="yes">Remove</button></div></div></div>
<script id="tc-rmask-js">
(function(){
var box=document.getElementById("tc-rmask"),yes=box.querySelector(".yes"),no=box.querySelector(".no"),fn=null,back=null;
function close(go){box.hidden=true;var f=fn,b=back;fn=back=null;if(go&&f)f();else if(b&&b.isConnected)b.focus()}
window.tcRmAsk=function(it,from,cb){document.getElementById("tc-rmask-t").textContent=it.t;fn=cb;back=from;box.hidden=false;no.focus()};
yes.addEventListener("click",function(){close(true)});
no.addEventListener("click",function(){close(false)});
box.addEventListener("click",function(e){if(e.target===box)close(false)});
document.addEventListener("keydown",function(e){if(box.hidden)return;
 if(e.key==="Escape"){e.preventDefault();close(false)}
 else if(e.key==="Tab"){e.preventDefault();(document.activeElement===no?yes:no).focus()}});
})();
</script>'''
DICT = '"Are you sure?":["Sei sicuro?","¿Seguro?","Are you sure?"],"from your universe?":["dal tuo universo?","de tu universo?","from your universe?"],'
BLK = re.compile(r'<style id="tc-rmask-css">.*?<script id="tc-rmask-js">.*?</script>', re.S)
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if "/*tc-rmask*/" not in s:
        if OLD not in s: sys.exit("remove handler not found in " + rel)
        s = s.replace(OLD, NEW)
    s = BLK.sub("", s)
    i = s.rfind("</body>")
    s = s[:i] + BLOCK + s[i:]
    if '"Are you sure?":[' not in s:
        s = s.replace("window.TCI18N_DICT={", "window.TCI18N_DICT={" + DICT, 1)
    open(p, "w", encoding="utf8").write(s)
    print("patched", rel)
