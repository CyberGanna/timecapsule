"""Live Table, Chat tab: a private chat with one person is its own clear view (Gabriele 2026-12-20: clicking
the chat icon on a person opened Chat with that person picked in a small menu at the bottom, under the
guests' questions and their "Ask the table" buttons, "the whole process is not the best").
When one person is picked (chat icon in People, or the To menu): a bar at the top shows their face,
"Private chat with Mia" and "Only Mia sees this", with "Table chat" to go back; the questions and the
To menu are hidden; only what you wrote to that person is listed; the box says "Write to Mia…".
Idempotent, marker "tc-pvchat". Run after the other Live Table patches, before lang-dormant/ and fouc/.
  python3 private-chat/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
TAIL = '''<style id="tc-pvchat">.pvbar{display:flex;align-items:center;gap:10px;padding:10px 14px;border-bottom:1px solid var(--line)}
.pvbar[hidden]{display:none}
.pvbar .pva{width:34px;height:34px;border-radius:50%;overflow:hidden;flex:none}.pvbar .pva svg{width:100%;height:100%}
.pvbar .pvi{flex:1;min-width:0;font-size:14px;font-weight:500;line-height:1.3}.pvbar .pvi small{display:block;font-size:12px;font-weight:400;color:var(--mute)}
.pvbar .pvback{flex:none;display:inline-flex;align-items:center;gap:5px;height:32px;padding:0 10px;border-radius:9px;border:1px solid var(--line);background:none;color:var(--teal,#2EC4C6);font:inherit;font-size:13px;cursor:pointer}
.pvbar .pvback svg{width:14px;height:14px}
#p-msg.pv>.phead,#p-msg.pv #qin,#p-msg.pv .compose .to,#p-msg.pv #msgs>.empty{display:none}
#p-msg.pv #msgs{margin-top:0!important}
.pvempty{color:var(--mute);font-size:13px;line-height:1.5;text-align:center;padding:24px 10px}</style>
<script>(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,{"Table chat":["Chat del tavolo","Chat de la mesa"]});
(function(){try{
 var pane=document.getElementById("p-msg"),txt=document.getElementById("txt"),msgs=document.getElementById("msgs");if(!pane||!txt||!msgs)return;
 var ph0=txt.getAttribute("placeholder")||"";
 var bar=document.createElement("div");bar.className="pvbar";bar.id="pvbar";bar.hidden=true;pane.insertBefore(bar,pane.firstChild);
 var T=function(s){try{return typeof window.tr==="function"?window.tr(s):s}catch(e){return s}};
 function who1(){return S.to&&S.to!=="all"&&S.to!==ME&&here().some(function(p){return p.n===S.to})?S.to:null}
 function sync(){var n=who1();pane.classList.toggle("pv",!!n);bar.hidden=!n;
  var old=msgs.querySelector(".pvempty");if(old)old.remove();
  var bubs=[].filter.call(msgs.children,function(c){return c.classList.contains("bub")});
  if(!n){bubs.forEach(function(b){b.hidden=false});txt.setAttribute("placeholder",ph0);return}
  bar.innerHTML='<div class="pva">'+av(n)+'</div><div class="pvi" data-noi18n>Private chat with '+n+'<small>Only '+n+' sees this</small></div><button type="button" class="pvback"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 6l-6 6 6 6"/></svg><span>'+T("Table chat")+'</span></button>';
  var shown=0;bubs.forEach(function(b,i){var m=S.msgs[i],ok=!!m&&!m.q&&m.to===n;b.hidden=!ok;if(ok)shown++});
  if(!shown){var e=document.createElement("div");e.className="pvempty";e.setAttribute("data-noi18n","");e.textContent="Nothing here yet. Only "+n+" will see what you write.";msgs.appendChild(e)}
  txt.setAttribute("placeholder","Write to "+n+"\\u2026")}
 bar.addEventListener("click",function(e){if(e.target.closest(".pvback")){S.to="all";renderTo();sync()}});
 var rm=renderMsgs;renderMsgs=function(){var r=rm.apply(this,arguments);try{sync()}catch(e){}return r};
 var rt=renderTo;renderTo=function(){var r=rt.apply(this,arguments);try{sync()}catch(e){}return r};
 document.getElementById("to").addEventListener("change",function(){try{sync()}catch(e){}});
}catch(e){}})();</script>'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    if 'tc-pvchat' in t: print(name, 'already patched'); continue
    b = t.rindex('</body>'); open(P, 'w', encoding='utf-8').write(t[:b] + TAIL + t[b:]); print(name, 'patched')
