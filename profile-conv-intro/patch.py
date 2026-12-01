#!/usr/bin/env python3
"""Profile Conversations tab intro (owner view), Gabriele 2026-11-30. EN + IT/ES/EL everywhere. Idempotent."""
import pathlib, subprocess
R = pathlib.Path(__file__).resolve().parent.parent
P = [("Transcripts and notes saved after your tables, by topic. Each one can be picked up again.",
      "Content from your tables, saved and organized by topic. Every conversation can be revisited and picked up again."),
     ("Trascrizioni e note salvate dopo i tuoi tavoli, per tema. Ognuna si può riprendere.",
      "I contenuti dei tuoi tavoli, salvati e organizzati per tema. Ogni conversazione si può rileggere e riprendere."),
     ("Transcripciones y notas guardadas después de tus mesas, por tema. Cada una se puede retomar.",
      "El contenido de tus mesas, guardado y organizado por tema. Cada conversación se puede volver a consultar y retomar."),
     ("Απομαγνητοφωνήσεις και σημειώσεις από τα τραπέζια σου, ανά θέμα. Κάθε συζήτηση μπορεί να συνεχιστεί.",
      "Το περιεχόμενο από τα τραπέζια σου, αποθηκευμένο και οργανωμένο ανά θέμα. Κάθε συζήτηση μπορείς να την ξαναδείς και να τη συνεχίσεις.")]
for f in subprocess.run(['grep', '-rlF', 'Transcripts and notes saved after your tables', str(R), '--include=*.html', '--include=*.txt', '--include=*.py', '--include=*.js'], capture_output=True, text=True).stdout.split():
    if '/profile-conv-intro/' in f or '/.git/' in f: continue
    p = pathlib.Path(f); s = p.read_text(encoding='utf-8'); o = s
    for a, b in P: s = s.replace(a, b)
    if s != o: p.write_text(s, encoding='utf-8'); print('patched', p.relative_to(R))
