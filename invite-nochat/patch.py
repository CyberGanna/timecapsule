#!/usr/bin/env python3
"""Invite page: no "In a chat" under the main link (it stays for tables), and Text.

The people in your chats are members already, so sending them an invitation to join makes
no sense. Gabriele said yes to removing it there (2026-12-29), then "Yes go normal text"
(a plain text message, chosen over Telegram for the US launch).
Main link: WhatsApp, Text, Email, More. Each table: WhatsApp, Text, Email, In a chat,
Copy link. The main "In a chat" button is hidden, not deleted, because the table rows copy
their buttons from it.

Patches invite/timecapsule-invite.html, after invite-inline/patch.py. Idempotent: tc-invnochat.
"""
import json, re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "invite" / "timecapsule-invite.html"
s = path.read_text(encoding="utf-8")
if "tc-invnochat" in s:
    print("already patched:", path); sys.exit(0)
assert "tc-invinline" in s, "run invite-inline/patch.py first"

def once(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)

TX = '<button type="button" data-sh="sms"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M9.5 7.5h5M9.5 11h3M11 18.5h2"/></svg><span>Text</span></button>'
i = s.index('<button type="button" data-sh="wa">'); j = s.index("</button>", i) + len("</button>")
s = s[:j] + "\n    " + TX + s[j:]
once("  if(k==='wa'){sent('Opening WhatsApp with your invite');return}",
     "  if(k==='wa'){sent('Opening WhatsApp with your invite');return}\n  if(k==='sms'){sent('Opening a text message with your invite');return}")
once("${['wa','mail','chat'].map(", "${['wa','sms','mail','chat'].map(")
once("sent(k==='wa'?'Opening WhatsApp with your invite':'Opening your email with your invite');",
     "sent(k==='wa'?'Opening WhatsApp with your invite':k==='sms'?'Opening a text message with your invite':'Opening your email with your invite');")
once("</head>", """<style id="tc-invnochat">
.fo-send>.fx-sh>[data-sh=chat]{display:none}
.ft-m .fx-sh{grid-template-columns:repeat(5,minmax(0,1fr))}
@media(max-width:640px){.ft-m .fx-sh{gap:6px}.ft-m .fx-sh button{font-size:11px}}
</style>
</head>""")
m = re.search(r'window\.TCI18N_DICT=(\{.*?\});', s, re.S)
d = json.loads(m.group(1))
d.setdefault("Opening a text message with your invite", ["Apro un messaggio con il tuo invito", "Abriendo un mensaje con tu invitación", None])
d.setdefault("Text", ["SMS", "SMS", None])
s = s[:m.start(1)] + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + s[m.end(1):]
path.write_text(s, encoding="utf-8")
print("patched:", path)
