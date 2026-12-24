"""Live Table: a first-timer sees the three principles as a message on screen when they enter the table
(Gabriele 2026-12-20: "Maybe as a first timer show that message as a message on screen when I enter after
joining the table." The sentence was first in the join pop-up, where it pushed the buttons off the screen.)
- "Listen with curiosity. Make room for others. Disagreement is welcome." under the small label
  "Welcome to the table", in the same on-screen box the host's On screen messages use. It stays until the
  x in its corner is tapped (Gabriele 2026-12-20: "Maybe an x to close it instead?"), no timer.
- Once only: the first time someone sits at a table as a guest (localStorage tc-first-rules). Not for the
  host, not for listeners. A host's own on-screen message always wins.
- See it again: add #firstrules to the Live Table link.
Idempotent, marker "tc-firstrules". Run after host-on-screen/ and send-quiet/, before lang-dormant/ and fouc/.
  python3 first-rules/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
TAIL = '''<style id="tc-firstrules">.qban.tc-fr{border-color:rgba(44,197,201,.5);padding-right:46px;padding-left:46px}.qban.tc-fr small{color:#2CC5C9}
.qban .tc-frx{position:absolute;top:6px;right:6px;width:36px;height:36px;border:0;border-radius:50%;background:none;color:#C9CFF0;display:flex;align-items:center;justify-content:center;cursor:pointer}
.qban .tc-frx:hover{background:rgba(255,255,255,.08);color:#fff}.qban .tc-frx svg{width:16px;height:16px}</style>
<script>(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,{"Listen with curiosity. Make room for others. Disagreement is welcome.":["Ascolta con curiosità. Lascia spazio agli altri. Il disaccordo è benvenuto.","Escucha con curiosidad. Deja espacio a los demás. El desacuerdo es bienvenido."],"Welcome to the table":["Benvenuto al tavolo","Bienvenido a la mesa"],"Close":["Chiudi","Cerrar"]});
(function(){try{
 var b=document.getElementById("qban"),stage=document.getElementById("stage");if(!b||!stage)return;
 var force=/[#&]firstrules(&|$)/.test(location.hash),done=false;
 try{if(!force&&localStorage.getItem("tc-first-rules"))return}catch(e){}
 function T(s){try{return typeof window.tr==="function"?window.tr(s):s}catch(e){return s}}
 function E(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")}
 function off(){if(b.classList.contains("tc-fr")){b.classList.remove("tc-fr");b.hidden=true}}
 function show(){
  if(done)return;
  if(document.body.classList.contains("lis"))return;
  try{if(typeof S!=="undefined"&&S.role==="mod")return}catch(e){}
  if(!stage.querySelector(".tile"))return;
  if(!b.hidden)return; /* something is on screen already: try again later */
  done=true;try{localStorage.setItem("tc-first-rules","1")}catch(e){}
  b.classList.add("tc-fr");b.innerHTML="<small>"+E(T("Welcome to the table"))+"</small><p>"+E(T("Listen with curiosity. Make room for others. Disagreement is welcome."))+"</p>"+'<button type="button" class="tc-frx" aria-label="'+E(T("Close"))+'"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>';b.hidden=false;
 }
 b.addEventListener("click",function(e){if(e.target.closest(".tc-frx"))off()});
 /* a host message replaces ours: it rewrites the box, so drop our look */
 new MutationObserver(function(){if(b.classList.contains("tc-fr")&&!/Welcome|Benvenuto|Bienvenido/.test((b.querySelector("small")||{}).textContent||""))b.classList.remove("tc-fr")}).observe(b,{childList:true});
 var n=0,iv=setInterval(function(){show();if(done||++n>40)clearInterval(iv)},1500);
}catch(e){}})();</script>'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    if 'tc-firstrules' in t: print(name, 'already patched'); continue
    b = t.rindex('</body>'); open(P, 'w', encoding='utf-8').write(t[:b] + TAIL + t[b:]); print(name, 'patched')
