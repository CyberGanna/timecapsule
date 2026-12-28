"""Live Table: a soft harp sound when someone joins the table (Gabriele 2026-12-27 9:08 PM ET:
"Probably need a sound for when people are joining" and "A harp sound maybe?").
Four plucked notes going up (C E G C), made in the browser, no sound file. Quiet, a little over a second.
9:12 PM ET: "lower tone harp. a bit softer": one octave lower (from middle C), quieter, gentler start.
window.SDSJoinSound() plays it. The real table (live-real.js) calls it when a person takes a chair after
you joined; listeners make no sound. The sample page plays it when a picture is added (try it with #grow).
The browser only lets a page make sound after a first tap or key, so the first tap wakes the sound up.
9:15 PM ET: "could the host mute it?": the host has a "Join sound" switch at the right end of the People tab's
top line; off silences the harp for the whole table (the real table tells everyone, also who joins later).
Idempotent, marker "tc-joinsound". Both live-table/*.html, before lang-dormant/ and fouc/.
  python3 join-sound/patch.py
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JS = r'''<style id="tc-joinsound-css">html .panel #p-pp .phead{display:flex;align-items:center;justify-content:space-between;gap:12px}
html .panel .tc-js{display:inline-flex;align-items:center;gap:8px;font-size:13px;color:var(--soft,#B9C0DE);cursor:pointer;white-space:nowrap}
html .panel .tc-js[hidden]{display:none}
html .panel .tc-js button{position:relative;width:34px;height:20px;border-radius:10px;border:0;padding:0;background:rgba(255,255,255,.18);cursor:pointer;transition:background .15s}
html .panel .tc-js button i{position:absolute;top:2px;left:2px;width:16px;height:16px;border-radius:50%;background:#fff;transition:transform .15s}
html .panel .tc-js button[aria-checked="true"]{background:#2CC5C9}
html .panel .tc-js button[aria-checked="true"] i{transform:translateX(14px)}
html .panel .tc-js button:focus-visible{outline:2px solid #2CC5C9;outline-offset:2px}</style>
<script id="tc-joinsound">/* join-sound: harp when someone joins */
(function(){
  var ctx=null,last=0;
  function wake(){try{if(!ctx){var C=window.AudioContext||window.webkitAudioContext;if(!C)return;ctx=new C()}if(ctx.state==="suspended")ctx.resume()}catch(e){}}
  ["pointerdown","keydown","touchend"].forEach(function(ev){document.addEventListener(ev,wake,{capture:true,passive:true})});
  function pluck(f,t,v){
    var g=ctx.createGain();g.gain.setValueAtTime(0.0001,t);g.gain.exponentialRampToValueAtTime(v,t+0.014);g.gain.exponentialRampToValueAtTime(0.0001,t+1.3);g.connect(ctx.destination);
    [["triangle",1,1],["sine",2,0.22],["sine",3,0.05]].forEach(function(p){
      var o=ctx.createOscillator(),pg=ctx.createGain();o.type=p[0];o.frequency.value=f*p[1];pg.gain.value=p[2];o.connect(pg);pg.connect(g);o.start(t);o.stop(t+1.35)});
  }
  window.SDSJoinSound=function(){
    try{if(window.SDSJoinOff)return;wake();if(!ctx||ctx.state!=="running")return;var n=Date.now();if(n-last<1500)return;last=n;
      var t=ctx.currentTime+0.02;[261.63,329.63,392.00,523.25].forEach(function(f,i){pluck(f,t+i*0.095,0.055)})}catch(e){}
  };
  /* the host's switch: "Join sound" at the right end of the People tab's top line, host only */
  (function(){
    var ph=document.getElementById("pphead");if(!ph||!ph.parentNode)return;var bar=ph.parentNode;
    var w=document.createElement("label");w.className="tc-js";w.hidden=true;
    w.innerHTML='<span>Join sound</span><button type="button" role="switch" aria-checked="true" aria-label="Join sound"><i></i></button>';
    bar.appendChild(w);var b=w.querySelector("button");
    b.addEventListener("click",function(){var on=b.getAttribute("aria-checked")!=="true";b.setAttribute("aria-checked",on?"true":"false");window.SDSJoinOff=!on;
      try{window.dispatchEvent(new CustomEvent("sds-joinsound",{detail:{on:on}}))}catch(e){}});
    function host(){try{return typeof S!=="undefined"&&S&&S.role==="mod"}catch(e){return false}}
    function see(){var h=host();if(w.hidden===h)w.hidden=!h}
    see();setInterval(see,700);
  })();
  if(/-real(\.html)?$/.test(location.pathname))return; /* the real table calls it itself */
  var st=document.getElementById("stage");if(!st||!window.MutationObserver)return;
  var seen=-1,ready=false;setTimeout(function(){ready=true;seen=st.querySelectorAll(".tile").length},3000);
  new MutationObserver(function(){if(!ready)return;var c=st.querySelectorAll(".tile").length;if(c>seen&&seen>0)window.SDSJoinSound();seen=c}).observe(st,{childList:true});
})();</script>'''
RX = re.compile(r'(<style id="tc-joinsound-css">.*?</style>\s*)?<script id="tc-joinsound">.*?</script>', re.S)
for name in ("timecapsule-live-table.html", "timecapsule-live-table-real.html"):
    p = os.path.join(ROOT, "live-table", name); t = open(p, encoding="utf8").read(); o = t
    if RX.search(t): t = RX.sub(lambda m: JS, t, 1)
    else: i = t.rfind("</body>"); assert i > 0; t = t[:i] + JS + "\n" + t[i:]
    if t != o: open(p, "w", encoding="utf8").write(t); print(name, "patched")
    else: print(name, "already patched")
