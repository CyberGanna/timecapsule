"""Live Table, listener view: when a chair is free, a "Join table" button sits
next to "Ask the host"; it takes the chair and switches to the guest view
(Gabriele 2026-11-30). Run after listener-ask/patch.py. Idempotent.
Usage: python3 listen-join/patch.py [live-table/timecapsule-live-table.html]"""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
f = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "live-table/timecapsule-live-table.html"
s = f.read_text()
A, B = "<!--listen-join-->", "<!--/listen-join-->"
if A in s:
    s = s[:s.index(A)] + s[s.index(B) + len(B):]
DICT = {"Join table": ["Siediti al tavolo", "Unirse a la mesa", "Μπες στο τραπέζι"],
 "chairs free": ["posti liberi", "sillas libres", "θέσεις ελεύθερες"],
 "1 chair free": ["1 posto libero", "1 silla libre", "1 θέση ελεύθερη"],
 "You took a chair. You're at the table now.": ["Hai preso un posto. Ora sei al tavolo.", "Tomaste una silla. Ya estás en la mesa.", "Πήρες μια θέση. Είσαι τώρα στο τραπέζι."]}
CSS = """<style>
.lbar .ljoin{height:40px;padding:0 18px;border-radius:12px;border:0;background:var(--teal,#2CC5C9);color:#0E1430;font:inherit;font-size:14px;font-weight:600;cursor:pointer;display:inline-flex;align-items:center;gap:8px}
.lbar .ljoin small{font-weight:500;opacity:.75;font-size:12.5px}
.lbar .ljoin[hidden]{display:none}
</style>"""
JS = """<script>(function(){
var SEATS=8;
function tr(x){return window.TCI18N&&TCI18N.t?TCI18N.t(x):x}
function free(){try{return SEATS-S.people.filter(function(p){return !p.out&&p.n!=="Gabriele"}).length}catch(e){return 0}}
function put(){var r=document.querySelector("#lbar .lrow");if(!r)return;var b=document.getElementById("ljoin");
  if(!b){r.insertAdjacentHTML("beforeend",'<button type="button" class="ljoin" id="ljoin"><span>Join table</span> <small></small></button>');b=document.getElementById("ljoin")}
  var n=free();b.hidden=n<1;var sm=b.querySelector("small");if(n===1)sm.innerHTML='<span>1 chair free</span>';else sm.innerHTML='<span data-noi18n>'+n+'</span> <span>chairs free</span>'}
document.addEventListener("click",function(e){
  if(e.target.closest&&e.target.closest("#ljoin")){var g=document.querySelector('#roleSeg [data-role="guest"]');
    if(g){g.click();setTimeout(function(){if(typeof toast==="function")toast(tr("You took a chair. You're at the table now."))},30)}return}
  if(e.target.closest&&e.target.closest("#roleSeg"))setTimeout(put,0)});
var iv=setInterval(function(){if(document.getElementById("lbar")){put();clearInterval(iv)}},200);
})();</script>"""
d = '<script>(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,' + json.dumps(DICT, ensure_ascii=False) + ');</script>'
i = s.rindex("</body>")
s = s[:i] + A + CSS + d + JS + B + "\n" + s[i:]
f.write_text(s); print("patched", f)
