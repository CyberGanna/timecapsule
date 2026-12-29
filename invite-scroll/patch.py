#!/usr/bin/env python3
"""Invite page: opening the tables list slides the page up, so the two rows don't compete.

Gabriele 2026-12-29: "when I click on invite to a table I would make the page scroll up so
the first portion doesn't compete with the second. Otherwise the buttons on top mix with the
one of the table invite."
"Invite them to a table" stops right under the header; the main link and its share buttons
are out of sight. Closing the list slides back to the top. No animation for people who asked
their device for less motion.

Patches invite/timecapsule-invite.html, after invite-nochat/patch.py. Idempotent: tc-invscroll.
"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "invite" / "timecapsule-invite.html"
s = path.read_text(encoding="utf-8")
if "tc-invscroll" in s:
    print("already patched:", path); sys.exit(0)
assert "tc-invnochat" in s, "run invite-nochat/patch.py first"
a = "function open(v){if(!v)pick(null);menu.hidden=!v;btn.setAttribute('aria-expanded',v)}"
assert s.count(a) == 1
s = s.replace(a, a[:-1] + """;
  /* tc-invscroll */
  var hd=document.getElementById('tch'),y=v?btn.getBoundingClientRect().top+window.pageYOffset-(hd?hd.offsetHeight:0)-10:0;
  window.scrollTo({top:Math.max(0,y),behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})}""")
path.write_text(s, encoding="utf-8")
print("patched:", path)
