# Backed tables have no "Invite people" (Gabriele 2026-11-29): the backers are already waiting for the chairs.
# - create.html success screen ("Your table is open!") and the host's table page
#   (table-detail/timecapsule-table.html#new=1&q=...) lose Invite people when the title is a backed topic.
#   In its place: "Backed by N people. They've been notified and have the first 24 hours to take a chair.
#   After that, any free chair is open to everyone." (covers topics with fewer backers than chairs).
# - The table page's TimeCoins line says there are no tips at a backed table.
# Regular tables keep Invite people. Idempotent; re-run after rebuilding create.html or the table page.
import pathlib, json, re
root = pathlib.Path(__file__).resolve().parent.parent
asked = re.search(r'window\.TCI_ASKED=(\[.*?\]\]);', (root / "table-ideas/patch.py").read_text()).group(1)
A, B = "<!--tc-backed-noinv-->", "<!--/tc-backed-noinv-->"
DICT = {
 "Backed by": ["Sostenuto da", "Apoyada por", "Με τη στήριξη"],
 "people.": ["persone.", "personas.", "άτομα."],
 "They've been notified and have the first 24 hours to take a chair. After that, any free chair is open to everyone.": [
  "Sono stati avvisati e hanno le prime 24 ore per prendere una sedia. Dopo, ogni sedia libera è aperta a tutti.",
  "Ya se les avisó y tienen las primeras 24 horas para tomar una silla. Después, cualquier silla libre queda abierta a todos.",
  "Έχουν ειδοποιηθεί και έχουν τις πρώτες 24 ώρες για να πάρουν καρέκλα. Μετά, κάθε ελεύθερη καρέκλα είναι ανοιχτή σε όλους."],
 "No tips": ["Niente mance", "Sin propinas", "Χωρίς φιλοδωρήματα"],
 "This table was backed. Each backer's coins go to you after the table.": [
  "Questo tavolo è stato sostenuto. Le monete di ogni sostenitore vanno a te dopo il tavolo.",
  "Esta mesa fue apoyada. Las monedas de cada persona que la apoyó van a ti después de la mesa.",
  "Αυτό το τραπέζι είχε στήριξη. Τα νομίσματα κάθε υποστηρικτή έρχονται σε σένα μετά το τραπέζι."],
}
JS = r"""<style>.tci-bk{max-width:420px;margin:18px auto 0;font-size:14px;line-height:1.5;color:var(--mute,#A9B0D6);text-align:center}.tci-bk b{color:var(--text,#fff);font-weight:600}.tci-bk+.hinv{margin-top:0}.tci-noinv .btn{flex:1}.card .tci-bk,.tci-bk:has(+.hinv){text-align:left;margin:0 0 14px;max-width:none}</style>
<script>(function(){
var ASK=__ASK__,D=window.TCI18N_DICT,N=__DICT__;if(D)for(var k in N)if(!(k in D))D[k]=N[k];
function find(q){q=(q||"").trim();for(var i=0;i<ASK.length;i++)if(ASK[i][0]===q)return ASK[i]}
function line(a){return '<p class="tci-bk"><span>Backed by</span> <b>'+a[2]+'</b> <span>people.</span> <span>They\'ve been notified and have the first 24 hours to take a chair. After that, any free chair is open to everyone.</span></p>'}
function run(){
  /* create.html success screen */
  var sh=document.getElementById("ntshare"),t=document.querySelector(".cok .cktitle");
  if(sh&&t){var a=find(t.textContent);if(a){var o=document.getElementById("ntsopts");if(o)o.remove();sh.insertAdjacentHTML("afterend",line(a));sh.remove()}}
  /* host's table page */
  var iv=document.querySelector('.hinv [data-act="invite"]');
  if(iv){var q=new URLSearchParams(location.hash.slice(1)).get("q"),b=find(q);
    if(b){var r=iv.closest(".hinv");iv.remove();r.classList.add("tci-noinv");var pv=r.previousElementSibling;if(!(pv&&pv.classList.contains("tci-bk")))r.insertAdjacentHTML("beforebegin",line(b))}}
  if(find(new URLSearchParams(location.hash.slice(1)).get("q")))document.querySelectorAll("dt").forEach(function(t){var d=t.nextElementSibling,s=d&&d.querySelector("span");if(/TimeCoin/.test(t.textContent)&&s&&!d.hasAttribute("data-tci-nt")){d.setAttribute("data-tci-nt","");d.innerHTML='No tips<span>This table was backed. Each backer\'s coins go to you after the table.</span>'}});
}
new MutationObserver(run).observe(document.documentElement,{childList:true,subtree:true});
document.addEventListener("DOMContentLoaded",run);run();
})();</script>"""
JS = JS.replace("__ASK__", asked).replace("__DICT__", json.dumps(DICT, ensure_ascii=False).replace("</", "<\\/"))
for rel in ["help/live-pages/create.html", "table-detail/timecapsule-table.html"]:
    f = root / rel; s = f.read_text()
    if A in s:
        e = s.index(B) + len(B)
        if s[e:e+1] == "\n": e += 1
        s = s[:s.index(A)] + s[e:]
    i = s.rindex("</body>")
    s = s[:i] + A + JS + B + "\n" + s[i:]
    f.write_text(s); print("patched", rel)
