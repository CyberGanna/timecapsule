#!/usr/bin/env python3
"""Rename "Create a table" to "Host a table" everywhere (Gabriele 2026-11-30). Idempotent.
"Start table" stays the host's button that opens the live call."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAIRS = [
 # Create page submit button (Gabriele 2026-11-30). Emails keep "Open the table" (it opens the table page there).
 ('id="create">Open the table<', 'id="create">Host this table<'),
 ('"Open it now":"Open the table"', '"Host it now":"Host this table"'),
 ('"Open the table":["Apri il tavolo","Abrir la mesa","Άνοιξε το τραπέζι"]', '"Open the table":["Apri il tavolo","Abrir la mesa","Άνοιξε το τραπέζι"],"Host this table":["Ospita questo tavolo","Organiza esta mesa","Φιλοξένησε αυτό το τραπέζι"],"Host it now":["Ospitalo ora","Organízala ahora","Φιλοξένησέ το τώρα"]'),
 # "Open a table" also becomes "Host a table" (Gabriele 2026-11-30). Longer strings first.
 ("Be the first. Open a table, and", "Be the first. Host a table, and"),
 ("Sii il primo. Apri un tavolo e", "Sii il primo. Ospita un tavolo e"),
 ("Sé el primero. Abre una mesa y", "Sé el primero. Organiza una mesa y"),
 ("Γίνε ο πρώτος. Άνοιξε ένα τραπέζι και", "Γίνε ο πρώτος. Φιλοξένησε ένα τραπέζι και"),
 ("Open a table about it and be the first.", "Host a table about it and be the first."),
 ("Apri un tavolo su questo e sii il primo.", "Ospita un tavolo su questo e sii il primo."),
 ("Abre una mesa sobre esto y sé el primero.", "Organiza una mesa sobre esto y sé el primero."),
 ("Άνοιξε ένα τραπέζι γι' αυτό και γίνε ο πρώτος.", "Φιλοξένησε ένα τραπέζι γι' αυτό και γίνε ο πρώτος."),
 ("When someone you follow opens a new table.", "When someone you follow hosts a new table."),
 ("Quando qualcuno che segui apre un nuovo tavolo.", "Quando qualcuno che segui ospita un nuovo tavolo."),
 ("Cuando alguien a quien sigues abre una nueva mesa.", "Cuando alguien a quien sigues organiza una nueva mesa."),
 ("Όταν κάποιος που ακολουθείς ανοίγει νέο τραπέζι.", "Όταν κάποιος που ακολουθείς φιλοξενεί νέο τραπέζι."),
 ("when they create a table", "when they host a table"),
 ('"Open a table":["Apri un tavolo","Abrir una mesa","Άνοιξε ένα τραπέζι"]', '"Host a table":["Ospita un tavolo","Organiza una mesa","Φιλοξένησε τραπέζι"]'),
 ("Open a table|Apri un tavolo|Abrir una mesa\n", ""),
 ("Open a table|Άνοιξε ένα τραπέζι\n", ""),
 (">Open a table<", ">Host a table<"),
 (':"Open a table")', ':"Host a table")'),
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
