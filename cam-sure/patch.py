"""Live Table, host: a question before turning a guest's camera off, and the Remove pop-up shows on phones.
(Gabriele 2026-12-21: "The mute camera should have are you sure too. Should be explained that I can turn it
off but not back on. The remove button doesn't work")
- Camera button in the host's People tab: "Turn off Mia's camera?" with the line "You can turn it off, but
  only Mia can turn it back on." and Keep it on / Turn off. Keep it on is focused first; Escape or a tap
  outside means Keep it on. A camera that is already off is not asked about.
- Remove: on phones the "Remove Mia from the table?" pop-up opened BEHIND the side panel (panel z-index 90,
  pop-up 50), so the button seemed dead. The pop-up now sits above the panel.
Idempotent, marker "tc-camsure". Run after people-cam-off/ and leave-sure/, before lang-dormant/ and fouc/.
  python3 cam-sure/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
TAIL = '''<style id="tc-camsure">html #scrim{z-index:120}html #tc-ls{z-index:125}
#tc-cs{position:fixed;inset:0;z-index:125;display:flex;align-items:center;justify-content:center;padding:20px;background:rgba(10,14,34,.72)}
#tc-cs[hidden]{display:none!important}
#tc-cs .c{width:100%;max-width:360px;background:var(--surface,#20264A);border:1px solid var(--line,#2E3566);border-radius:18px;padding:22px 20px 18px;text-align:center;box-shadow:0 20px 60px rgba(0,0,0,.45)}
#tc-cs h2{margin:0 0 8px;font-size:20px;font-weight:600;color:var(--fg,#EEF1FF)}
#tc-cs p{margin:0;font-size:15px;line-height:1.45;color:var(--soft,#C9CEEA)}
#tc-cs .b{display:flex;gap:10px;margin-top:18px}
#tc-cs .b button{flex:1;height:46px;border-radius:12px;font:inherit;font-size:15px;font-weight:600;cursor:pointer}
#tc-cs .no{border:1px solid var(--line,#2E3566);background:none;color:var(--fg,#EEF1FF)}
#tc-cs .go{border:0;background:#1BC3C7;color:#0B1430}
#tc-cs button:focus-visible{outline:2px solid #2CC5C9;outline-offset:2px}</style>
<script>(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,{"Turn off {n}'s camera?":["Spegnere la videocamera di {n}?","¿Apagar la cámara de {n}?"],"You can turn it off, but only {n} can turn it back on.":["Puoi spegnerla, ma solo {n} può riaccenderla.","Puedes apagarla, pero solo {n} puede volver a encenderla."],"Keep it on":["Lasciala accesa","Dejarla encendida"],"Turn off":["Spegni","Apagar"]});
(function(){try{
 function T(s){try{return typeof window.tr==="function"?window.tr(s):s}catch(e){return s}}
 var ov=document.createElement("div");ov.id="tc-cs";ov.hidden=true;
 ov.innerHTML='<div class="c" role="dialog" aria-modal="true" aria-labelledby="tc-csh"><h2 id="tc-csh"></h2><p></p><div class="b"><button type="button" class="no"></button><button type="button" class="go"></button></div></div>';
 document.body.appendChild(ov);
 var h=ov.querySelector("h2"),p=ov.querySelector("p"),no=ov.querySelector(".no"),go=ov.querySelector(".go"),name=null;
 function close(){ov.hidden=true;var n=name;name=null;if(n){var b=document.querySelector('.pp [data-a="cam"][data-n="'+n.replace(/"/g,"")+'"]');if(b)b.focus()}}
 no.addEventListener("click",close);
 ov.addEventListener("click",function(e){if(e.target===ov)close()});
 document.addEventListener("keydown",function(e){if(ov.hidden)return;if(e.key==="Escape"){e.preventDefault();close()}
  else if(e.key==="Tab"){e.preventDefault();(document.activeElement===no?go:no).focus()}});
 go.addEventListener("click",function(){var n=name;ov.hidden=true;name=null;if(n&&typeof act==="function")act("cam",n)});
 window.addEventListener("click",function(e){
  var t=e.target;if(!t||!t.closest)return;var b=t.closest('[data-a="cam"]');if(!b||b.classList.contains("off"))return;
  e.preventDefault();e.stopImmediatePropagation();name=b.dataset.n;
  h.textContent=T("Turn off {n}'s camera?").replace("{n}",name);
  p.textContent=T("You can turn it off, but only {n} can turn it back on.").split("{n}").join(name);
  no.textContent=T("Keep it on");go.textContent=T("Turn off");ov.hidden=false;no.focus();
 },true);
}catch(e){}})();</script>'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    if 'tc-camsure' in t: print(name, 'already patched'); continue
    b = t.rindex('</body>'); open(P, 'w', encoding='utf-8').write(t[:b] + TAIL + t[b:]); print(name, 'patched')
