# Rate page, backed tables (Gabriele 2026-11-28, decision "Yes, without the check"):
# open rate-tip/timecapsule-rate-tip.html#backed to see it.
# - Backers answer one extra question: "Was this the table you backed?" Yes / Not really.
#   Yes sends their pledge to the host. Not really keeps it on the topic for the next host
#   (it comes back only if nobody hosts the topic again within 30 days), so saying no gains nothing.
# - No TimeCoin tips on backed tables: the pledge is the thanks. Continue goes straight to the end.
# Same rate window as every table: sat or listened 10 min, within 7 days; no answer in 7 days = Yes.
# Idempotent. Re-run after rebuilding the rate page.
import pathlib, sys, json
root = pathlib.Path(__file__).resolve().parent.parent
f = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "rate-tip/timecapsule-rate-tip.html"
s = f.read_text()
A, B = "<!--tc-backed-rate-->", "<!--/tc-backed-rate-->"
if A in s:
    e = s.index(B) + len(B)
    if s[e:e+1] == "\n": e += 1
    s = s[:s.index(A)] + s[e:]
DICT = {
 "Was this the table you backed?": ["Era il tavolo che hai sostenuto?", "¿Era la mesa que apoyaste?", "Ήταν το τραπέζι που στήριξες;"],
 "Yes": ["Sì", "Sí", "Ναι"],
 "Not really": ["Non proprio", "No del todo", "Όχι ακριβώς"],
 "You backed it with": ["L'hai sostenuto con", "La apoyaste con", "Το στήριξες με"],
 "Yes sends them to the host. Not really keeps them on the topic for the next host.": ["Sì le manda a chi ha ospitato. Non proprio le lascia sul tema per il prossimo host.", "Sí las envía a quien organizó. No del todo las deja en el tema para el próximo anfitrión.", "Το Ναι τα στέλνει στον οικοδεσπότη. Το Όχι ακριβώς τα κρατά στο θέμα για τον επόμενο οικοδεσπότη."],
 "No tips at this table: your pledge is the thanks.": ["Niente mance a questo tavolo: il tuo sostegno è il grazie.", "Sin propinas en esta mesa: tu apoyo es el agradecimiento.", "Χωρίς φιλοδωρήματα σε αυτό το τραπέζι: η στήριξή σου είναι το ευχαριστώ."],
 "Answer both to continue": ["Rispondi a entrambe per continuare", "Responde a ambas para continuar", "Απάντησε και στα δύο για να συνεχίσεις"],
 "Your pledge": ["Il tuo sostegno", "Tu apoyo", "Η στήριξή σου"],
 "Goes to Gregory": ["Va a Gregory", "Va a Gregory", "Πάει στον Gregory"],
 "Stays on the topic for the next host": ["Resta sul tema per il prossimo host", "Se queda en el tema para el próximo anfitrión", "Μένει στο θέμα για τον επόμενο οικοδεσπότη"],
 "Your rating was sent": ["La tua valutazione è stata inviata", "Tu valoración se envió", "Η αξιολόγησή σου στάλθηκε"],
 "TimeCoins.": ["TimeCoins.", "TimeCoins.", "TimeCoins."],
 "Conversation": ["Conversazione", "Conversación", "Συζήτηση"],
}
if '"Was this the table you backed?":' not in s:
    s = s.replace('window.TCI18N_DICT={', 'window.TCI18N_DICT={' + json.dumps(DICT, ensure_ascii=False)[1:-1] + ',', 1)
HTML = r"""<style>
.bk{margin-top:22px;display:grid;gap:10px}
.bk h3{margin:0;font-size:19px;font-weight:600}
.bk .opts{grid-template-columns:1fr 1fr}
.bk p{margin:0;font-size:13.5px;line-height:1.5;color:var(--mute)}
.bk p b{color:var(--text);font-weight:600}
.bk .notip{font-size:12.5px}
</style><script>
(function(){
if(!/backed/.test(location.hash))return;
var PL=10, bk=null, HOST="Gregory";
var s1=document.getElementById("s1"), note=document.getElementById("addnote");
var w=document.createElement("div");w.className="bk";w.id="bk";
w.innerHTML='<h3>Was this the table you backed?</h3><div class="opts"><button type="button" class="opt" data-v="bk-yes">Yes<span class="dot"></span></button><button type="button" class="opt" data-v="bk-no">Not really<span class="dot"></span></button></div>'
 +'<p><span>You backed it with</span> <b>'+PL+'</b> <span>TimeCoins.</span> <span>Yes sends them to the host. Not really keeps them on the topic for the next host.</span></p>'
 +'<p class="notip">No tips at this table: your pledge is the thanks.</p>';
s1.insertBefore(w,note);
w.addEventListener("click",function(e){var b=e.target.closest(".opt");if(!b)return;bk=b.getAttribute("data-v");render()});
var r0=render;
render=function(){r0();
  w.querySelectorAll(".opt").forEach(function(b){b.classList.toggle("sel",b.getAttribute("data-v")===bk)});
  var c=document.getElementById("cta"),h=document.getElementById("hint");
  if(step==1){c.disabled=!(rating&&bk);h.textContent=(rating&&bk)?"":"Answer both to continue"}
  if(step==3){document.getElementById("thanksline").textContent="Your rating was sent";
    var lbl={yes:"Mind-blowing",maybe:"Pleasant",no:"Not so inspiring"};
    var nt=document.getElementById("note").value.trim();
    var sm=document.getElementById("summary");
    sm.innerHTML='<div><span>Conversation</span><b>'+lbl[rating]+'</b></div>'+(nt?'<div><span>Your note</span><b></b></div>':'')
      +'<div><span>Your pledge</span><b>'+(bk==="bk-yes"?'<span>Goes to Gregory</span>':'<span>Stays on the topic for the next host</span>')+'</b></div>';
    if(nt)sm.children[1].querySelector("b").textContent="“"+nt+"”";}
};
document.getElementById("cta").onclick=function(){if(step==1)go(3);else closePop()};
var op=openPop;openPop=function(){bk=null;op()};
render();
})();
</script>"""
i = s.rindex("</body>")
s = s[:i] + A + HTML + B + "\n" + s[i:]
f.write_text(s); print("patched", f)
