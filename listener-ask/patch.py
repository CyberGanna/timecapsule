# Live Table: listeners can send ONE written question to the host every 10 minutes
# (Gabriele 2026-11-28, decision "Yes, for all listened tables"). Listeners stay
# otherwise silent: no mic, camera, hand, chat or notes. The question lands in the
# host's question list marked "Listener"; the host decides (Ask the table / Later).
# Prototype: "View as" gets a third option, Listener. Re-run after rebuilding the
# Live Table (and after later-questions/patch.py). Idempotent.
import pathlib, sys, json
root = pathlib.Path(__file__).resolve().parent.parent
f = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "live-table/timecapsule-live-table.html"
s = f.read_text()
A, B = "<!--listener-ask-->", "<!--/listener-ask-->"
if A in s:
    e = s.index(B) + len(B)
    if s[e:e+1] == "\n": e += 1
    s = s[:s.index(A)] + s[e:]
DICT = {
 "Listener": ["Ascoltatore", "Oyente", "Ακροατής"],
 "You're listening": ["Stai ascoltando", "Estás escuchando", "Ακούς"],
 "about 15 seconds behind live": ["circa 15 secondi dopo la diretta", "unos 15 segundos después del directo", "περίπου 15 δευτερόλεπτα μετά τη ζωντανή μετάδοση"],
 "Ask the host": ["Chiedi a chi ospita", "Pregunta a quien organiza", "Ρώτα τον οικοδεσπότη"],
 "Stop listening": ["Smetti di ascoltare", "Dejar de escuchar", "Σταμάτα να ακούς"],
 "Your question to the host": ["La tua domanda per chi ospita", "Tu pregunta para quien organiza", "Η ερώτησή σου στον οικοδεσπότη"],
 "Only the host sees it. One message every 10 minutes.": ["Chi ospita decide se portarla al tavolo. Una domanda ogni 10 minuti.", "Quien organiza decide si llega a la mesa. Una pregunta cada 10 minutos.", "Ο οικοδεσπότης αποφασίζει αν θα φτάσει στο τραπέζι. Μία ερώτηση κάθε 10 λεπτά."],
 "Send": ["Invia", "Enviar", "Αποστολή"],
 "Cancel": ["Annulla", "Cancelar", "Ακύρωση"],
 "Message sent to the host.": ["Domanda inviata a chi ospita.", "Pregunta enviada a quien organiza.", "Η ερώτηση στάλθηκε στον οικοδεσπότη."],
 "You can send another in 10 minutes.": ["Puoi chiedere di nuovo tra 10 minuti.", "Puedes preguntar de nuevo en 10 minutos.", "Μπορείς να ρωτήσεις ξανά σε 10 λεπτά."],
 "Now listening, as a listener": ["Ora ascolti, come ascoltatore", "Ahora escuchas, como oyente", "Τώρα ακούς, ως ακροατής"],
}
if '"Your question to the host":' not in s:
    s = s.replace('window.TCI18N_DICT={', 'window.TCI18N_DICT=' + '{' + json.dumps(DICT, ensure_ascii=False)[1:-1] + ',', 1)
# role switch: third option
old = '<button type="button" data-role="mod" aria-pressed="false">Host</button></span>'
if 'data-role="lis"' not in s:
    assert s.count(old) == 1
    s = s.replace(old, '<button type="button" data-role="mod" aria-pressed="false">Host</button><button type="button" data-role="lis" aria-pressed="false">Listener</button></span>')
# host's list: mark listener questions
for a, b in [('<small>Question from ${x.from} · ${x.at}</small>', '<small>Question from ${x.from}${x.lis?` · <span class="lisq">Listener</span>`:""} · ${x.at}</small>'),
             ('<div class="ql"><small>${x.from} · ${x.at}</small>', '<div class="ql"><small>${x.from}${x.lis?` · <span class="lisq">Listener</span>`:""} · ${x.at}</small>')]:
    if b not in s:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
HTML = r"""<style>
.lisq{color:var(--teal,#2CC5C9);font-weight:600}
.lbar{display:none;flex-direction:column;align-items:center;gap:10px;width:100%;max-width:560px;margin:0 auto}
.lbar .lrow{display:flex;align-items:center;justify-content:center;gap:12px;flex-wrap:wrap}
.lbar .lon{display:inline-flex;align-items:center;gap:8px;font-size:13.5px;color:var(--soft,#C9CEEA)}
.lbar .lon svg{width:18px;height:18px;color:var(--teal,#2CC5C9)}
.lbar .lon small{color:var(--mute,#8E95BE);font-size:12.5px}
.lbar .lask{height:40px;padding:0 18px;border-radius:12px;border:1px solid var(--teal,#2CC5C9);background:none;color:var(--teal,#2CC5C9);font:inherit;font-size:14px;font-weight:500;cursor:pointer}
.lbar .lask[disabled]{border-color:var(--line,#2E3566);color:var(--mute,#8E95BE);cursor:default}
.lbar form{width:100%;display:grid;gap:8px;border:1px solid var(--line,#2E3566);border-radius:14px;padding:12px;background:var(--surface,#20264A)}
.lbar form[hidden]{display:none}
.lbar textarea{width:100%;box-sizing:border-box;min-height:64px;resize:vertical;border-radius:10px;border:1px solid var(--line,#2E3566);background:var(--raise,#252B52);color:var(--fg,#EEF1FF);font:inherit;font-size:14px;padding:10px}
.lbar textarea:focus{outline:2px solid var(--teal,#2CC5C9);outline-offset:1px}
.lbar form small{font-size:12px;color:var(--mute,#8E95BE)}
.lbar .lact{display:flex;justify-content:flex-end;gap:14px;align-items:center}
.lbar .lact button{height:34px;padding:0 16px;border-radius:10px;font:inherit;font-size:13.5px;cursor:pointer}
.lbar .lact .lno{background:none;border:0;color:var(--soft,#C9CEEA)}
.lbar .lact .lgo{background:var(--teal,#2CC5C9);border:0;color:#0E1430;font-weight:500}
.lbar .lsent{font-size:13px;color:var(--soft,#C9CEEA);text-align:center}
body.lis .lbar{display:flex}
body.lis .lctl{display:none!important}
body.lis .tile[data-n="Gabriele"]{display:none!important}
body.lis .tab[data-tab="msg"],body.lis .tab[data-tab="notes"]{display:none}
</style><script>
(function(){
var HP='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="5" height="7" rx="2"/><rect x="16" y="14" width="5" height="7" rx="2"/></svg>';
var QS=["Could someone say what free will would have to look like to count as real?"];
var sentAt=0, seeded=false;
function lis(){return document.body.classList.contains("lis")}
function seed(){if(seeded||typeof S==="undefined")return;seeded=true;
  S.questions.push({from:"Lena",lis:true,at:typeof stamp==="function"?stamp():"",t:QS[0]})}
function mount(){
  var mic=document.getElementById("mymic");if(!mic||document.getElementById("lbar"))return;
  var ctl=mic.parentElement;ctl.classList.add("lctl");
  ctl.insertAdjacentHTML("afterend",'<div class="lbar" id="lbar"><div class="lrow"><span class="lon">'+HP+'<span>You\'re listening</span> <small>about 15 seconds behind live</small></span><button type="button" class="lask" id="lask">Send message to host</button></div>'
   +'<form id="lform" hidden><label for="lq"><small>Your message to the host</small></label><textarea id="lq" maxlength="280"></textarea><small>Only the host sees it. One message every 10 minutes.</small><div class="lact"><button type="button" class="lno" id="lno">Cancel</button><button type="submit" class="lgo">Send</button></div></form>'
   +'<div class="lsent" id="lsent" hidden><span>Message sent to the host.</span> <span>You can send another in 10 minutes.</span></div></div>');
}
function setLis(on){
  document.body.classList.toggle("lis",on);
  document.querySelectorAll("#roleSeg button").forEach(function(b){b.setAttribute("aria-pressed",on?b.dataset.role==="lis":b.dataset.role===S.role)});
  var e=document.getElementById("endbtn");if(e)e.textContent=on?"Stop listening":(S.role==="mod"?"End table":"Leave table");
  if(on&&(S.tab==="msg"||S.tab==="notes")&&typeof setTab==="function")setTab("tr");
}
document.addEventListener("click",function(e){
  var r=e.target.closest&&e.target.closest("#roleSeg [data-role]");
  if(r){
    if(r.dataset.role==="lis"){e.stopPropagation();if(lis())return;if(S.role!=="guest"){S.role="guest";applyRole()}setLis(true);if(typeof toast==="function")toast("Now listening, as a listener");return}
    if(lis()){e.stopPropagation();setLis(false);if(r.dataset.role!==S.role){S.role=r.dataset.role;applyRole()}
      if(r.dataset.role==="mod")seed(),renderQin();
      if(typeof toast==="function")toast(S.role==="mod"?"Now viewing as Gregory, the host":"Now viewing as Gabriele, a guest");return}
    if(r.dataset.role==="mod"){seed();setTimeout(renderQin,0)}
    return}
  if(e.target.closest("#lask")){var f=document.getElementById("lform");f.hidden=false;document.getElementById("lask").hidden=true;document.getElementById("lq").focus();return}
  if(e.target.closest("#lno")){document.getElementById("lform").hidden=true;document.getElementById("lask").hidden=false;return}
},true);
document.addEventListener("submit",function(e){if(e.target.id!=="lform")return;e.preventDefault();
  var q=document.getElementById("lq"),t=q.value.trim();if(!t){q.focus();return}
  seed();S.questions.push({from:"Gabriele",lis:true,at:typeof stamp==="function"?stamp():"",t:t});
  q.value="";e.target.hidden=true;sentAt=Date.now();
  var b=document.getElementById("lask");b.hidden=false;b.disabled=true;document.getElementById("lsent").hidden=false;
  document.getElementById("lsent").scrollIntoView({block:"nearest"}); /* the line under the button says it; no second note over it */
},true);
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",mount);else mount();
if(/#listen/.test(location.hash))window.addEventListener("load",function(){setTimeout(function(){var b=document.querySelector('#roleSeg [data-role="lis"]');if(b)b.click()},300)});
})();
</script>"""
i = s.rindex("</body>")
s = s[:i] + A + HTML + B + "\n" + s[i:]
f.write_text(s); print("patched", f)
