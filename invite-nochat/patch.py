#!/usr/bin/env python3
"""Invite page: no "In a chat" under the main link; it stays for tables.

The people in your chats are members already, so sending them an invitation to join makes
no sense. Gabriele said yes to removing it there (2026-12-29). Each table keeps "In a chat".
The button is hidden, not deleted, because the table rows copy their buttons from it.

Patches invite/timecapsule-invite.html, after invite-inline/patch.py. Idempotent: tc-invnochat.
"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "invite" / "timecapsule-invite.html"
s = path.read_text(encoding="utf-8")
if "tc-invnochat" in s:
    print("already patched:", path); sys.exit(0)
assert "tc-invinline" in s, "run invite-inline/patch.py first"
assert s.count("</head>") == 1
s = s.replace("</head>", """<style id="tc-invnochat">
.fo-send>.fx-sh{grid-template-columns:repeat(3,minmax(0,1fr))}
.fo-send>.fx-sh>[data-sh=chat]{display:none}
</style>
</head>""")
path.write_text(s, encoding="utf-8")
print("patched:", path)
