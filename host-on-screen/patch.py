"""Live Table Chat: NO question system; the host has "On screen" instead (Gabriele 2026-12-20: "The host
can just copy and paste a question of a user. He doesn't need a whole complicated system.").
- What a guest or a listener sends to the host is an ordinary private message. In the host's Chat it
  shows as an incoming bubble ("Lena · Listener · only to you"). No gold card, no Later, no Saved for
  later, no Ask the table, no "can put it to the table" line.
- The host's To menu has a host-only choice "On screen" under "Everyone at the table". A message sent
  there shows to the whole table over the video for a few seconds; the host can paste a guest's
  question into it. A quiet line under the box says so while it is selected.
- The line at the top of Chat is the same for everyone again.
- Listener bar wording (Gabriele: "Listener button should say: Send message to host (No Ask)"): button
  "Send message to host", "Your message to the host", "Only the host sees it. One message every 10
  minutes.", "Message sent to the host. You can send another in 10 minutes." (WORDS below, applied to the
  pages and to listener-ask/ sources).
Replaces renderQin and REMOVES the earlier blocks tc-hostline, tc-laterplace and tc-guestq/tc-guestq2
(folders host-chat-line/, later-in-place/, guest-question/ are gone). Idempotent, marker "tc-onscreen".
Run after private-chat/ and notes-simple/, before lang-dormant/ and fouc/.
  python3 host-on-screen/patch.py
"""
import os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
OLD = [re.compile(r'<script id="tc-hostline">.*?</script>', re.S),
       re.compile(r'<style id="tc-laterplace">.*?</style>\s*<script>.*?</script>', re.S),
       re.compile(r'<style id="tc-guestq2?">.*?</style>\s*<script>.*?</script>', re.S)]
WORDS = [(">Ask the host</button>", ">Send message to host</button>"),
         ("<small>Your question to the host</small>", "<small>Your message to the host</small>"),
         ("The host decides if it reaches the table. One question every 10 minutes.", "Only the host sees it. One message every 10 minutes."),
         ("Question sent to the host.", "Message sent to the host."),
         ("You can ask again in 10 minutes.", "You can send another in 10 minutes.")]
TAIL = '''<style id="tc-onscreen">#qin .bub.in{align-self:flex-start;background:var(--raise);color:var(--fg);border-radius:14px 14px 14px 4px;user-select:text;-webkit-user-select:text}
#qin .bub.in small{opacity:1;color:var(--mute)}#qin .bub.in small b{color:var(--soft);font-weight:600}
.bub.os{background:#0E1430;border:1px solid rgba(242,193,78,.5)}.bub.os small{color:var(--gold);opacity:1}
.oshint{font-size:12px;line-height:1.4;color:var(--mute);margin-top:-2px}.oshint[hidden]{display:none}</style>
<script>(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,{"On screen":["Sullo schermo","En pantalla"],"Shows over the video for the whole table.":["Appare sopra il video per tutto il tavolo.","Aparece sobre el vídeo para toda la mesa."],"Shown on screen":["Mostrato sullo schermo","Mostrado en pantalla"],"only to you":["solo a te","solo a ti"],"Send message to host":["Invia un messaggio all'host","Enviar mensaje al anfitrión"],"Your message to the host":["Il tuo messaggio per l'host","Tu mensaje para el anfitrión"],"Only the host sees it. One message every 10 minutes.":["Lo vede solo l'host. Un messaggio ogni 10 minuti.","Solo lo ve el anfitrión. Un mensaje cada 10 minutos."],"Message sent to the host.":["Messaggio inviato all'host.","Mensaje enviado al anfitrión."],"You can send another in 10 minutes.":["Puoi inviarne un altro tra 10 minuti.","Puedes enviar otro en 10 minutos."]});
(function(){try{
 if(typeof renderQin!=="function"||typeof renderTo!=="function"||typeof send!=="function"||typeof renderMsgs!=="function")return;
 var OS="__screen",box=document.getElementById("qin"),sel=document.getElementById("to"),form=document.getElementById("compose"),msgs=document.getElementById("msgs");if(!box||!sel||!form||!msgs)return;
 var T=function(s){try{return typeof window.tr==="function"?window.tr(s):s}catch(e){return s}};
 var E=function(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")};
 var hint=document.createElement("div");hint.className="oshint";hint.hidden=true;form.appendChild(hint);
 renderQin=function(){
  if(S.later&&S.later.length)S.later.splice(0).reverse().forEach(function(x){S.questions.push(x)});
  var q=S.role==="mod"?S.questions:[];
  box.innerHTML=q.map(function(x){return '<div class="bub in"><small><b>'+E(x.from)+'</b>'+(x.lis?' · <span class="lisq">Listener</span>':'')+' · '+T("only to you")+' · '+E(x.at)+'</small>'+E(x.t)+'</div>'}).join("");
  if(S.role==="mod"&&S.tab==="msg")q.forEach(function(x){x.seen=true});
  var n=q.filter(function(x){return !x.seen}).length,qn=document.getElementById("qn");if(qn){qn.hidden=!n;qn.textContent=n}
  if(q.length){var e=document.querySelector("#msgs .empty");if(e)e.remove()}};
 function mark(){var host=S.role==="mod";
  if(host&&!sel.querySelector('option[value="'+OS+'"]')){var o=document.createElement("option");o.value=OS;o.textContent=T("On screen");sel.insertBefore(o,sel.options[1]||null)}
  if(!host&&S.to===OS)S.to="all";
  if(host&&S.to===OS)sel.value=OS;
  var on=host&&sel.value===OS;hint.hidden=!on;if(on)hint.textContent=T("Shows over the video for the whole table.")}
 function deco(){var bubs=[].filter.call(msgs.children,function(c){return c.classList.contains("bub")});
  bubs.forEach(function(b,i){var m=S.msgs[i];if(!m)return;
   if(m.gq&&S.role!=="guest")b.hidden=true;
   if(m.os){b.classList.add("os");if(S.role!=="mod")b.hidden=true;var s=b.querySelector("small");if(s)s.textContent=T("On screen")+" \\u00b7 "+m.at}})}
 var rt=renderTo;renderTo=function(){if(S.to===ME)S.to="all";var r=rt.apply(this,arguments);try{mark();deco()}catch(e){}return r};
 var rm=renderMsgs;renderMsgs=function(){var r=rm.apply(this,arguments);try{deco()}catch(e){}return r};
 sel.addEventListener("change",function(){try{mark();deco()}catch(e){}});
 function banner(t){var b=document.getElementById("qban");if(!b)return;b.innerHTML='<small data-noi18n>'+E(MOD)+' \\u00b7 Host</small><p>'+E(t)+'</p>';b.hidden=false;try{clearTimeout(showBanner.t)}catch(e){}showBanner.t=setTimeout(function(){b.hidden=true},9000)}
 var s0=send;send=function(t){
  if(S.role==="mod"&&sel.value===OS){t=String(t||"").trim();if(!t)return;S.msgs.push({to:"all",t:t,at:stamp(),os:true});var e=document.querySelector("#msgs .empty");if(e)e.remove();renderMsgs();banner(t);toast(T("Shown on screen"));return}
  var to=sel.value,n0=S.msgs.length,r=s0.apply(this,arguments);
  if(S.role==="guest"&&to===MOD&&S.msgs.length>n0){var m=S.msgs[S.msgs.length-1];m.gq=true;S.questions.push({from:ME,at:m.at,t:m.t})}
  return r};
 try{renderQin();mark()}catch(e){}
}catch(e){}})();</script>'''
import glob
for P in [os.path.join(R, n) for n in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html')] + glob.glob(os.path.join(R, '..', 'listener-ask', '*.*')):
    try: t = open(P, encoding='utf-8').read()
    except Exception: continue
    t2 = t
    for a, b in WORDS: t2 = t2.replace(a, b)
    if t2 != t: open(P, 'w', encoding='utf-8').write(t2); print(os.path.basename(P), 'listener wording updated')
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    if 'tc-onscreen' in t: print(name, 'already patched'); continue
    n = 0
    for rx in OLD:
        t, k = rx.subn('', t); n += k
    b = t.rindex('</body>'); open(P, 'w', encoding='utf-8').write(t[:b] + TAIL + t[b:]); print(name, 'patched; old blocks removed:', n)
