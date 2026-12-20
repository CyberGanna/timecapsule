"""Live Table: a gentle closing round (Gabriele 2026-12-20, "Go with the rest").
The host's ready-made message "10 minutes left" becomes "Closing round". Tapping it writes
"10 minutes left. A last word from each of you? Passing is fine." in the message box and, for the host,
picks "On screen" so the whole table sees it over the video. The host still presses Send and can edit
the words first. No turn machinery, no new button: the host leads the round by voice.
Idempotent, marker "tc-closing". Run after host-on-screen/, before lang-dormant/ and fouc/.
  python3 closing-round/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
TAIL = '''<script id="tc-closing">(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,{"Closing round":["Giro di chiusura","Ronda de cierre"],"10 minutes left. A last word from each of you? Passing is fine.":["Mancano 10 minuti. Un'ultima parola da ciascuno? Si può anche passare.","Quedan 10 minutos. ¿Una última palabra de cada uno? También se puede pasar."]});
(function(){try{
 var CHIP="Closing round",MSG="10 minutes left. A last word from each of you? Passing is fine.";
 function T(s){try{return typeof window.tr==="function"?window.tr(s):s}catch(e){return s}}
 var i=QUICK.indexOf("10 minutes left");if(i<0)return;QUICK[i]=CHIP;
 var q=document.getElementById("quick");if(!q)return;
 try{renderTo()}catch(e){}
 q.addEventListener("click",function(e){
  var b=e.target.closest("button");if(!b)return;var t=b.textContent.trim();if(t!==CHIP&&t!==T(CHIP))return;
  e.stopPropagation();
  var box=document.getElementById("txt"),sel=document.getElementById("to");
  if(S.role==="mod"&&sel&&sel.querySelector('option[value="__screen"]')){sel.value="__screen";sel.dispatchEvent(new Event("change",{bubbles:true}))}
  if(box){box.value=T(MSG);box.focus()}
 },true);
}catch(e){}})();</script>'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    if 'tc-closing' in t: print(name, 'already patched'); continue
    b = t.rindex('</body>'); open(P, 'w', encoding='utf-8').write(t[:b] + TAIL + t[b:]); print(name, 'patched')
