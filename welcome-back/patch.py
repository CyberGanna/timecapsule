"""Gabriele 2026-12-09: "Shall we add a ! after Welcome back?" Yes: the join pop-up heading for a table
you already sat at now reads "Welcome back!" (IT "Bentornato!", ES "¡Bienvenido de nuevo!"; the existing
Greek line just gets its "!" so it keeps working). "Ready to join?" is unchanged.
Run after satlock/patch.py (which writes the heading). Idempotent, marker: the string itself.
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['help/live-pages/agenda.html', 'invite/pages/agenda.html', 'table-detail/timecapsule-table.html']
T_OLD = '?"Welcome back":"Ready to join?"'
T_NEW = '?"Welcome back!":"Ready to join?"'
D_OLD = '"Welcome back":["Bentornato","Bienvenido de nuevo","Καλώς ήρθες ξανά"]'
D_NEW = D_OLD + ',"Welcome back!":["Bentornato!","¡Bienvenido de nuevo!","Καλώς ήρθες ξανά!"]'
for rel in FILES:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    if T_NEW in s: print('already', rel); continue
    assert s.count(T_OLD) == 1 and D_OLD in s, rel
    s = s.replace(T_OLD, T_NEW).replace(D_OLD, D_NEW, 1)
    open(p, 'w', encoding='utf8').write(s); print(rel)
