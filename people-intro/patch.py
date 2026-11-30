#!/usr/bin/env python3
"""People page intro, Gabriele's wording 2026-11-30. Replaces EN + IT/ES/EL in every page and dictionary. Idempotent."""
import pathlib, subprocess
R = pathlib.Path(__file__).resolve().parent.parent
P = [("The hosts and regulars behind the tables. Follow someone and we'll tell you when they host next.", "Meet the hosts and regulars behind the tables. Follow someone and we'll let you know when they're hosting again."),
     ("The hosts and regulars behind the tables. Follow someone and we\\'ll tell you when they host next.", "Meet the hosts and regulars behind the tables. Follow someone and we\\'ll let you know when they\\'re hosting again."),
     ("Gli host e gli habitué dietro i tavoli. Segui qualcuno e ti diremo quando ospita di nuovo.", "Conosci gli host e gli habitué dietro i tavoli. Segui qualcuno e ti avviseremo quando ospiterà di nuovo."),
     ("Los anfitriones y habituales detrás de las mesas. Sigue a alguien y te avisaremos cuando organice otra mesa.", "Conoce a los anfitriones y habituales detrás de las mesas. Sigue a alguien y te avisaremos cuando vuelva a organizar una mesa."),
     ("Οι οικοδεσπότες και οι τακτικοί πίσω από τα τραπέζια. Ακολούθησε κάποιον και θα σου πούμε πότε φιλοξενεί ξανά.", "Γνώρισε τους οικοδεσπότες και τους τακτικούς πίσω από τα τραπέζια. Ακολούθησε κάποιον και θα σε ειδοποιήσουμε όταν ξαναφιλοξενεί.")]
files = subprocess.run(['grep', '-rlF', 'The hosts and regulars behind the tables', str(R), '--include=*.html', '--include=*.txt', '--include=*.js', '--include=*.py', '--include=*.json'], capture_output=True, text=True).stdout.split()
for f in files:
    if '/people-intro/' in f or '/.git/' in f: continue
    p = pathlib.Path(f); s = p.read_text(encoding='utf-8'); o = s
    for a, b in P:
        s = s.replace(a, b)
    if s != o: p.write_text(s, encoding='utf-8'); print('patched', p.relative_to(R))
