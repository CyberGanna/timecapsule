"""Live Table: "You're muted" on your own tile when you talk while your microphone is off
(Gabriele 2026-12-20, "Go with the rest"). Only you see it; it fades after a few seconds and
does not come back for 20 seconds. No new button.
It listens only while you are muted, and only where the browser already has microphone permission
(it never asks for permission itself); the listening stops as soon as you unmute. Nothing is sent anywhere.
Prototype: add #mutedhint to the address to see it without a microphone.
Idempotent, marker "tc-mutedhint". Run after the other Live Table patches, before lang-dormant/ and fouc/.
  python3 muted-hint/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
TAIL = '''<style id="tc-mutedhint">.tile .mhint{z-index:4;position:absolute;left:50%;bottom:44px;transform:translateX(-50%);padding:6px 12px;border-radius:999px;background:rgba(14,20,48,.92);color:#fff;font:600 13px/1.2 Sora,system-ui,sans-serif;white-space:nowrap;box-shadow:0 6px 18px rgba(0,0,0,.35);pointer-events:none;animation:tcmh .18s ease-out}
@keyframes tcmh{from{opacity:0;transform:translate(-50%,4px)}to{opacity:1;transform:translate(-50%,0)}}
@media (prefers-reduced-motion:reduce){.tile .mhint{animation:none}}</style>
<script>(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,{"You're muted":["Hai il microfono spento","Tienes el micrófono apagado"]});
(function(){try{
 var until=0,quiet=0,stream=null,ctx=null,an=null,buf=null,loud=0,busy=false;
 function T(s){try{return typeof window.tr==="function"?window.tr(s):s}catch(e){return s}}
 function mine(){var t=null;document.querySelectorAll("#stage .tile").forEach(function(x){if(x.dataset.n===ME)t=x});return t}
 function paint(){var t=mine();if(!t)return;var h=t.querySelector(".mhint"),on=Date.now()<until&&!S.myMic;
  if(on&&!h){h=document.createElement("span");h.className="mhint";h.setAttribute("role","status");h.textContent=T("You're muted");t.appendChild(h)}
  if(!on&&h)h.remove()}
 function fire(){var now=Date.now();if(now<quiet||S.myMic)return;until=now+4000;quiet=now+20000;paint();setTimeout(paint,4100)}
 window.tcMutedHint=fire;
 function stop(){if(stream){stream.getTracks().forEach(function(t){t.stop()});stream=null}if(ctx){try{ctx.close()}catch(e){}ctx=null}an=null;loud=0}
 function start(){
  /* the real call already holds the microphone: a second listener can cut it off on iPhones */
  if(document.documentElement.classList.contains("real"))return;
  if(busy||stream||!navigator.permissions||!navigator.mediaDevices)return;busy=true;
  navigator.permissions.query({name:"microphone"}).then(function(p){
   if(p.state!=="granted"||S.myMic){busy=false;return}
   return navigator.mediaDevices.getUserMedia({audio:true}).then(function(s){
    busy=false;if(S.myMic){s.getTracks().forEach(function(t){t.stop()});return}
    stream=s;ctx=new (window.AudioContext||window.webkitAudioContext)();an=ctx.createAnalyser();an.fftSize=512;buf=new Uint8Array(an.fftSize);ctx.createMediaStreamSource(s).connect(an)})
  }).catch(function(){busy=false});
 }
 function level(){if(!an)return 0;an.getByteTimeDomainData(buf);var s=0;for(var i=0;i<buf.length;i++){var v=(buf[i]-128)/128;s+=v*v}return Math.sqrt(s/buf.length)}
 setInterval(function(){
  if(S.myMic){if(stream)stop();if(until){until=0;paint()}return}
  start();
  if(an){if(level()>0.06){loud++;if(loud>=3)fire()}else loud=0}
 },200);
 var demo=/[#&]mutedhint\\b/.test(location.hash),was=S.myMic;
 if(demo)setInterval(function(){if(was&&!S.myMic)setTimeout(fire,1500);was=S.myMic},300);
 var st=document.getElementById("stage");if(st)new MutationObserver(paint).observe(st,{childList:true});
}catch(e){}})();</script>'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    if 'tc-mutedhint' in t: print(name, 'already patched'); continue
    b = t.rindex('</body>'); open(P, 'w', encoding='utf-8').write(t[:b] + TAIL + t[b:]); print(name, 'patched')
