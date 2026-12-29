#!/usr/bin/env python3
"""The friend's page: photo, headline, one sentence, one button.

Gabriele 2026-12-29 on the page with three paragraphs, three dots, two buttons, the coins
box and "Not for me": "way too many info. Overwhelming".
Gone: the dots, the coins box (a newcomer doesn't know TimeCoins yet), "Not for me", the
second button (Sign in is in the header), and for a table the note, the ring and the
explanation. Words from his invitation email.

Patches invite/timecapsule-invite.html, after invite-copy/patch.py. Idempotent: tc-invshort.
"""
import json, re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "invite" / "timecapsule-invite.html"
s = path.read_text(encoding="utf-8")
if "tc-invshort" in s:
    print("already patched:", path); sys.exit(0)
assert "tc-invcopy" in s, "run invite-copy/patch.py first"

a = s.index("function friend(){")
b = s.index("function friendAct(k)", a)
s = s[:a] + """function friend(){
 const fw=$('#fw'),tb=st.to==='table',x=T.find(t=>t.id===st.tb);
 fw.innerHTML=`<div class="who"><span class="a">${av('Gabriele')}</span></div>
 <h1><b>Gabriele</b> <span>${tb?'saved you a chair.':'invited you to SitDownSociety.'}</span></h1>
 ${tb?`<div class="fs-t"><b data-noi18n>${esc(x.t)}</b><small><span class="dot" style="background:${x.c}"></span><span>${x.when}</span> · <span>${x.by}</span></small></div>
 <p class="fs-p">A live video conversation in a small group.</p>`:`<p class="fs-p"><span>Join live video conversations in small groups.</span> <span>Share ideas, brainstorm and learn.</span></p>`}
 <a class="btn p fs-go" href="${U.onb}" target="_top">${tb?'Take a chair':'Join SitDownSociety'}</a>`;
}
""" + s[b:]

CSS = """<style id="tc-invshort">
.fw .fs-p{margin:20px auto 0;max-width:420px;text-align:center;text-wrap:balance;color:var(--soft);font-size:18px;line-height:1.5}
.fw h1{text-wrap:balance}
.fw .fs-p span{display:block}
/* a friend who isn't a member yet has no use for the members' bar */
body:has(#v-friend:not([hidden])) #tcbn{display:none}
.fw .fs-t{margin-top:24px;text-align:center}
.fw .fs-t b{display:block;font-size:21px;font-weight:500;line-height:1.3;text-wrap:balance;color:var(--fg)}
.fw .fs-t small{display:block;margin-top:6px;font-size:14.5px;color:var(--mute)}
.fw .fs-go{display:flex;align-items:center;justify-content:center;width:min(320px,100%);height:52px;margin:32px auto 0;font-size:16px}
</style>"""
assert s.count("</head>") == 1
s = s.replace("</head>", CSS + "\n</head>")

m = re.search(r'window\.TCI18N_DICT=(\{.*?\});', s, re.S)
d = json.loads(m.group(1))
for k, v in {
 "Share ideas, brainstorm and learn.": ["Condividi idee, ragiona insieme agli altri e impara.", "Comparte ideas, piensa con otros y aprende.", None],
 "A live video conversation in a small group.": ["Una conversazione video dal vivo in un piccolo gruppo.", "Una conversación por vídeo en directo en un grupo pequeño.", None],
 "Join SitDownSociety": ["Entra in SitDownSociety", "Únete a SitDownSociety", None],
 "Take a chair": ["Prendi posto", "Toma asiento", None],
}.items():
    d.setdefault(k, v)
s = s[:m.start(1)] + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + s[m.end(1):]
path.write_text(s, encoding="utf-8")
print("patched:", path)
