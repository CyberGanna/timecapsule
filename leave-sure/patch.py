"""Live Table: "are you sure?" before leaving (Gabriele 2026-12-21: "Leave table should have are you sure").
- Guest taps Leave table: small question "Leave the table?" with Stay / Leave table.
- Host taps End table: "End the table for everyone?" with Keep going / End table (replaces "tap again" in the real call).
- The back arrow asks the same "Leave the table?" while you sit at the table.
- Listeners are not asked (Stop listening is one tap).
- Stay is focused first; Escape or a tap outside the card means Stay.
This is an exception to the "no are-you-sure, use Undo" rule: leaving a live table cannot be undone with a note.
live-real.js waits for this question when window.tcLeaveAsk is set.
Idempotent, marker "tc-leavesure". Run after first-rules/ and people-read/, before lang-dormant/ and fouc/.
  python3 leave-sure/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
TAIL = '''<style id="tc-leavesure">#tc-ls{position:fixed;inset:0;z-index:90;display:flex;align-items:center;justify-content:center;padding:20px;background:rgba(10,14,34,.72)}
#tc-ls[hidden]{display:none!important}
#tc-ls .c{width:100%;max-width:360px;background:var(--surface,#20264A);border:1px solid var(--line,#2E3566);border-radius:18px;padding:22px 20px 18px;text-align:center;box-shadow:0 20px 60px rgba(0,0,0,.45)}
#tc-ls h2{margin:0 0 8px;font-size:20px;font-weight:600;color:var(--fg,#EEF1FF)}
#tc-ls p{margin:0;font-size:15px;line-height:1.45;color:var(--soft,#C9CEEA)}
#tc-ls .b{display:flex;gap:10px;margin-top:18px}
#tc-ls .b button{flex:1;height:46px;border-radius:12px;font:inherit;font-size:15px;font-weight:600;cursor:pointer}
#tc-ls .no{border:1px solid var(--line,#2E3566);background:none;color:var(--fg,#EEF1FF)}
#tc-ls .go{border:0;background:#1BC3C7;color:#0B1430}
#tc-ls button:focus-visible{outline:2px solid #2CC5C9;outline-offset:2px}</style>
<script>(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,{"Leave the table?":["Lasciare il tavolo?","¿Salir de la mesa?"],"End the table for everyone?":["Chiudere il tavolo per tutti?","¿Terminar la mesa para todos?"],"This ends the call for everyone at the table.":["La chiamata termina per tutti al tavolo.","La llamada termina para todos en la mesa."],"Keep going":["Continua","Seguir"]});
(function(){try{
 var btn=document.getElementById("endbtn");if(!btn)return;
 window.tcLeaveAsk=true;
 function T(s){try{return typeof window.tr==="function"?window.tr(s):s}catch(e){return s}}
 function kind(){if(btn.hidden||document.body.classList.contains("lis"))return "";var t=(btn.textContent||"").trim();
  return t===T("End table")||t==="End table"?"end":t===T("Leave table")||t==="Leave table"?"leave":""}
 var ov=document.createElement("div");ov.id="tc-ls";ov.hidden=true;
 ov.innerHTML='<div class="c" role="dialog" aria-modal="true" aria-labelledby="tc-lsh"><h2 id="tc-lsh"></h2><p></p><div class="b"><button type="button" class="no"></button><button type="button" class="go"></button></div></div>';
 document.body.appendChild(ov);
 var h=ov.querySelector("h2"),p=ov.querySelector("p"),no=ov.querySelector(".no"),go=ov.querySelector(".go"),target=null,from=null;
 function close(){ov.hidden=true;if(from&&from.focus)from.focus();target=null}
 function ask(k,el){target=el;from=el;var end=k==="end";
  h.textContent=T(end?"End the table for everyone?":"Leave the table?");
  p.textContent=T(end?"This ends the call for everyone at the table.":"The table is still going. You can go back in while it's live.");
  no.textContent=T(end?"Keep going":"Stay");go.textContent=T(end?"End table":"Leave table");
  ov.hidden=false;no.focus()}
 no.addEventListener("click",close);
 ov.addEventListener("click",function(e){if(e.target===ov)close()});
 document.addEventListener("keydown",function(e){if(ov.hidden)return;if(e.key==="Escape"){e.preventDefault();close()}
  else if(e.key==="Tab"){e.preventDefault();(document.activeElement===no?go:no).focus()}});
 go.addEventListener("click",function(){var el=target;ov.hidden=true;target=null;if(!el)return;
  window.tcLeaveOk=true;try{el.click()}finally{window.tcLeaveOk=false}});
 window.addEventListener("click",function(e){
  if(window.tcLeaveOk)return;var t=e.target;if(!t||!t.closest)return;
  var el=t.closest("#endbtn"),k=kind();
  if(el){if(!k)return;e.preventDefault();e.stopImmediatePropagation();ask(k,el);return}
  el=t.closest("header.top a.back");
  if(el&&k){e.preventDefault();e.stopImmediatePropagation();ask("leave",el)}
 },true);
}catch(e){}})();</script>'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    if 'tc-leavesure' in t: print(name, 'already patched'); continue
    b = t.rindex('</body>'); open(P, 'w', encoding='utf-8').write(t[:b] + TAIL + t[b:]); print(name, 'patched')
