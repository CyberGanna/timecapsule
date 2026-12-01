#!/usr/bin/env python3
"""Invite page intro, Gabriele 2026-11-30 ("sign up", not "sign in"). EN + IT/ES/EL everywhere. Idempotent."""
import pathlib, subprocess
R = pathlib.Path(__file__).resolve().parent.parent
P = [("Conversations are better with people you know. Invite someone, and when they sign in you both receive free TimeCoins.",
      "Conversations are better when shared with people you know. Invite a friend, and when they sign up, you both receive free TimeCoins."),
     ("Le conversazioni sono migliori con chi conosci. Invita qualcuno e, quando accede, ricevete entrambi TimeCoins gratis.",
      "Le conversazioni sono migliori quando le condividi con chi conosci. Invita un amico e, quando si iscrive, ricevete entrambi TimeCoins gratis."),
     ("Las conversaciones son mejores con gente que conoces. Invita a alguien y, cuando inicie sesión, los dos recibís TimeCoins gratis.",
      "Las conversaciones son mejores cuando las compartes con gente que conoces. Invita a un amigo y, cuando se registre, los dos recibís TimeCoins gratis."),
     ("Οι κουβέντες είναι καλύτερες με ανθρώπους που ξέρεις. Κάλεσε κάποιον και όταν συνδεθεί παίρνετε και οι δύο δωρεάν TimeCoins.",
      "Οι κουβέντες είναι καλύτερες όταν τις μοιράζεσαι με ανθρώπους που ξέρεις. Κάλεσε έναν φίλο και, όταν εγγραφεί, παίρνετε και οι δύο δωρεάν TimeCoins.")]
for f in subprocess.run(['grep', '-rlF', P[0][0], str(R), '--include=*.html', '--include=*.txt', '--include=*.py', '--include=*.js'], capture_output=True, text=True).stdout.split():
    if '/invite-intro/' in f or '/.git/' in f: continue
    p = pathlib.Path(f); s = p.read_text(encoding='utf-8'); o = s
    for a, b in P: s = s.replace(a, b)
    if s != o: p.write_text(s, encoding='utf-8'); print('patched', p.relative_to(R))
