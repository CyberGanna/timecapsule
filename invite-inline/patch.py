#!/usr/bin/env python3
"""Invite page: the tables list opens in the page, and each table says Invite.

Gabriele 2026-12-29: "Instead a popup isn't it better to just open the table list on the
page, pushing the page your friends open down? Also SEND is not clear. Maybe INVITE?"
The list under "Invite them to a table" is now part of the page (no floating menu, no
shadow), so everything under it moves down. It stays open until the line is tapped again.
Each table's button reads Invite instead of Send.

Patches invite/timecapsule-invite.html, after invite-tables/patch.py. Idempotent: tc-invinline.
"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "invite" / "timecapsule-invite.html"
s = path.read_text(encoding="utf-8")
if "tc-invinline" in s:
    print("already patched:", path); sys.exit(0)
assert "tc-invtables" in s, "run invite-tables/patch.py first"

def once(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)

once('aria-describedby="ft-${x.id}">Send</button>', 'aria-describedby="ft-${x.id}">Invite</button>')
once("b.textContent=on?'Close':'Send'", "b.textContent=on?'Close':'Invite'")
once("  if(!menu.hidden&&!box.contains(e.target)&&!e.target.closest('#scrim'))open(false);\n", "")

CSS = """<style id="tc-invinline">
.ft-m{position:static;margin-top:12px;background:none;box-shadow:none}
.ft-b svg{transition:transform .15s}
.ft-b[aria-expanded=true] svg{transform:rotate(180deg)}
</style>"""
once("</head>", CSS + "\n</head>")
path.write_text(s, encoding="utf-8")
print("patched:", path)
