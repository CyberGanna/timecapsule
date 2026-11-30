#!/usr/bin/env python3
"""'Tables people are asking for' ? box copy, Gabriele 2026-11-30. Pairwise replacements of EN text and its IT/ES/EL
translations in every page, dictionary and table-ideas/patch.py. Idempotent."""
import pathlib, subprocess
R = pathlib.Path(__file__).resolve().parent.parent
P = [("someone ready to host can bring it to life", "someone willing to host can bring it to life"),
     ("qualcuno pronto a ospitare può darle vita", "qualcuno disposto a ospitare può darle vita"),
     ("alguien listo para organizar puede hacerla realidad", "alguien dispuesto a organizar puede hacerla realidad"),
     ("Host one that people are asking for.", "Host a conversation people are asking for."),
     ("Ospitarne uno che le persone stanno chiedendo.", "Ospitare una conversazione che le persone stanno chiedendo."),
     ("Organizar una que la gente está pidiendo.", "Organizar una conversación que la gente está pidiendo."),
     ("Να φιλοξενήσεις ένα που ζητούν οι άλλοι.", "Να φιλοξενήσεις μια συζήτηση που ζητούν οι άλλοι."),
     ("Your TimeCoins go to the host only after the table has happened.", "Your TimeCoins go to the host only after the table has taken place.")]
out = subprocess.run(['grep', '-rlE', 'someone ready to host|Host one that people are asking for|after the table has happened', str(R),
                      '--include=*.html', '--include=*.txt', '--include=*.js', '--include=*.py'], capture_output=True, text=True).stdout.split()
for f in out:
    if '/ideas-help-copy/' in f or '/.git/' in f: continue
    p = pathlib.Path(f); s = p.read_text(encoding='utf-8'); o = s
    for a, b in P: s = s.replace(a, b)
    if s != o: p.write_text(s, encoding='utf-8'); print('patched', p.relative_to(R))
