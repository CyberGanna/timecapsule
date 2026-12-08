#!/usr/bin/env python3
"""After-the-table screens (library #save): a calm teal "Learn more" link on its own line under the serif
sub-line of the vote screen and of the two after-the-vote screens. It opens a small pop-up ON THE SAME SCREEN
("Preserve it, or let it go"), so nobody loses their place (Gabriele 2026-12-08; his text, made a bit more
inspiring). Closes with the X, Got it, Esc or a tap outside. EN/IT/ES (Greek paused). Idempotent.
Usage: python3 learn-more/patch.py   Run after preserve-vote/patch*.py, before fouc/.
Re-run after rebuilding the library page."""
import re, json
LIB = "library/timecapsule-library.html"
T = "Preserve it, or let it go"
P1 = "Often, when people sit together, something worth preserving emerges. On the rare day it doesn't, letting it go is a fine answer too."
P2A = "At the end of each table, everyone who took part answers one question:"
Q = "Is this conversation worth preserving?"   # already in the page dictionary
P2B = ("Those who say yes can have their contributions included in Conversations, alongside the transcript and video, joining a growing collection "
       "of ideas and perspectives, ready to inspire others and spark new conversations. "
       "It's also there for you to revisit and pick up again in a new round.")
P3 = ("And you stay in control of your words. You choose how you appear, as yourself or anonymously. "
      "If you prefer not to have your contribution included, you can leave it out. You can also change your choice "
      "whenever you need. Take part freely, knowing your privacy is always yours.")
D = {"Learn more": ["Scopri di più", "Más información"],
     T: ["Preservarla o lasciarla andare", "Preservarla o dejarla ir"],
     P1: ["Spesso, quando le persone si siedono insieme, emerge qualcosa che vale la pena preservare. Le rare volte in cui non succede, anche lasciarla andare è una buona risposta.",
          "A menudo, cuando la gente se sienta junta, surge algo que merece preservarse. Las raras veces en que no ocurre, dejarla ir también es una buena respuesta."],
     P2A: ["Alla fine di ogni tavolo, chi ha partecipato risponde a una sola domanda:",
           "Al final de cada mesa, quienes participaron responden a una sola pregunta:"],
     P2B: ["Chi dice sì può avere i propri contributi inclusi in Conversazioni, insieme alla trascrizione e al video, in una raccolta di idee e "
           "prospettive che cresce, pronta a ispirare altre persone e ad accendere nuove conversazioni. "
           "È lì anche per te, da rivedere e riprendere in un nuovo giro.",
           "Quienes dicen sí pueden tener sus aportaciones incluidas en Conversaciones, junto con la transcripción y el vídeo, en una colección de ideas y "
           "perspectivas que crece, lista para inspirar a otras personas y encender nuevas conversaciones. "
           "También está ahí para ti, para volver a ella y retomarla en una nueva ronda."],
     P3: ["E le tue parole restano nelle tue mani. Scegli come apparire, come te o in forma anonima. "
          "Se preferisci che il tuo contributo non sia incluso, puoi lasciarlo fuori. Puoi anche cambiare la tua scelta "
          "ogni volta che ne hai bisogno. Partecipa liberamente, sapendo che la tua privacy è sempre tua.",
          "Y tus palabras siguen en tus manos. Eliges cómo apareces, como tú o de forma anónima. "
          "Si prefieres que tu aportación no se incluya, puedes dejarla fuera. También puedes cambiar tu elección "
          "siempre que lo necesites. Participa con libertad, sabiendo que tu privacidad es siempre tuya."],
     "Got it": ["Ho capito", "Entendido"],
     "Close": ["Chiudi", "Cerrar"]}

CSS = """<style id="tc-learn-more">
#pvVote .pvq .tc-lm,#pvThanks .tl .tc-lm{display:inline-block;margin-top:12px;padding:4px 2px;background:none;border:0;cursor:pointer;font-family:Sora,system-ui,sans-serif;font-size:15px;font-weight:400;line-height:1.4;color:var(--teal,#17C3C8);text-decoration:none}
#pvVote .pvq .tc-lm:hover,#pvThanks .tl .tc-lm:hover{text-decoration:underline;text-underline-offset:3px}
.tc-lm:focus-visible,#tcLm button:focus-visible{outline:2px solid var(--teal,#17C3C8);outline-offset:3px;border-radius:6px}
#tcLm{position:fixed;inset:0;z-index:80;display:grid;place-items:center;padding:20px;background:rgba(6,8,20,.62);opacity:0;transition:opacity .18s ease}
#tcLm.on{opacity:1}
#tcLm[hidden]{display:none!important}
#tcLm .lmc{position:relative;width:100%;max-width:460px;max-height:calc(100dvh - 40px);overflow:auto;padding:30px 28px 24px;border-radius:18px;background:var(--surface,#232A55);border:1px solid rgba(238,241,255,.12);box-shadow:0 24px 60px rgba(0,0,0,.5);text-align:left;font-family:Sora,system-ui,sans-serif;transform:translateY(8px);transition:transform .18s ease}
#tcLm.on .lmc{transform:none}
#tcLm h2{margin:0 34px 14px 0;font-family:Sora,system-ui,sans-serif;font-size:20px;font-weight:600;line-height:1.25;letter-spacing:-.01em;color:var(--fg,#EEF1FF);text-transform:none}
#tcLm .lm1{margin:0 0 14px;font-family:Newsreader,Georgia,serif;font-size:19px;line-height:1.42;color:var(--fg,#EEF1FF)}
#tcLm .lm2{margin:0 0 12px;font-size:15px;font-weight:300;line-height:1.6;color:var(--soft,#C9CFF0)}
#tcLm .lm2:last-of-type{margin-bottom:22px}
#tcLm .lm2 b{font-weight:500;color:var(--fg,#EEF1FF)}
#tcLm .lmx{position:absolute;top:12px;right:12px;width:36px;height:36px;display:grid;place-items:center;background:none;border:0;border-radius:50%;color:var(--mute,#A9B0D6);font-size:22px;line-height:1;cursor:pointer}
#tcLm .lmok{display:block;margin-left:auto;padding:10px 20px;border-radius:999px;border:0;background:var(--teal,#17C3C8);color:#0B1026;font-family:inherit;font-size:14.5px;font-weight:600;cursor:pointer}
@media (prefers-reduced-motion:reduce){#tcLm,#tcLm .lmc{transition:none}}
</style>"""
JS = """<script id="tc-learn-more-js">(function(){
var last=null;
function sp(t){return '<span>'+t+'</span>'}
function box(){var b=document.getElementById("tcLm");if(b)return b;
 b=document.createElement("div");b.id="tcLm";b.hidden=true;
 b.innerHTML='<div class="lmc" role="dialog" aria-modal="true" aria-labelledby="tcLmT"><button type="button" class="lmx" aria-label="Close">×</button>'
  +'<h2 id="tcLmT">'+sp(__T__)+'</h2><p class="lm1">'+sp(__P1__)+'</p><p class="lm2">'+sp(__P2A__)+' <b>'+sp(__Q__)+'</b> '+sp(__P2B__)+'</p><p class="lm2">'+sp(__P3__)+'</p>'
  +'<button type="button" class="lmok">'+sp("Got it")+'</button></div>';
 document.body.appendChild(b);
 b.addEventListener("click",function(e){if(e.target===b||e.target.closest(".lmx,.lmok"))shut()});
 b.addEventListener("keydown",function(e){if(e.key!=="Tab")return;var f=b.querySelectorAll("button"),a=f[0],z=f[f.length-1];
  if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}});
 return b}
function open(from){var b=box();last=from;b.hidden=false;document.documentElement.style.overflow="hidden";
 requestAnimationFrame(function(){b.classList.add("on")});b.querySelector(".lmok").focus()}
function shut(){var b=document.getElementById("tcLm");if(!b||b.hidden)return;b.classList.remove("on");b.hidden=true;
 document.documentElement.style.overflow="";if(last&&document.contains(last))last.focus()}
document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest(".tc-lm");if(a){e.preventDefault();open(a)}});
document.addEventListener("keydown",function(e){if(e.key==="Escape")shut()});
window.addEventListener("hashchange",shut);
function add(){document.querySelectorAll("#pvVote .pvq,#pvThanks .tl").forEach(function(p){
 if(p.querySelector(".tc-lm"))return;
 p.insertAdjacentHTML("beforeend",'<br><button type="button" class="tc-lm" aria-haspopup="dialog"><span>Learn more</span></button>')})}
add();new MutationObserver(add).observe(document.body,{childList:true,subtree:true});
})();</script>"""
for k, v in (("__T__", T), ("__P1__", P1), ("__P2A__", P2A), ("__Q__", Q), ("__P2B__", P2B), ("__P3__", P3)):
    JS = JS.replace(k, json.dumps(v, ensure_ascii=False))

s = open(LIB, encoding="utf-8").read()
s = re.sub(r'<style id="tc-learn-more">.*?</style>', "", s, flags=re.S)
s = re.sub(r'<script id="tc-learn-more-js">.*?</script>', "", s, flags=re.S)
key = "window.TCI18N_DICT={"
assert key in s
for k, v in D.items():
    jk = json.dumps(k, ensure_ascii=False)
    if jk + ":[" in s:
        continue
    s = s.replace(key, key + jk + ":" + json.dumps(v, ensure_ascii=False) + ",", 1)
i = s.rfind("</body>"); s = s[:i] + CSS + JS + s[i:]
open(LIB, "w", encoding="utf-8").write(s); print("learn-more:", LIB)
