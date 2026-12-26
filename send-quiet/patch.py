"""Live Table, two small things (Gabriele 2026-12-20):
1. "The teal send button on chat I think it should only turn teal once I type something."
   The send button (Chat, and the same button in Notes) is quiet grey while its box is empty and
   turns teal as soon as there is something to send.
2. "The on screen messages on mobile maybe it should appear in the center of the screen."
   On phones the host's On screen message sits in the middle of the screen instead of at the top
   of the pictures. Computers are unchanged. The one-time swipe tip steps aside while a message is on screen.
Idempotent, marker "tc-sendquiet". Run after host-on-screen/, before lang-dormant/ and fouc/.
  python3 send-quiet/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
TAIL = '''<style id="tc-sendquiet">.send{transition:background .15s,color .15s}
.send.tc-idle{background:rgba(255,255,255,.07);color:var(--mute,#9AA3C7);box-shadow:inset 0 0 0 1px rgba(255,255,255,.1);cursor:default}
@media (max-width:640px){.qban{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);width:calc(100% - 32px);max-width:420px;z-index:35;padding:16px 18px;text-align:center;animation:tcqb .3s ease-out}
.qban p{font-size:17px}}
@keyframes tcqb{from{opacity:0;transform:translate(-50%,calc(-50% + 6px))}}
.qban:not([hidden])~.tc-htip{display:none}</style>
<script>(function(){try{
 function sync(){document.querySelectorAll(".inrow").forEach(function(r){var i=r.querySelector("input,textarea"),b=r.querySelector(".send");if(!i||!b)return;
  var idle=!String(i.value||"").trim();if(b.classList.contains("tc-idle")!==idle){b.classList.toggle("tc-idle",idle);b.setAttribute("aria-disabled",idle?"true":"false")}})}
 document.addEventListener("input",sync,true);document.addEventListener("click",function(){setTimeout(sync,0)},true);document.addEventListener("submit",function(){setTimeout(sync,0)},true);
 setInterval(sync,400);sync();
}catch(e){}})();</script>'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    if 'tc-sendquiet' in t: print(name, 'already patched'); continue
    b = t.rindex('</body>'); open(P, 'w', encoding='utf-8').write(t[:b] + TAIL + t[b:]); print(name, 'patched')
