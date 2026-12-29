#!/usr/bin/env python3
"""Invite page as ONE action: your link, Copy, four ways to send it.

Gabriele 2026-12-29 on the three step boxes (Pick / Send / Win): "This page is still
too complicated, hard to understand. We can do better."
The three boxes go. Everything sits in one centred column, 640 wide (his notes: "a bit unbalanced",
then "can we center everything?"); under the link comes the
friend's real page, small, instead of the old "What they'll see" card, which matched
neither that page nor the email (his note: "it doesn't look like this at all").
The three boxes go. The reward is said once in the opening sentence, the link is the
page, and the table invite is a quiet line under it.

Patches invite/timecapsule-invite.html in place, after invite-simple/patch.py.
Idempotent: marker tc-invone. Run before lang-dormant/ and fouc/.
    python3 invite-one/patch.py [path/to/timecapsule-invite.html]
"""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "invite" / "timecapsule-invite.html"
s = path.read_text(encoding="utf-8")
if "tc-invone" in s:
    print("already patched:", path); sys.exit(0)
assert "tc-invsimple" in s, "run invite-simple/patch.py first"

CSS = """<style id="tc-invone">
#v-me .hero h1{margin-bottom:10px}
#v-me .hero p{font-size:18px;line-height:1.5;max-width:30em}
#v-me .hero p b{color:var(--gold);font-weight:600;white-space:nowrap}
.fo{display:grid;grid-template-columns:minmax(0,1fr);gap:36px;max-width:640px;margin:0 auto}
.fo .hero{margin-bottom:28px;text-align:center}
.fo .hero p{margin-left:auto;margin-right:auto}
.fo-to{text-align:center}
.fo #pick{text-align:left}
.fo-see h2{margin:0 0 14px;text-align:center;font-size:15px;font-weight:500;color:var(--mute);letter-spacing:0}
.fo-page{border:1px solid var(--line);border-radius:18px;overflow:hidden;padding:0 20px}
.fo-page .fw{zoom:.72;padding:36px 0}
.fo-page .mini i.you{animation:none}
#v-me .list{max-width:640px;margin-left:auto;margin-right:auto}
.fo-send{min-width:0}
.fo .fx-link{margin-top:0;padding:7px 7px 7px 18px;border-radius:14px}
.fo .fx-link code{font-size:16px}
.fo .fx-link button{height:46px;padding:0 26px;font-size:16px;border-radius:10px}
.fo .fx-sh{margin-top:12px;gap:10px}
.fo .fx-sh button{font-size:12px}
.fo-to{margin-top:22px}
.fo-to>button{border:0;background:none;padding:0;font-family:inherit;font-size:15px;font-weight:500;color:var(--lamp);cursor:pointer;min-height:32px}
.fo-to>button:hover{text-decoration:underline}
.fo-to>button[aria-pressed=true]{display:none}
.fo #pick{margin-top:10px}
.fo #pick .tbls{margin:0}
.fo #pick .tbls label{padding:10px 14px;border:0;background:var(--raise)}
.fo #pick .tbls label:has(input:checked){background:rgba(23,195,200,.1)}
.fo #pick .tbls .left{display:none}
@media(max-width:900px){
 .fo{gap:28px}
 .fo .hero{margin-bottom:22px}
 #v-me .hero p{font-size:17px}
 .fo .fx-link code{font-size:15px}
 .fo .fx-link button{padding:0 20px}
}
</style>"""

a = s.index(' <div class="fx-row">')
b = s.index(' <div hidden>\n  <input type="checkbox" id="hold"', a)
old = s[a:b]

share = re.search(r'   <div class="fx-sh">\n(.*?)\n   </div>', old, re.S).group(1)
assert share.count('data-sh=') == 4
link = re.search(r'   <div class="fx-link">.*?</div>\n', old, re.S).group(0)
pv = re.search(r' <div id="fx-pv">\n.*?\n </div>\n', old, re.S).group(0)

NEW = f""" <div class="fo">
  <div class="fo-send">
   <section class="hero">
    <h1>Invite a friend</h1>
    <p><span>Send them your link.</span> <span id="fx-w1">Once your friend signs in, you each receive</span> <b id="fx-w2">2 free TimeCoins</b></p>
   </section>
{link}   <div class="fx-sh">
{share}
   </div>
   <div class="fo-to" role="group" aria-label="Invite to">
    <button type="button" data-to="table" aria-pressed="false">Or invite them to a table</button>
    <button type="button" data-to="any" aria-pressed="true">Invite them without a table</button>
    <div id="pick" hidden><ul class="tbls" id="tbls"></ul></div>
   </div>
  </div>
 <section class="fo-see" aria-labelledby="fo-see-t">
   <h2 id="fo-see-t">The page your friend opens</h2>
   <div class="fo-page" inert><div class="fw" id="fo-fw"></div></div>
  </section>
 </div>
 <div hidden>
{pv} </div>
"""
s = s[:a] + NEW + s[b:]

OLD_H = ' <section class="hero">\n  <h1>Invite friends to join SitDownSociety</h1>\n  <p>Three easy steps, and you both receive free TimeCoins.</p>\n </section>\n'
assert s.count(OLD_H) == 1
s = s.replace(OLD_H, "")

assert s.count("</head>") == 1
s = s.replace("</head>", CSS + "\n</head>")

JS = """<script id="tc-invone-js">
/* the preview is the friend's page itself: same function, copied in, so it can never drift */
(function(){
 function see(){
  var f=fstate;fstate='open';friend();
  document.getElementById('fo-fw').innerHTML=document.getElementById('fw').innerHTML;
  if(f!=='open'){fstate=f;friend()}
 }
 var p0=preview;preview=function(){p0.apply(this,arguments);see()};
 see();
})();
</script>"""
i = s.index('<script id="tc-invsimple-js">')
j = s.index("</script>", i) + len("</script>")
s = s[:j] + "\n" + JS + s[j:]

m = re.search(r'window\.TCI18N_DICT=(\{.*?\});', s, re.S)
d = json.loads(m.group(1))
ADD = {
 "Invite a friend": ["Invita un amico", "Invita a un amigo", None],
 "Send them your link.": ["Mandagli il tuo link.", "Envíale tu enlace.", None],
 "The page your friend opens": ["La pagina che apre il tuo amico", "La página que abre tu amigo", None],
 "Or invite them to a table": ["Oppure invitalo a un tavolo", "O invítale a una mesa", None],
 "Invite them without a table": ["Invitalo senza un tavolo", "Invítale sin una mesa", None],
}
for k, v in ADD.items():
    d.setdefault(k, v)
s = s[:m.start(1)] + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + s[m.end(1):]

path.write_text(s, encoding="utf-8")
print("patched:", path)
