"""Live Table, People tab, HOST ONLY: one quiet teal line under "8 at the table" naming the guests
who have not spoken yet, e.g. "Ana and Tom haven't spoken yet." (Gabriele 2026-12-20, "merge both",
version B of the mock-up: one line at the top, nothing on the rows, nobody marked as talking too much).
Rules: only the host sees it; no numbers, no speaking-time statistics; shown once somebody other than
the host has spoken and while one to three guests have not; people the host removed are not counted.
Idempotent, marker "tc-balance". Run after the other Live Table patches, before lang-dormant/ and fouc/.
  python3 balance-cue/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
TAIL = '''<style id="tc-balance">.tc-bal{margin:0;padding:0 16px 10px;font-size:12px;line-height:1.45;color:var(--teal,#2CC5C9)}
.tc-bal i{display:inline-block;width:6px;height:6px;border-radius:50%;background:currentColor;margin-right:7px;position:relative;top:-1px}</style>
<script>(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,{"{a} hasn't spoken yet.":["{a} non ha ancora parlato.","{a} aún no ha hablado."],"{a} and {b} haven't spoken yet.":["{a} e {b} non hanno ancora parlato.","{a} y {b} aún no han hablado."],"{a}, {b} and {c} haven't spoken yet.":["{a}, {b} e {c} non hanno ancora parlato.","{a}, {b} y {c} aún no han hablado."]});
(function(){try{
 var spoken={},last="";
 function T(s){try{return typeof window.tr==="function"?window.tr(s):s}catch(e){return s}}
 function line(){
  var pane=document.getElementById("p-pp");if(!pane)return;
  var el=pane.querySelector(".tc-bal"),txt="";
  if(S.speaking)spoken[S.speaking]=1;
  if(S.role==="mod"){
   var guests=S.people.filter(function(p){return !p.out&&p.n!==MOD&&p.n!==ME});
   var heard=guests.some(function(p){return spoken[p.n]});
   var q=guests.filter(function(p){return !spoken[p.n]}).map(function(p){return p.n});
   if(heard&&q.length>=1&&q.length<=3){
    var k=q.length===1?"{a} hasn't spoken yet.":q.length===2?"{a} and {b} haven't spoken yet.":"{a}, {b} and {c} haven't spoken yet.";
    txt=T(k).replace("{a}",q[0]).replace("{b}",q[1]||"").replace("{c}",q[2]||"")}
  }
  if(txt===last&&(!!el)===(!!txt))return;last=txt;
  if(!txt){if(el)el.remove();return}
  if(!el){el=document.createElement("p");el.className="tc-bal";el.setAttribute("role","status");var h=pane.querySelector(".phead");if(!h)return;h.after(el)}
  el.textContent="";el.appendChild(document.createElement("i"));el.appendChild(document.createTextNode(txt));
 }
 setInterval(line,700);line();
}catch(e){}})();</script>'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    if 'tc-balance' in t: print(name, 'already patched'); continue
    b = t.rindex('</body>'); open(P, 'w', encoding='utf-8').write(t[:b] + TAIL + t[b:]); print(name, 'patched')
