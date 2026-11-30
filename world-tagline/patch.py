#!/usr/bin/env python3
"""World + landing hero tagline (Gabriele 2026-11-30): "Small tables. Real people. A world of conversations." Idempotent."""
import os, re, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NEW = "Small tables. Real people. A world of conversations."
TR = ["Piccoli tavoli. Persone vere. Un mondo di conversazioni.",
      "Mesas pequeñas. Gente real. Un mundo de conversaciones.",
      "Μικρά τραπέζια. Αληθινοί άνθρωποι. Ένας κόσμος από συζητήσεις."]
OLD_WORLD = re.compile(r'(<h1>The world, talking</h1>\s*<p>).*?(</p>)', re.S)
OLD_LAND = re.compile(r'(<h1 class="lp-h">The world, talking</h1>\s*<p>).*?(</p>)', re.S)
FILES = ["world/timecapsule-world.html", "landing/world-base.html", "help/live-pages/world.html",
         "invite/pages/world.html", "landing/timecapsule-landing.html",
         "landing/timecapsule-landing-artifact.html", "landing/body.html"]
for rel in FILES:
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p): continue
    s = open(p, encoding="utf-8").read(); t = s
    t = OLD_WORLD.sub(lambda m: m.group(1) + NEW + m.group(2), t)
    t = OLD_LAND.sub(lambda m: m.group(1) + NEW + m.group(2), t)
    t = t.replace("<p>Small tables. Real people. Ideas worth sharing.</p>", "<p>" + NEW + "</p>")
    entry = json.dumps(NEW, ensure_ascii=False) + ":" + json.dumps(TR, ensure_ascii=False) + ","
    if json.dumps(NEW, ensure_ascii=False) + ":" not in t:
        t = t.replace("window.TCI18N_DICT={", "window.TCI18N_DICT={" + entry, 1)
    if t != s:
        open(p, "w", encoding="utf-8").write(t); print("patched", rel)
for rel, line in [("landing/dict-landing.txt", NEW + "|" + TR[0] + "|" + TR[1]), ("i18n/dict-el.txt", NEW + "|" + TR[2])]:
    p = os.path.join(ROOT, rel); s = open(p, encoding="utf-8").read()
    if line not in s:
        open(p, "a", encoding="utf-8").write(("" if s.endswith("\n") else "\n") + line + "\n"); print("added", rel)
