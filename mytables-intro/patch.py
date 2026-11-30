#!/usr/bin/env python3
"""My tables intro, Gabriele 2026-11-30. EN + ES/EL tweaks everywhere. Idempotent."""
import pathlib, subprocess
R = pathlib.Path(__file__).resolve().parent.parent
P = [("The tables you host and the chairs you saved, with everything you need to run them.",
      "The tables you host and the chairs you've saved, with everything you need to manage them."),
     ("con todo lo necesario para llevarlas.", "con todo lo necesario para gestionarlas."),
     ("με όλα όσα χρειάζεσαι για να τα τρέξεις.", "με όλα όσα χρειάζεσαι για να τα διαχειριστείς.")]
for f in subprocess.run(['grep', '-rlF', 'The tables you host and the chairs you saved', str(R), '--include=*.html', '--include=*.txt', '--include=*.py', '--include=*.js'], capture_output=True, text=True).stdout.split():
    if '/mytables-intro/' in f or '/.git/' in f: continue
    p = pathlib.Path(f); s = p.read_text(encoding='utf-8'); o = s
    for a, b in P: s = s.replace(a, b)
    if s != o: p.write_text(s, encoding='utf-8'); print('patched', p.relative_to(R))
