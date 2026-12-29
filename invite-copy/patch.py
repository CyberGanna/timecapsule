#!/usr/bin/env python3
"""The friend's page says what the invitation email says.

Gabriele 2026-12-29 on "thinks you'd love it here... This place needs your voice.":
"this copy needs to be improved. Check the last copy of the email we sent out yesterday".
The words are his final invitation email of 2026-12-28 (server/account.js, LETTERS.invite),
without its two lines about the friends' test. Change one, change the other.

Patches invite/timecapsule-invite.html, after invite-one/patch.py. The small copy on the
Invite page follows by itself. Idempotent: marker tc-invcopy.
"""
import json, re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "invite" / "timecapsule-invite.html"
s = path.read_text(encoding="utf-8")
if "tc-invcopy" in s:
    print("already patched:", path); sys.exit(0)
assert "tc-invone" in s, "run invite-one/patch.py first"

def once(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)

once("""<span>${st.to==='table'?'saved you a chair.':"thinks you'd love it here."}</span></h1>""",
     """<span>${st.to==='table'?'saved you a chair.':'invited you to SitDownSociety.'}</span></h1>""")
once('<p>A place to talk, listen and think out loud. Small tables, a handful of real people, one question worth an hour.</p><q data-noi18n>“${esc(note)}”</q><ul>',
     '<p class="lead">Conversations are better with people you know.</p><p><span>SitDownSociety is a place to</span> <b>share ideas, brainstorm and learn.</b></p><p><span>Join live video conversations in small groups.</span> <span>Host your own or join others.</span></p><ul>')
# the table invitation explains the place in the same words
once('<span>Small tables where real people talk about things that matter. Free, no ads, and your data is never sold.</span>',
     '<span>A place to share ideas, brainstorm and learn, in live video conversations in small groups.</span>')

CSS = """<style id="tc-invcopy">
.fw .pitch p{text-wrap:balance}
.fw .pitch p+p{margin-top:12px}
.fw .pitch p.lead{color:var(--fg);font-size:18px}
.fw .pitch p b{color:var(--fg);font-weight:600}
</style>"""
once("</head>", CSS + "\n</head>")

m = re.search(r'window\.TCI18N_DICT=(\{.*?\});', s, re.S)
d = json.loads(m.group(1))
for k, v in {
 "invited you to SitDownSociety.": ["ti invita su SitDownSociety.", "te invita a SitDownSociety.", None],
 "Conversations are better with people you know.": ["Le conversazioni sono più belle con chi conosci.", "Las conversaciones son mejores con gente que conoces.", None],
 "SitDownSociety is a place to": ["SitDownSociety è un posto per", "SitDownSociety es un lugar para", None],
 "share ideas, brainstorm and learn.": ["condividere idee, ragionare insieme e imparare.", "compartir ideas, pensar juntos y aprender.", None],
 "Join live video conversations in small groups.": ["Partecipa a conversazioni video dal vivo in piccoli gruppi.", "Únete a conversaciones por vídeo en directo en grupos pequeños.", None],
 "Host your own or join others.": ["Ospita la tua o unisciti a quelle degli altri.", "Organiza la tuya o únete a las de otros.", None],
 "A place to share ideas, brainstorm and learn, in live video conversations in small groups.": ["Un posto per condividere idee, ragionare insieme e imparare, in conversazioni video dal vivo in piccoli gruppi.", "Un lugar para compartir ideas, pensar juntos y aprender, en conversaciones por vídeo en directo en grupos pequeños.", None],
}.items():
    d.setdefault(k, v)
s = s[:m.start(1)] + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + s[m.end(1):]
path.write_text(s, encoding="utf-8")
print("patched:", path)
