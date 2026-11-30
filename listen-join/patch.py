"""Live Table, listener view: when a chair is free, a "Join table" button sits
next to "Ask the host"; it takes the chair and switches to the guest view
(Gabriele 2026-11-30). Run after listener-ask/patch.py. Idempotent.
Usage: python3 listen-join/patch.py [live-table/timecapsule-live-table.html]"""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
f = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "live-table/timecapsule-live-table.html"
s = f.read_text()
A, B = "<!--listen-join-->", "<!--/listen-join-->"
if A in s:
    s = s[:s.index(A)] + s[s.index(B) + len(B):]
DICT = {"Ready to join?": ["Pronto per entrare?", "¿Listo para entrar?", "Έτοιμος να μπεις;"],
 "Show me at the table as": ["Mostrami al tavolo come", "Mostrarme en la mesa como", "Δείξε με στο τραπέζι ως"],
 "As myself": ["Con il mio nome", "Con mi nombre", "Με το όνομά μου"],
 "An alias": ["Un alias", "Un alias", "Ένα ψευδώνυμο"],
 "Only the host can see it's you.": ["Solo chi ospita sa che sei tu.", "Solo quien organiza sabe que eres tú.", "Μόνο ο οικοδεσπότης βλέπει ότι είσαι εσύ."],
 "Listen first and speak in turns. The host can mute anyone to keep the table calm.": ["Prima ascolta e parla a turno. Chi ospita può silenziare chiunque per mantenere il tavolo tranquillo.", "Primero escucha y habla por turnos. Quien organiza puede silenciar a cualquiera para mantener la calma.", "Πρώτα άκου και μίλα με τη σειρά σου. Ο οικοδεσπότης μπορεί να κλείσει το μικρόφωνο οποιουδήποτε για να μείνει ήρεμο το τραπέζι."],
 "Not now": ["Non ora", "Ahora no", "Όχι τώρα"],
 "Join the table": ["Entra al tavolo", "Unirse a la mesa", "Μπες στο τραπέζι"],
 "Mic": ["Microfono", "Micro", "Μικρόφωνο"], "Camera": ["Videocamera", "Cámara", "Κάμερα"],
 "Camera is off": ["Videocamera spenta", "Cámara apagada", "Η κάμερα είναι κλειστή"],
 "You keep listening while you get ready.": ["Continui ad ascoltare mentre ti prepari.", "Sigues escuchando mientras te preparas.", "Συνεχίζεις να ακούς όσο ετοιμάζεσαι."],
 "people talking with Gregory": ["persone parlano con Gregory", "personas hablan con Gregory", "άτομα μιλούν με τον Gregory"],
 "Join table": ["Siediti al tavolo", "Unirse a la mesa", "Μπες στο τραπέζι"],
 "chairs free": ["posti liberi", "sillas libres", "θέσεις ελεύθερες"],
 "1 chair free": ["1 posto libero", "1 silla libre", "1 θέση ελεύθερη"],
 "You took a chair. You're at the table now.": ["Hai preso un posto. Ora sei al tavolo.", "Tomaste una silla. Ya estás en la mesa.", "Πήρες μια θέση. Είσαι τώρα στο τραπέζι."]}
CSS = """<style>
.lbar .ljoin{height:40px;padding:0 18px;border-radius:12px;border:0;background:var(--teal,#2CC5C9);color:#0E1430;font:inherit;font-size:14px;font-weight:600;cursor:pointer;display:inline-flex;align-items:center;gap:8px}
/* one calm row: status on the left, actions on the right */
.lbar{max-width:720px!important}
.lbar .lrow{width:100%;box-sizing:border-box;justify-content:space-between!important;flex-wrap:nowrap!important;gap:16px!important;padding:12px 12px 12px 18px;border:1px solid var(--line,#2E3566);border-radius:16px;background:var(--surface,#20264A)}
.lbar .lon{display:grid!important;grid-template-columns:auto 1fr;column-gap:12px;row-gap:2px;align-items:center;min-width:0}
.lbar .lon svg{grid-row:span 2;width:22px!important;height:22px!important}
.lbar .lon>span{font-size:14.5px;font-weight:600;color:var(--fg,#EEF1FF)}
.lbar .lon small{font-size:12.5px}
.lbar .lon .lfree{color:var(--teal,#2CC5C9)}
.lbar .lbtns{display:flex;gap:10px;flex:none}.lbar .lbtns [hidden]{display:none!important}
.lbar .lbtns .lask,.lbar .lbtns .ljoin{height:42px}
@media(max-width:640px){.lbar .lrow{flex-wrap:wrap!important;padding:14px}.lbar .lbtns{width:100%}.lbar .lbtns>*{flex:1;justify-content:center}}
.lbar .ljoin[hidden]{display:none}
#ljs{position:fixed;inset:0;z-index:80;background:rgba(6,10,28,.62);display:grid;place-items:center;padding:16px;backdrop-filter:blur(3px)}
#ljs[hidden]{display:none}
#ljs .lc{position:relative;width:min(820px,100%);max-height:calc(100vh - 32px);overflow:auto;box-sizing:border-box;background:#1B2144;border:1px solid rgba(255,255,255,.1);border-radius:20px;box-shadow:0 30px 80px rgba(0,0,0,.6);padding:24px;display:grid;grid-template-columns:1.1fr 1fr;gap:24px;color:#E9ECF8}
#ljs .x{position:absolute;right:12px;top:10px;width:36px;height:36px;border:0;background:none;color:#9AA3C7;font-size:24px;cursor:pointer;border-radius:10px}
#ljs .x:hover{background:rgba(255,255,255,.07);color:#fff}
#ljs .pv{position:relative;aspect-ratio:4/3;border-radius:14px;overflow:hidden;background:radial-gradient(circle at 40% 30%,#3A4378,#151A38);display:grid;place-items:center}
#ljs .pv video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform:scaleX(-1)}
#ljs .pv .me{width:42%;max-width:150px;border-radius:50%;overflow:hidden}
#ljs .pv .me svg{display:block;width:100%;height:auto}
#ljs .pv.off video{display:none}
#ljs .pv .offt{display:none;position:absolute;bottom:44px;left:0;right:0;text-align:center;font-size:13px;color:#9AA3C7}
#ljs .pv.off .offt{display:block}
#ljs .pv .tag{position:absolute;left:10px;bottom:10px;background:rgba(0,0,0,.5);padding:3px 9px;border-radius:7px;font-size:12.5px}
#ljs .ctl{display:flex;justify-content:center;gap:10px;margin-top:12px}
#ljs .ctl button{height:40px;padding:0 16px;border-radius:12px;border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.06);color:#E9ECF8;font:inherit;font-size:13.5px;cursor:pointer}
#ljs .ctl button[aria-pressed=false]{background:rgba(255,92,92,.14);border-color:rgba(255,92,92,.4);color:#FFB3B3}
#ljs .ctl .jic{width:48px;height:48px;padding:0;border-radius:50%;display:grid;place-items:center}
#ljs .ctl .jic svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
#ljs .ctl .jic .sl{display:none}
#ljs .ctl .jic[aria-pressed=false] .sl{display:inline;stroke-width:2.2}
#ljs .lv{display:inline-flex;align-items:center;gap:6px;color:#3DDC97;font-size:12px;font-weight:600;letter-spacing:.06em}
#ljs .lv:before{content:"";width:7px;height:7px;border-radius:50%;background:#3DDC97}
#ljs h2{font-size:24px;margin:8px 0 6px}
#ljs .tt{font-size:15px;margin:0 0 4px}
#ljs .sub{font-size:13px;color:#9AA3C7;margin:0 0 16px}
#ljs .lab{font-size:13px;color:#C9CFF0;margin:0 0 8px}
#ljs .seg{display:flex;border:1px solid rgba(255,255,255,.14);border-radius:12px;padding:3px;gap:3px}
#ljs .seg button{flex:1;height:36px;border:0;border-radius:9px;background:none;color:#C9CFF0;font:inherit;font-size:13.5px;cursor:pointer}
#ljs .seg button[aria-pressed=true]{background:#E9ECF8;color:#151A38;font-weight:600}
#ljs .al{margin-top:10px}
#ljs .al input{box-sizing:border-box;width:100%;height:40px;border-radius:10px;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.04);color:#E9ECF8;font:inherit;font-size:14px;padding:0 12px}
#ljs .al small{display:block;margin-top:6px;font-size:12px;color:#9AA3C7}
#ljs .note{font-size:12.5px;color:#9AA3C7;margin:16px 0 0;line-height:1.5}
#ljs .ljacts{display:flex;gap:10px;margin-top:18px}
#ljs .ljacts button{flex:1;height:44px;border-radius:12px;font:inherit;font-size:14.5px;font-weight:600;cursor:pointer;border:1px solid rgba(255,255,255,.16);background:none;color:#E9ECF8}
#ljs .ljacts .go{background:var(--teal,#2CC5C9);border:0;color:#0E1430}
.nm small.alz{font-weight:400;opacity:.8}
@media(max-width:700px){#ljs{place-items:end center;padding:0}#ljs .lc{grid-template-columns:1fr;border-radius:20px 20px 0 0;max-height:92vh;gap:14px;padding:20px 16px}#ljs .pv{aspect-ratio:16/10}}
</style>"""
JS = """<script>(function(){
var SEATS=8;
function tr(x){return window.TCI18N&&TCI18N.t?TCI18N.t(x):x}
function free(){try{return SEATS-S.people.filter(function(p){return !p.out&&p.n!=="Gabriele"}).length}catch(e){return 0}}
function put(){var r=document.querySelector("#lbar .lrow");if(!r)return;var b=document.getElementById("ljoin");
  if(!b){var ask=document.getElementById("lask");r.insertAdjacentHTML("beforeend",'<div class="lbtns"></div>');var w=r.querySelector(".lbtns");if(ask)w.appendChild(ask);
    w.insertAdjacentHTML("beforeend",'<button type="button" class="ljoin" id="ljoin"><span>Join table</span></button>');b=document.getElementById("ljoin");
    var sm=r.querySelector(".lon small");if(sm)sm.insertAdjacentHTML("beforeend",'<span class="lfree" hidden></span>')}
  var n=free();b.hidden=n<1;/* a free chair: join and ask yourself; Ask the host only when the table is full */var ak=document.getElementById("lask");if(ak)ak.hidden=n>0;var fm=document.getElementById("lform");if(fm&&n>0)fm.hidden=true;var f=r.querySelector(".lfree");if(f){f.hidden=n<1;f.innerHTML=n===1?' · <span>1 chair free</span>':' · <span data-noi18n>'+n+'</span> <span>chairs free</span>'}}
var J={mic:true,cam:true,mode:"me",alias:"Quiet Heron",stream:null},ALIAS="";
function E(x){return String(x).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function face(){return J.mode==="alias"?'<svg viewBox="0 0 64 64"><rect width="64" height="64" fill="#7C5CFF"/><text x="32" y="42" text-anchor="middle" font-size="28" font-family="Sora,sans-serif" fill="#fff">'+E((J.alias||"A")[0].toUpperCase())+'</text></svg>':(typeof av==="function"?av("Gabriele"):"")}
function paint(){var pv=document.querySelector("#ljs .pv");if(!pv)return;pv.classList.toggle("off",!J.cam);
  pv.querySelector(".me").innerHTML=face();pv.querySelector(".tag").textContent=J.mode==="alias"?(J.alias||"Alias"):"Gabriele";
  document.querySelectorAll("#ljs [data-jc]").forEach(function(b){b.setAttribute("aria-pressed",J[b.dataset.jc])});
  document.querySelectorAll("#ljs [data-jm]").forEach(function(b){b.setAttribute("aria-pressed",b.dataset.jm===J.mode)});
  var al=document.querySelector("#ljs .al");if(al)al.hidden=J.mode!=="alias";
  if(J.stream){J.stream.getVideoTracks().forEach(function(t){t.enabled=J.cam});J.stream.getAudioTracks().forEach(function(t){t.enabled=J.mic})}}
function stopCam(){if(J.stream){J.stream.getTracks().forEach(function(t){t.stop()});J.stream=null}}
function openJ(){var n=0;try{n=S.people.filter(function(p){return !p.out&&p.n!=="Gabriele"&&p.n!=="Gregory"}).length}catch(e){}
  var w=document.getElementById("ljs");if(!w){document.body.insertAdjacentHTML("beforeend",'<div id="ljs" hidden role="dialog" aria-modal="true" aria-labelledby="ljsh"></div>');w=document.getElementById("ljs")}
  w.innerHTML='<div class="lc"><button type="button" class="x" data-jx aria-label="Close">×</button><div><div class="pv"><video id="ljv" autoplay playsinline muted></video><div class="me"></div><span class="offt"><span>Camera is off</span></span><span class="tag" data-noi18n></span></div>'+
   '<div class="ctl"><button type="button" class="jic" data-jc="mic" aria-label="'+E(tr("Mic"))+'" title="'+E(tr("Mic"))+'"><svg viewBox="0 0 24 24"><path d="M12 3a3 3 0 0 0-3 3v6a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3ZM5 11a7 7 0 0 0 14 0M12 18v3"/><path class="sl" d="M4 4l16 16"/></svg></button><button type="button" class="jic" data-jc="cam" aria-label="'+E(tr("Camera"))+'" title="'+E(tr("Camera"))+'"><svg viewBox="0 0 24 24"><path d="M3 7h12v10H3zM15 10l6-3v10l-6-3"/><path class="sl" d="M4 4l16 16"/></svg></button></div></div>'+
   '<div><span class="lv">LIVE</span><h2 id="ljsh">Ready to join?</h2><p class="tt" data-noi18n>Is free will an illusion?</p><p class="sub"><span data-noi18n>'+n+'</span> <span>people talking with Gregory</span></p>'+
   '<p class="lab">Show me at the table as</p><div class="seg"><button type="button" data-jm="me"><span>As myself</span></button><button type="button" data-jm="alias"><span>An alias</span></button></div>'+
   '<div class="al" hidden><input id="lja" maxlength="24" value="'+E(J.alias)+'" aria-label="Alias"><small>Only the host can see it&#39;s you.</small></div>'+
   '<p class="note"><span>Listen first and speak in turns. The host can mute anyone to keep the table calm.</span> <span>You keep listening while you get ready.</span></p>'+
   '<div class="ljacts"><button type="button" data-jx>Not now</button><button type="button" class="go" data-jgo>Join the table</button></div></div></div>';
  w.hidden=false;paint();var g=w.querySelector("[data-jgo]");if(g)g.focus();
  try{navigator.mediaDevices.getUserMedia({video:true,audio:true}).then(function(st){if(w.hidden){st.getTracks().forEach(function(t){t.stop()});return}J.stream=st;var v=document.getElementById("ljv");if(v){v.srcObject=st}paint()}).catch(function(){})}catch(e){}}
function closeJ(){var w=document.getElementById("ljs");if(w)w.hidden=true;stopCam()}
function label(){var t=document.querySelector('#stage .tile[data-n="Gabriele"] .nm');if(!t)return;var z=t.querySelector(".alz");
  if(ALIAS&&!z)t.querySelector("span").insertAdjacentHTML("afterend",'<small class="alz" data-noi18n> · '+E(ALIAS)+'</small>');else if(!ALIAS&&z)z.remove()}
function go(){var a=(J.mode==="alias"&&J.alias.trim())?J.alias.trim():"";closeJ();
  var g=document.querySelector('#roleSeg [data-role="guest"]');if(!g)return;g.click();
  try{S.myMic=J.mic;S.myCam=J.cam;if(typeof renderStage==="function")renderStage()}catch(e){}
  ALIAS=a;label();setTimeout(function(){if(typeof toast==="function")toast(tr("You took a chair. You're at the table now."))},30)}
var st=document.getElementById("stage");if(st)new MutationObserver(function(){if(ALIAS)label()}).observe(st,{childList:true,subtree:true});
document.addEventListener("input",function(e){if(e.target.id==="lja"){J.alias=e.target.value;paint()}});
document.addEventListener("keydown",function(e){var w=document.getElementById("ljs");if(e.key==="Escape"&&w&&!w.hidden)closeJ()});
document.addEventListener("click",function(e){
  var t=e.target.closest?e.target:null;if(!t)return;
  if(t.closest("#ljoin")){openJ();return}
  if(t.closest("[data-jx]")||t.id==="ljs"){closeJ();return}
  var c=t.closest("[data-jc]");if(c){J[c.dataset.jc]=!J[c.dataset.jc];paint();return}
  var m=t.closest("[data-jm]");if(m){J.mode=m.dataset.jm;paint();if(J.mode==="alias"){var i=document.getElementById("lja");if(i)i.focus()}return}
  if(t.closest("[data-jgo]")){go();return}
  if(t.closest('#roleSeg [data-role="lis"]')){ALIAS="";label()}
  if(e.target.closest&&e.target.closest("#roleSeg"))setTimeout(put,0)});
new MutationObserver(function(){if(document.getElementById("lbar"))put()}).observe(document.body,{attributes:true,attributeFilter:["class"]});var iv=setInterval(function(){if(document.getElementById("lbar")){put();clearInterval(iv)}},200);
})();</script>"""
d = '<script>(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,' + json.dumps(DICT, ensure_ascii=False) + ');</script>'
i = s.rindex("</body>")
s = s[:i] + A + CSS + d + JS + B + "\n" + s[i:]
f.write_text(s); print("patched", f)
