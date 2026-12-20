"""Live Table, host's Chat tab: "Later" keeps a guest's question IN PLACE (Gabriele 2026-12-20, "yes").
Before: Later moved the card down into a "Saved for later" list, its button became Remove and Remove asked
to confirm. Now:
- Later leaves the card where it is; it goes quieter and the Later button becomes a "Saved for later" label.
- "Ask the table" stays on the card.
- A small x in the corner of a saved card removes it at once; a note "Question removed · Undo" stays 10 s.
  No "are you sure?" question.
- The person who asked sees "The host saved your question for later." (in the prototype: the listener's
  own question line).
Replaces renderQin and its clicks (supersedes later-questions/ and the remove-confirm step).
Idempotent, marker "tc-laterplace". Run after the other Live Table patches, before lang-dormant/ and fouc/.
  python3 later-in-place/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
TAIL = '''<style id="tc-laterplace">.qin{position:relative}
.qin.qsaved{border-color:var(--line);background:none}
.qin.qsaved small{color:var(--mute);padding-right:26px}
.qin.qsaved .qt{color:var(--soft)}
.qin .qsl{flex:1;display:inline-flex;align-items:center;justify-content:center;gap:6px;height:32px;font-size:12.5px;color:var(--mute)}
.qin .qsl svg{width:14px;height:14px}
.qin .qx{position:absolute;top:6px;right:6px;width:26px;height:26px;border:0;border-radius:8px;background:none;color:var(--mute);display:grid;place-items:center;cursor:pointer}
.qin .qx:hover{background:var(--raise);color:var(--fg)}
.qin .qx svg{width:14px;height:14px}
.toast .tundo{margin-left:12px;border:0;background:none;color:#0B7F82;font:inherit;font-weight:700;cursor:pointer;padding:0;text-decoration:underline}</style>
<script>(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,{"Question removed":["Domanda rimossa","Pregunta eliminada"],"Undo":["Annulla","Deshacer"],"Remove this question":["Rimuovi questa domanda","Quitar esta pregunta"],"The host saved your question for later.":["L'host ha salvato la tua domanda per dopo.","El anfitrión ha guardado tu pregunta para después."]});
(function(){try{
 var box=document.getElementById("qin");if(!box||typeof renderQin!=="function")return;
 var T=function(s){try{return typeof window.tr==="function"?window.tr(s):s}catch(e){return s}};
 var E=function(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;")};
 var CK='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',XI='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>';
 var old=renderQin;
 renderQin=function(){
  if(S.later&&S.later.length){S.later.splice(0).reverse().forEach(function(x){x.saved=true;S.questions.push(x)})}
  var q=S.role==="mod"?S.questions:[];
  box.innerHTML=q.map(function(x,i){return '<div class="qin'+(x.saved?" qsaved":"")+'">'+(x.saved?'<button type="button" class="qx" data-kq="x" data-i="'+i+'" title="'+T("Remove this question")+'" aria-label="'+T("Remove this question")+'">'+XI+'</button>':'')+'<small>'+T("Question from")+' '+E(x.from)+(x.lis?' · <span class="lisq">Listener</span>':'')+' · '+E(x.at)+'</small><span class="qt">'+E(x.t)+'</span><div class="row">'+(x.saved?'<span class="qsl">'+CK+'<span>Saved for later</span></span>':'<button type="button" class="ghost" data-kq="later" data-i="'+i+'">Later</button>')+'<button type="button" class="gold" data-kq="ask" data-i="'+i+'">Ask the table</button></div></div>'}).join("");
  var open=q.filter(function(x){return !x.saved}).length,qn=document.getElementById("qn");if(qn){qn.hidden=!(S.role==="mod"&&open);qn.textContent=open}
  if(q.length){var e=document.querySelector("#msgs .empty");if(e)e.remove()}
  try{if(typeof window.__tcHostLine==="function")window.__tcHostLine()}catch(e){}
 };
 var ut=null;
 function undoToast(x,i){var el=document.getElementById("toast");if(!el)return;el.innerHTML='<span>'+T("Question removed")+'</span><button type="button" class="tundo">'+T("Undo")+'</button>';el.hidden=false;el.style.pointerEvents="auto";
  clearTimeout(ut);try{clearTimeout(tt)}catch(e){}
  el.querySelector(".tundo").onclick=function(){S.questions.splice(Math.min(i,S.questions.length),0,x);el.hidden=true;clearTimeout(ut);renderQin()};
  ut=setTimeout(function(){el.hidden=true},10000)}
 box.addEventListener("click",function(e){var b=e.target.closest("[data-kq]");if(!b)return;e.stopPropagation();e.preventDefault();
  var i=+b.dataset.i,x=S.questions[i];if(!x)return;var k=b.dataset.kq;
  if(k==="later"){x.saved=true;if(x.from==="Gabriele"){var ls=document.getElementById("lsent");if(ls)ls.textContent=T("The host saved your question for later.")}}
  if(k==="ask"){S.questions.splice(i,1);showBanner(x.from,x.t,ME);sys("You asked a question from "+x.from)}
  if(k==="x"){S.questions.splice(i,1);undoToast(x,i)}
  renderQin()},true);
 try{renderQin()}catch(e){}
}catch(e){}})();</script>'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    if 'tc-laterplace' in t: print(name, 'already patched'); continue
    b = t.rindex('</body>'); open(P, 'w', encoding='utf-8').write(t[:b] + TAIL + t[b:]); print(name, 'patched')
