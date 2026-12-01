#!/usr/bin/env python3
"""My universe and My conversations intros, Gabriele 2026-11-30. EN + IT/ES/EL everywhere. Idempotent."""
import pathlib, subprocess
R = pathlib.Path(__file__).resolve().parent.parent
P = [("The books and films that shaped how you think, sorted by topic. Add one and it joins the map on your profile.",
      "The books and films that shape how you think, organized by topic. Add a favourite and it becomes part of the map on your profile."),
     ("I libri e i film che hanno formato il tuo modo di pensare, ordinati per argomento. Aggiungine uno e comparirà sulla mappa del tuo profilo.",
      "I libri e i film che formano il tuo modo di pensare, organizzati per argomento. Aggiungi un preferito e diventerà parte della mappa del tuo profilo."),
     ("Los libros y las películas que formaron tu manera de pensar, ordenados por tema. Añade uno y aparecerá en el mapa de tu perfil.",
      "Los libros y las películas que forman tu manera de pensar, organizados por tema. Añade un favorito y pasará a formar parte del mapa de tu perfil."),
     ("Τα βιβλία και οι ταινίες που διαμόρφωσαν τη σκέψη σου, ταξινομημένα ανά θέμα. Πρόσθεσε ένα και θα εμφανιστεί στον χάρτη του προφίλ σου.",
      "Τα βιβλία και οι ταινίες που διαμορφώνουν τη σκέψη σου, οργανωμένα ανά θέμα. Πρόσθεσε ένα αγαπημένο και θα γίνει μέρος του χάρτη στο προφίλ σου."),
     ("What your tables left behind, saved and sorted by topic. Read one again, or pick it up for a new round.",
      "What your tables leave behind, saved and organized by topic. Revisit a conversation or pick it up in a new round."),
     ("Ciò che i tuoi tavoli hanno lasciato, salvato e ordinato per argomento. Rileggi una conversazione o riprendila per un nuovo giro.",
      "Ciò che i tuoi tavoli lasciano, salvato e organizzato per argomento. Rileggi una conversazione o riprendila in un nuovo giro."),
     ("Lo que dejaron tus mesas, guardado y ordenado por tema. Vuelve a leer una conversación o retómala en una nueva ronda.",
      "Lo que dejan tus mesas, guardado y organizado por tema. Vuelve a una conversación o retómala en una nueva ronda."),
     ("Ό,τι άφησαν πίσω τα τραπέζια σου, αποθηκευμένο και ταξινομημένο ανά θέμα. Ξαναδιάβασε μια συζήτηση ή συνέχισέ τη σε έναν νέο γύρο.",
      "Ό,τι αφήνουν πίσω τα τραπέζια σου, αποθηκευμένο και οργανωμένο ανά θέμα. Ξαναδές μια συζήτηση ή συνέχισέ τη σε έναν νέο γύρο.")]
out = subprocess.run(['grep', '-rlE', 'The books and films that shaped how you think, sorted|What your tables left behind, saved and sorted', str(R),
                      '--include=*.html', '--include=*.txt', '--include=*.py', '--include=*.js'], capture_output=True, text=True).stdout.split()
for f in out:
    if '/page-intros/' in f or '/.git/' in f: continue
    p = pathlib.Path(f); s = p.read_text(encoding='utf-8'); o = s
    for a, b in P: s = s.replace(a, b)
    if s != o: p.write_text(s, encoding='utf-8'); print('patched', p.relative_to(R))
