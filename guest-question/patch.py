"""Live Table, guest's Chat tab: a guest asks the host a question from Chat (Gabriele 2026-12-20: "Ask
Gregory" left the Notes tab, questions to the host are asked from Chat only).
The guest's To menu gains "A question for Gregory (host)" right under "Everyone at the table". Sending
shows it in the guest's Chat as "Question for Gregory", with "Only Gregory sees it." until the host puts
it to the table (the prototype's host does so after a few seconds, as the Notes "Ask" did).
Idempotent, marker "tc-guestq". Run after private-chat/ and notes-simple/, before lang-dormant/ and fouc/.
  python3 guest-question/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
TAIL = '''<style id="tc-guestq">.bub.gq{border:1px solid rgba(242,193,78,.45)}.bub.gq small{color:var(--gold)}.bub.gq .gqs{display:block;margin-top:5px;font-size:12px;color:var(--mute)}</style>
<script>(function(){try{
 if(typeof renderTo!=="function"||typeof send!=="function"||typeof renderMsgs!=="function")return;
 var Q="__q",sel=document.getElementById("to"),txt=document.getElementById("txt"),msgs=document.getElementById("msgs");if(!sel||!txt||!msgs)return;
 var ph=null;
 function mark(){var ok=S.role==="guest";
  if(ok&&!sel.querySelector('option[value="'+Q+'"]')){var o=document.createElement("option");o.value=Q;o.textContent="A question for "+MOD+" (host)";o.setAttribute("data-noi18n","");sel.insertBefore(o,sel.options[1]||null)}
  if(!ok&&S.to===Q)S.to="all";
  if(ok&&S.to===Q)sel.value=Q;
  if(ph===null)ph=txt.getAttribute("placeholder")||"";
  if(sel.value===Q)txt.setAttribute("placeholder","Write your question\\u2026");else if(/^Write your question/.test(txt.getAttribute("placeholder")||""))txt.setAttribute("placeholder",ph)}
 function deco(){var bubs=[].filter.call(msgs.children,function(c){return c.classList.contains("bub")});
  bubs.forEach(function(b,i){var m=S.msgs[i];if(!m||!m.gq)return;b.classList.add("gq");if(S.role!=="guest")b.hidden=true;var s=b.querySelector("small");if(s){s.textContent="Question for "+MOD+" \\u00b7 "+m.at;s.setAttribute("data-noi18n","")}
   if(!b.querySelector(".gqs")){var st=document.createElement("span");st.className="gqs";st.setAttribute("data-noi18n","");st.textContent=m.read?MOD+" put it to the table.":"Only "+MOD+" sees it.";b.appendChild(st)}})}
 var rt=renderTo;renderTo=function(){var r=rt.apply(this,arguments);try{mark();deco()}catch(e){}return r};
 var rm=renderMsgs;renderMsgs=function(){var r=rm.apply(this,arguments);try{deco()}catch(e){}return r};
 sel.addEventListener("change",function(){try{mark();deco()}catch(e){}});
 var s0=send;send=function(t){if(sel.value!==Q||S.role!=="guest")return s0.apply(this,arguments);
  t=String(t||"").trim();if(!t)return;var m={to:MOD,t:t,at:stamp(),gq:true};S.msgs.push(m);var e=document.querySelector("#msgs .empty");if(e)e.remove();renderMsgs();toast("Sent to "+MOD);
  setTimeout(function(){m.read=true;try{showBanner(ME,t,MOD);sys(MOD+" asked a question from "+ME)}catch(x){}renderMsgs()},7000)};
 try{mark()}catch(e){}
}catch(e){}})();</script>'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    if 'tc-guestq' in t: print(name, 'already patched'); continue
    b = t.rindex('</body>'); open(P, 'w', encoding='utf-8').write(t[:b] + TAIL + t[b:]); print(name, 'patched')
