#!/usr/bin/env python3
"""Landing promises 2 and 4 back to the original wording (Gabriele 2026-11-30). Run after promises-split. Idempotent.
Old strings still have their IT/ES/EL entries in the dictionaries."""
import pathlib
R = pathlib.Path(__file__).resolve().parent.parent / 'landing'
S = [("No last name required", "A first name is enough"),
     ("Join with just your first name. Share only as much about yourself as you choose.", "Join with your first name or an alias. No surname needed."),
     ("Choose how you appear", "Your words, your choice"),
     ("At every table, use your name, an alias, or take part anonymously. You can change it any time.", "Anyone at the table can appear anonymously, and change it any time.")]
for f in ['body.html', 'timecapsule-landing.html', 'timecapsule-landing-artifact.html']:
    p = R / f; s = p.read_text(encoding='utf-8'); o = s
    for a, b in S: s = s.replace('>' + a + '<', '>' + b + '<')
    if s != o: p.write_text(s, encoding='utf-8'); print('patched', f)
