"""Gabriele 2026-11-30: listeners hear a table about 15 seconds behind live (was 30).
Plain idempotent replacements in every page, the Greek dictionary and listener-ask/patch.py.
Usage: python3 listen-delay/patch.py"""
import os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = [("about 30 seconds behind live", "about 15 seconds behind live"),
     ("circa 30 secondi dopo la diretta", "circa 15 secondi dopo la diretta"),
     ("unos 30 segundos tras el directo", "unos 15 segundos tras el directo"),
     ("unos 30 segundos después del directo", "unos 15 segundos después del directo"),
     ("περίπου 30 δευτερόλεπτα", "περίπου 15 δευτερόλεπτα")]
files = subprocess.run(['git', 'grep', '-lF', '-e', R[0][0], '-e', R[1][0], '-e', R[2][0], '-e', R[3][0], '-e', R[4][0], '--', '*.html', '*.txt', '*.py', '*.md'],
                       cwd=ROOT, capture_output=True, text=True).stdout.split()
for rel in files:
    if rel.startswith('listen-delay/'): continue
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read(); o = s
    for a, b in R: s = s.replace(a, b)
    if s != o: open(p, 'w', encoding='utf8').write(s); print('patched', rel)
