#!/usr/bin/env python3
"""The sample note on a private invite reads like a person wrote it
(Gabriele 2026-12-29 12:15 AM ET: "this copy is strange").
Was: "Gabriele, a small group, mostly people from the Camus table. I'd love to have your voice in it."
Safe to run twice. Run before lang-dormant/ and fouc/."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = "Gabriele, a small group, mostly people from the Camus table. I’d love to have your voice in it."
NEW = "Gabriele, I’m bringing together a few people from the Camus table. I’d love you to join us."
for f in ["table-detail/timecapsule-table.html", "help/live-pages/table.html", "invite/pages/table.html", "table-detail/src/h_page.js"]:
    p = os.path.join(ROOT, f); s = open(p, encoding="utf8").read()
    if OLD in s: open(p, "w", encoding="utf8").write(s.replace(OLD, NEW)); print("patched", f)
    else: print("already patched" if NEW in s else "NOT FOUND", f)
