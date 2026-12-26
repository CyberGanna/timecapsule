"""Live Table, host's On screen messages: hard to send by mistake, easy to take back
(Gabriele 2026-12-21 asked "Shall we add an are you sure thing before a message goes on screen?"; I advised
no pop-up, because the host sends these often and they leave by themselves, and proposed these two; he said "Yes").
1. The mode is obvious before sending: while "On screen" is chosen in the To menu the box has a teal outline
   and the send button reads "Show on screen" instead of the arrow.
2. The host can take it back: while the message is over the video, a line under the box says
   "On screen now · Take it down". Take it down removes it for the whole table at once; the bubble in the
   host's Chat then says "taken down".
No "are you sure" here: this follows the Undo rule for things that can be undone.
Idempotent, marker "tc-ossafe". Run after host-on-screen/, send-quiet/, first-rules/ and panel-type/,
before lang-dormant/ and fouc/.
  python3 on-screen-safe/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
TAIL = '''<style id="tc-ossafe">.compose.tc-oson .inrow input{border-color:#2CC5C9!important;box-shadow:0 0 0 1px #2CC5C9}
.compose .send .tc-osl{display:none}
.compose.tc-oson .send{width:auto;flex:none;padding:0 14px;font:inherit;font-size:var(--tc-t2,14px);font-weight:600;white-space:nowrap}
.compose.tc-oson .send svg{display:none}.compose.tc-oson .send .tc-osl{display:inline}
.tc-ostake{display:flex;align-items:center;gap:8px;font-size:var(--tc-t2,14px);line-height:1.4;color:var(--gold,#F2C14E)}
.tc-ostake[hidden]{display:none}
.tc-ostake i{flex:none;width:7px;height:7px;border-radius:50%;background:currentColor}
.tc-ostake button{margin-left:auto;border:1px solid rgba(44,197,201,.6);background:none;color:#2CC5C9;border-radius:10px;height:34px;padding:0 12px;font:inherit;font-weight:600;cursor:pointer}
.bub.os.tc-down{opacity:.6}</style>
<script>(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,{"Show on screen":["Mostra sullo schermo","Mostrar en pantalla"],"On screen now":["Ora sullo schermo","Ahora en pantalla"],"Take it down":["Toglilo","Quitar"],"Taken off the screen":["Tolto dallo schermo","Quitado de la pantalla"],"taken down":["tolto","quitado"]});
(function(){try{
 var OS="__screen",sel=document.getElementById("to"),form=document.getElementById("compose"),ban=document.getElementById("qban"),msgs=document.getElementById("msgs");
 if(!sel||!form||!ban||!msgs||typeof S==="undefined")return;
 var btn=form.querySelector(".send");if(!btn)return;
 function T(s){try{return typeof window.tr==="function"?window.tr(s):s}catch(e){return s}}
 var lab=document.createElement("span");lab.className="tc-osl";btn.appendChild(lab);
 var send0=btn.getAttribute("aria-label")||"Send";
 var line=document.createElement("div");line.className="tc-ostake";line.hidden=true;line.setAttribute("role","status");
 line.innerHTML='<i></i><span></span><button type="button"></button>';form.appendChild(line);
 function mode(){var on=S.role==="mod"&&sel.value===OS;form.classList.toggle("tc-oson",on);
  lab.textContent=T("Show on screen");btn.setAttribute("aria-label",on?T("Show on screen"):send0)}
 function live(){return S.role==="mod"&&!ban.hidden&&!ban.classList.contains("tc-fr")}
 function sync(){var on=live();line.hidden=!on;if(on){line.children[1].textContent=T("On screen now");line.children[2].textContent=T("Take it down")}}
 function deco(){[].filter.call(msgs.children,function(c){return c.classList.contains("bub")}).forEach(function(b,i){var m=S.msgs[i];
  if(m&&m.os&&m.down){b.classList.add("tc-down");var s=b.querySelector("small");if(s&&s.textContent.indexOf(T("taken down"))<0)s.textContent+=" \\u00b7 "+T("taken down")}})}
 line.children[2].addEventListener("click",function(){
  if(!live())return;ban.hidden=true;try{clearTimeout(showBanner.t)}catch(e){}
  for(var i=S.msgs.length-1;i>=0;i--)if(S.msgs[i].os){S.msgs[i].down=true;break}
  try{renderMsgs()}catch(e){}try{toast(T("Taken off the screen"))}catch(e){}sync()});
 sel.addEventListener("change",function(){setTimeout(mode,0)});
 if(typeof renderTo==="function"){var rt=renderTo;renderTo=function(){var r=rt.apply(this,arguments);try{mode();sync()}catch(e){}return r}}
 if(typeof renderMsgs==="function"){var rm=renderMsgs;renderMsgs=function(){var r=rm.apply(this,arguments);try{deco()}catch(e){}return r}}
 new MutationObserver(sync).observe(ban,{attributes:true,attributeFilter:["hidden","class"]});
 new MutationObserver(function(){mode();sync()}).observe(document.body,{attributes:true,attributeFilter:["class"]});
 mode();sync();
}catch(e){}})();</script>'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    if 'tc-ossafe' in t: print(name, 'already patched'); continue
    b = t.rindex('</body>'); open(P, 'w', encoding='utf-8').write(t[:b] + TAIL + t[b:]); print(name, 'patched')
