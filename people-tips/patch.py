"""Live Table, People tab: a small tooltip on hover (or keyboard focus) explains each icon on a row
(Gabriele 2026-12-20: "add hovering tool tip on icons to explain"): microphone, camera, Chat, Remove.
One shared bubble, placed above the icon and kept inside the window; not shown on touch screens.
Idempotent, marker "tc-pptip". Run after people-mic-cam/patch.py, before lang-dormant/ and fouc/.
  python3 people-tips/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
TAIL = '''<style id="tc-pptip">.pptip{position:fixed;z-index:200;left:0;top:0;max-width:220px;padding:7px 10px;border-radius:9px;background:#0E1430;color:#fff;font:500 12.5px/1.35 Sora,system-ui,sans-serif;box-shadow:0 6px 18px rgba(0,0,0,.4);pointer-events:none;opacity:0;transition:opacity .12s}
.pptip.on{opacity:1}</style>
<script>(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,{"Your microphone is on":["Il tuo microfono è acceso","Tu micrófono está encendido"],"Your microphone is off":["Il tuo microfono è spento","Tu micrófono está apagado"],"Your camera is on":["La tua videocamera è accesa","Tu cámara está encendida"],"Your camera is off":["La tua videocamera è spenta","Tu cámara está apagada"]});
(function(){
 if(!window.matchMedia||!matchMedia("(hover:hover)").matches)return;
 var tip=document.createElement("div");tip.className="pptip";tip.setAttribute("role","tooltip");document.body.appendChild(tip);var cur=null;
 function text(el){var row=el.closest(".pp"),nm=row?row.querySelector(".i div"):null,me=false,n=el.dataset.n||"";
  if(!n&&nm){n=(nm.firstChild&&nm.firstChild.textContent||"").trim();me=(n==="You")}
  var a=el.dataset.a;
  if(a==="mute")return el.classList.contains("on")?n+" is muted. Click to let them speak again.":"Mute "+n+"'s microphone";
  if(a==="msg")return "Chat with "+n+" privately";
  if(a==="out")return "Remove "+n+" from the table";
  var l=el.getAttribute("aria-label")||el.getAttribute("title")||"",off=/off$/.test(l),mic=/^Micro/.test(l);
  if(me)return "Your "+(mic?"microphone":"camera")+" is "+(off?"off":"on");
  return n+"'s "+(mic?"microphone":"camera")+" is "+(off?"off":"on")}
 function show(el){cur=el;if(el.hasAttribute("title")){el.removeAttribute("title")}
  var t=text(el);try{if(typeof window.tr==="function")t=window.tr(t)}catch(e){}
  tip.textContent=t;var r=el.getBoundingClientRect(),w=tip.offsetWidth,h=tip.offsetHeight;
  var x=Math.min(Math.max(8,r.left+r.width/2-w/2),innerWidth-w-8),y=r.top-h-8;if(y<8)y=r.bottom+8;
  tip.style.transform="translate("+Math.round(x)+"px,"+Math.round(y)+"px)";tip.classList.add("on")}
 function hide(){cur=null;tip.classList.remove("on")}
 function pick(e){return e.target&&e.target.closest?e.target.closest(".pp .act,.pp .ppm"):null}
 document.addEventListener("mouseover",function(e){var el=pick(e);if(el){if(el!==cur)show(el)}else if(cur)hide()});
 document.addEventListener("focusin",function(e){var el=pick(e);if(el)show(el)});
 document.addEventListener("focusout",hide);document.addEventListener("click",hide,true);document.addEventListener("scroll",hide,true);
})();</script>'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    if 'tc-pptip' in t: print(name, 'already patched'); continue
    assert 'tc-ppmc' in t, name + ': run people-mic-cam/patch.py first'
    b = t.rindex('</body>'); open(P, 'w', encoding='utf-8').write(t[:b] + TAIL + t[b:]); print(name, 'patched')
