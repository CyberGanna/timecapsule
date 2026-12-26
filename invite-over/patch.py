"""Host round N: when more people are ticked under Invite than there are free chairs,
show a quiet line under the list (Karim 2026-12-08: first to accept sit, the others wait
for a freed chair). Idempotent. Run after invite-ticked/ and round-title/, before fouc/."""
import re, sys
F = sys.argv[1] if len(sys.argv) > 1 else "help/live-pages/create.html"
s = open(F, encoding="utf-8").read()
s = re.sub(r'<style id="tc-inv-over">.*?</style>', '', s, flags=re.S)
s = re.sub(r'<script id="tc-inv-over-js">.*?</script>', '', s, flags=re.S)
css = ('<style id="tc-inv-over">#cpage #tcover{margin:10px 0 0;padding:10px 12px;border-radius:12px;'
       'background:rgba(95,224,222,.08);border:1px solid rgba(95,224,222,.28);font-size:13.5px;line-height:1.45;color:#C9CEE6}'
       '#cpage #tcover b{color:#fff;font-weight:600}#cpage #tcover[hidden]{display:none!important}</style>')
js = r'''<script id="tc-inv-over-js">(function(){
var D=window.TCI18N_DICT=window.TCI18N_DICT||{};
D["invited"]=["invitati","invitados","προσκεκλημένοι"];
D["chairs"]=["sedie","sillas","καρέκλες"];
D["chair"]=["sedia","silla","καρέκλα"];
D["The first to accept sit at the table. The others get the next chair that frees up."]=["I primi ad accettare si siedono al tavolo. Gli altri avranno la prima sedia che si libera.","Los primeros en aceptar se sientan a la mesa. Los demás tendrán la próxima silla que quede libre.","Όσοι αποδεχτούν πρώτοι κάθονται στο τραπέζι. Οι υπόλοιποι παίρνουν την επόμενη καρέκλα που θα ελευθερωθεί."];
function T(t){var L=(document.documentElement.lang||"en").slice(0,2),ix={it:0,es:1,el:2}[L];return ix!=null&&D[t]?D[t][ix]:t}
function run(){var inv=document.querySelector("#cpage #tcasked"),n=document.getElementById("nts");if(!inv||!n)return;
var p=document.getElementById("tcover");if(!p){inv.insertAdjacentHTML("beforeend",'<p id="tcover" hidden><b><span data-noi18n class="a"></span> <span class="ai"></span> · <span data-noi18n class="c"></span> <span class="ci"></span></b><br><span class="m"></span></p>');p=document.getElementById("tcover")}
else if(p.parentNode!==inv||p.nextElementSibling)inv.appendChild(p);
var k=inv.querySelectorAll("input[type=checkbox]:checked").length,free=Math.max(0,(parseInt(n.textContent,10)||0)-1),over=!inv.hidden&&k>free;
if(p.hidden===over)p.hidden=!over;if(!over)return;
function set(c,v){var e=p.querySelector(c);if(e.textContent!==v)e.textContent=v}
set(".a",String(k));set(".ai",T("invited"));set(".c",String(free));set(".ci",T(free==1?"chair":"chairs"));set(".m",T("The first to accept sit at the table. The others get the next chair that frees up."))}
document.addEventListener("change",function(e){if(e.target.closest&&e.target.closest("#tcasked"))run()});
document.addEventListener("click",function(){setTimeout(run,0)});
var t;new MutationObserver(function(){clearTimeout(t);t=setTimeout(run,60)}).observe(document.body,{childList:true,subtree:true,characterData:true,attributes:true,attributeFilter:["hidden","lang"]});
[300,1200,2500].forEach(function(ms){setTimeout(run,ms)})})();</script>'''
s = s.replace('</body>', css + js + '</body>', 1)
open(F, "w", encoding="utf-8").write(s)
print("ok", F)
