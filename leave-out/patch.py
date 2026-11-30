"""Gabriele 2026-11-30: the quiet removal link reads "Something you'd rather leave out?"
(was "Something you'd rather not keep?"). Everywhere: link, Settings pointer, dictionaries, EN/IT/ES/EL.
Idempotent plain replacements. Run after appear/patch.py on any rebuilt page.
Usage: python3 leave-out/patch.py"""
import os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = [("Something you'd rather not keep?", "Something you'd rather leave out?"),
     ("C'è qualcosa che preferisci non conservare?", "C'è qualcosa che preferisci lasciare fuori?"),
     ("¿Algo que prefieres no guardar?", "¿Algo que prefieres dejar fuera?"),
     ("Κάτι που προτιμάς να μην κρατηθεί;", "Κάτι που προτιμάς να μείνει έξω;")]
files = subprocess.run(['git', 'grep', '-l', '-e', R[0][0], '-e', R[1][0], '-e', R[2][0], '-e', R[3][0], '--', '*.html', '*.txt'],
                       cwd=ROOT, capture_output=True, text=True).stdout.split()
for rel in files:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read(); o = s
    for a, b in R: s = s.replace(a, b)
    if s != o: open(p, 'w', encoding='utf8').write(s); print('patched', rel)
