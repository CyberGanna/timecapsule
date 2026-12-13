#!/usr/bin/env python3
"""Invite page as three step boxes (Pick, Send, Win) + message preview.

Gabriele 2026-12-12: "Need to simplify the invite page: Simpler. Maybe 3 easy steps?"
Approved mock-up: invite-simple/mockups/v12-*.png.

Patches invite/timecapsule-invite.html in place (never rebuild it with invite/build.py).
Idempotent: marker tc-invsimple. Run before fouc/.
    python3 invite-simple/patch.py [path/to/timecapsule-invite.html]
"""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "invite" / "timecapsule-invite.html"
s = path.read_text(encoding="utf-8")
if "tc-invsimple" in s:
    print("already patched:", path); sys.exit(0)

CK = '<i class="ck"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3.5 8.5l3 3 6-7"/></svg></i>'

CSS = """<style id="tc-invsimple">
.fw .pitch q{font-style:italic;font-weight:700;font-size:17px;color:#fff}
.fx-row{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:34px}
.fx-c{background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:22px 22px 24px;display:flex;flex-direction:column;min-height:300px;min-width:0}
.fx-c .tag{display:inline-flex;align-items:center;gap:11px;font-size:14px;font-weight:600;color:var(--k)}
.fx-c .tag i{width:8px;height:8px;border-radius:50%;background:var(--k)}
.fx-c h2{font-size:34px;font-weight:600;margin:6px 0 14px;color:var(--fg);letter-spacing:-.01em;line-height:1.15}
.fx-c p{margin:auto 0 0;color:var(--soft);font-size:18px;line-height:1.5}
.fx-c p b{display:block;white-space:nowrap;color:var(--gold);font-weight:600}
.fx-pick{display:grid;gap:10px;margin-top:auto}
.fx-pick button{display:flex;align-items:center;gap:12px;text-align:left;border:0;border-radius:14px;background:var(--raise);color:var(--fg);padding:12px 14px;min-height:52px;font-family:inherit;font-size:15px;font-weight:500;cursor:pointer}
.fx-pick button>svg{width:26px;height:26px;flex:none;color:var(--mute)}
.fx-pick button[aria-pressed=true]{box-shadow:inset 0 0 0 2px var(--lamp);background:rgba(23,195,200,.1)}
.fx-pick button[aria-pressed=true]>svg{color:var(--lamp)}
.fx-pick .ck{margin-left:auto;width:22px;height:22px;border-radius:50%;background:var(--lamp);display:grid;place-items:center;flex:none}
.fx-pick .ck svg{width:13px;height:13px;color:var(--lamp-ink)}
.fx-pick button[aria-pressed=false] .ck{display:none}
.fx-c #pick{margin-top:10px}
.fx-c #pick .tbls{margin:0}
.fx-c #pick .tbls label{padding:9px 12px;border:0;background:var(--raise)}
.fx-c #pick .tbls label:has(input:checked){background:rgba(23,195,200,.1)}
.fx-c #pick .tbls b{font-size:14px}
.fx-c #pick .tbls .left{display:none}
.fx-link{display:flex;align-items:center;background:var(--raise);border-radius:12px;padding:5px 5px 5px 14px;gap:8px;margin-top:auto}
.fx-link code{flex:1;min-width:0;font-family:inherit;font-size:13.5px;color:var(--fg);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.fx-link button{border:0;border-radius:9px;background:var(--lamp);color:var(--lamp-ink);font-family:inherit;font-size:14px;font-weight:600;height:38px;padding:0 18px;cursor:pointer}
.fx-sh{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin-top:10px}
.fx-sh button{border:1px solid var(--line);border-radius:12px;background:none;height:72px;padding:0 2px;color:var(--fg);font-family:inherit;font-size:10.5px;font-weight:500;white-space:nowrap;overflow:hidden;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:7px;cursor:pointer}
.fx-sh button:hover{border-color:var(--mute)}
.fx-sh button svg{width:22px;height:22px;flex:none}
#fx-pv{margin-top:26px}
#fx-pv .pv{margin:0}
#v-me .list{margin-top:40px}
#v-me .list .prog{display:none}
@media(max-width:900px){
 .fx-row{grid-template-columns:1fr;gap:16px;margin-top:24px}
 .fx-c{min-height:0}
 .fx-pick,.fx-link{margin-top:4px}
 .fx-c p{margin-top:4px}
}
</style>"""

NEW = f""" <div class="fx-row">
  <section class="fx-c" style="--k:#A08BFF" aria-labelledby="fx-h1">
   <span class="tag"><i></i><span>Step 1</span></span><h2 id="fx-h1">Pick</h2>
   <div class="fx-pick" role="group" aria-label="Invite to">
    <button type="button" data-to="any" aria-pressed="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c3 3 3 14 0 17M12 3.5c-3 3-3 14 0 17"/></svg><span>Join TimeCapsule</span>{CK}</button>
    <button type="button" data-to="table" aria-pressed="false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.4"/><path d="M8.34 5.11A7.8 7.8 0 0 1 15.66 5.11M18.89 8.34A7.8 7.8 0 0 1 18.89 15.66M15.66 18.89A7.8 7.8 0 0 1 8.34 18.89M5.11 15.66A7.8 7.8 0 0 1 5.11 8.34"/></svg><span>Join a table</span>{CK}</button>
   </div>
   <div id="pick" hidden><ul class="tbls" id="tbls"></ul></div>
  </section>
  <section class="fx-c" style="--k:#17C3C8" aria-labelledby="fx-h2">
   <span class="tag"><i></i><span>Step 2</span></span><h2 id="fx-h2">Send</h2>
   <div class="fx-link"><code id="url" data-noi18n>timecapsule.app/i/gabriele-7k2</code><button type="button" data-sh="copy">Copy</button></div>
   <div class="fx-sh">
__SHARE__
   </div>
  </section>
  <section class="fx-c" style="--k:#F2C14E" aria-labelledby="fx-h3">
   <span class="tag"><i></i><span>Step 3</span></span><h2 id="fx-h3">Win</h2>
   <p><span id="fx-w1">Once your friend signs in, you each receive</span> <b id="fx-w2">2 free TimeCoins</b></p>
  </section>
 </div>
 <div id="fx-pv">
__PV__
 </div>
 <div hidden>
  <input type="checkbox" id="hold" checked><input id="fname" type="text"><input id="note" type="text">
  <span id="r-t"></span><span id="r-sub"></span><div id="ring"><b id="earned"></b><small id="r-lbl"></small></div><span id="r-l1"></span><span id="r-l2"></span>
  <ol id="h-any"></ol><ol id="h-table"></ol>
 </div>
"""

a = s.index(' <div class="grid">\n  <section class="card" aria-labelledby="c-t">')
b = s.index(' <section class="list" aria-labelledby="l-t">', a)
old = s[a:b]

pv = re.search(r'   <div class="pv" aria-label="What your friend sees">.*?\n   </div>\n', old, re.S).group(0)
share = re.search(r'   <div class="share">\n(.*?)\n   </div>', old, re.S).group(1)
share = share.replace('<button class="btn" type="button"', '<button type="button"')
assert share.count('data-sh=') == 4
new = NEW.replace("__SHARE__", share).replace("__PV__", pv.rstrip("\n"))
s = s[:a] + new + "\n" + s[b:]

# hero line and list heading
OLD_P = "<p>Conversations are better when shared with people you know. Invite a friend, and when they sign up, you both receive free TimeCoins.</p>"
assert s.count(OLD_P) == 1
s = s.replace(OLD_P, "<p>Three easy steps, and you both receive free TimeCoins.</p>")
OLD_H = '<h2 id="l-t">Your invites</h2>'
assert s.count(OLD_H) == 1
s = s.replace(OLD_H, '<h2 id="l-t"><span>Your invites</span> · <span id="fx-n" data-noi18n>4</span> <span>of 10 this week</span></h2>')

# friend's link, join case (Gabriele 2026-12-12): the personal line sits under the description and reads "This place needs your voice."
for a, b in (
    ("'You are the best conversation I know. This place was made for you.'", "'This place needs your voice.'"),
    (' <q data-noi18n>\u201c${esc(note)}\u201d</q>\n ${mid}', " ${st.to==='table'?`<q data-noi18n>\u201c${esc(note)}\u201d</q>`:''}\n ${mid}"),
    ("one question worth an hour.</p><ul>", "one question worth an hour.</p><q data-noi18n>\u201c${esc(note)}\u201d</q><ul>"),
):
    if a in s:
        s = s.replace(a, b)

# css before </head>
assert s.count("</head>") == 1
s = s.replace("</head>", CSS + "\n</head>")

# step 3 sentence and weekly count follow the choice and the list
JS = """<script id="tc-invsimple-js">
(function(){
 function sync(){
  var tb=st.to==='table',w1=document.getElementById('fx-w1'),w2=document.getElementById('fx-w2'),n=document.getElementById('fx-n');
  if(w1)w1.textContent=tb?'Once you sit at the table together, you each receive':'Once your friend signs in, you each receive';
  if(w2)w2.textContent=tb?'5 free TimeCoins':'2 free TimeCoins';
  if(n)n.textContent=cur().length;
 }
 var r0=rows;rows=function(){r0.apply(this,arguments);sync()};
 sync();
})();
</script>"""
# after the page's main script (the one that defines rows)
i = s.index("function rows(){")
j = s.index("</script>", i) + len("</script>")
s = s[:j] + "\n" + JS + s[j:]

# translations (Greek paused: null falls back to English)
m = re.search(r'window\.TCI18N_DICT=(\{.*?\});', s, re.S)
d = json.loads(m.group(1))
ADD = {
 "Step": ["Passo", "Paso", None],
 "Pick": ["Scegli", "Elige", None],
 "Win": ["Vinci", "Gana", None],
 "Three easy steps, and you both receive free TimeCoins.": ["Tre semplici passi, e ricevete entrambi TimeCoins gratis.", "Tres pasos sencillos, y los dos recibís TimeCoins gratis.", None],
 "Once your friend signs in, you each receive": ["Quando il tuo amico accede, ricevete entrambi", "Cuando tu amigo inicie sesión, los dos recibís", None],
 "Once you sit at the table together, you each receive": ["Quando vi sedete insieme al tavolo, ricevete entrambi", "Cuando os sentéis juntos en la mesa, los dos recibís", None],
 "2 free TimeCoins": ["2 TimeCoins gratis", "2 TimeCoins gratis", None],
 "5 free TimeCoins": ["5 TimeCoins gratis", "5 TimeCoins gratis", None],
 "of 10 this week": ["di 10 questa settimana", "de 10 esta semana", None],
}
for k, v in ADD.items():
    d.setdefault(k, v)
s = s[:m.start(1)] + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + s[m.end(1):]

path.write_text(s, encoding="utf-8")
print("patched:", path)
