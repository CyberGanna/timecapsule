#!/usr/bin/env python3
"""Hero tagline on World + landing (Gabriele 2026-11-30): on phones "A world of conversations."
goes on its own line. Run AFTER world-tagline/patch.py. Idempotent."""
import os, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = "<p>Small tables. Real people. A world of conversations.</p>"
NEW = '<p class="tc-tl"><span>Small tables. Real people.</span> <span class="tl2">A world of conversations.</span></p>'
CSS = '<style id="tc-tl-break">@media (max-width:700px){.tc-tl .tl2{display:block}}</style>'
PARTS = {"Small tables. Real people.": ["Piccoli tavoli. Persone vere.", "Mesas pequeñas. Gente real.", "Μικρά τραπέζια. Αληθινοί άνθρωποι."],
         "A world of conversations.": ["Un mondo di conversazioni.", "Un mundo de conversaciones.", "Ένας κόσμος από συζητήσεις."]}
FILES = ["world/timecapsule-world.html", "landing/world-base.html", "help/live-pages/world.html",
         "invite/pages/world.html", "landing/timecapsule-landing.html",
         "landing/timecapsule-landing-artifact.html", "landing/body.html"]
for rel in FILES:
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p): continue
    s = open(p, encoding="utf-8").read(); t = s.replace(OLD, NEW)
    for k, v in PARTS.items():
        if "window.TCI18N_DICT={" in t and json.dumps(k, ensure_ascii=False) + ":" not in t:
            t = t.replace("window.TCI18N_DICT={", "window.TCI18N_DICT={" + json.dumps(k, ensure_ascii=False) + ":" + json.dumps(v, ensure_ascii=False) + ",", 1)
    if NEW in t and 'id="tc-tl-break"' not in t and "</body>" in t:
        i = t.rfind("</body>"); t = t[:i] + CSS + t[i:]
    if t != s:
        open(p, "w", encoding="utf-8").write(t); print("patched", rel)
for rel, lines in [("landing/dict-landing.txt", [k + "|" + v[0] + "|" + v[1] for k, v in PARTS.items()]),
                   ("i18n/dict-el.txt", [k + "|" + v[2] for k, v in PARTS.items()])]:
    p = os.path.join(ROOT, rel); s = open(p, encoding="utf-8").read()
    add = [l for l in lines if l not in s]
    if add:
        open(p, "a", encoding="utf-8").write(("" if s.endswith("\n") else "\n") + "\n".join(add) + "\n"); print("added", rel)
