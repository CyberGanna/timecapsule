#!/usr/bin/env python3
"""Rename "Create a table" to "Host a table" everywhere (Gabriele 2026-11-30). Idempotent.
"Start table" stays the host's button that opens the live call."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAIRS = [
 ("Create a Table", "Host a Table"),
 ("Create a table", "Host a table"),
 ("Crea un tavolo", "Ospita un tavolo"),
 ("Crear una mesa", "Organiza una mesa"),
 ("Δημιούργησε τραπέζι", "Φιλοξένησε τραπέζι"),
]
SKIP = {".git", "node_modules", "host-a-table"}
n = 0
for d, dirs, files in os.walk(ROOT):
    dirs[:] = [x for x in dirs if x not in SKIP]
    for f in files:
        if not f.endswith((".html", ".txt", ".js", ".py", ".json", ".md")): continue
        p = os.path.join(d, f)
        try: s = open(p, encoding="utf-8").read()
        except Exception: continue
        t = s
        for a, b in PAIRS: t = t.replace(a, b)
        if t != s:
            open(p, "w", encoding="utf-8").write(t); n += 1
print(n, "files patched")
