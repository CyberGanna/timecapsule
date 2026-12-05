"""Conversations page bottom band copy (Gabriele 2026-12-05): mentions video, no "record"/"save".
Idempotent text swap in built page, body and dicts. Run from repo root. Re-run after rebuilding the Conversations page (before fouc/)."""
R=[("Every table can keep its record","Missed a table? Pick it up here"),
   ("At the end of a table, the host can save the transcript and notes here. Anyone can appear anonymously.",
    "When a table ends, its video, transcript and notes land here, ready to revisit and pick up again. Everyone chooses to appear as themselves or anonymously."),
   ("Ogni tavolo può conservare la sua traccia","Ti sei perso un tavolo? Riprendilo qui"),
   ("Alla fine di un tavolo, l'host può salvare qui la trascrizione e le note. Chiunque può apparire in forma anonima.",
    "Quando un tavolo finisce, il video, la trascrizione e le note arrivano qui, pronti da rivedere e da riprendere. Ognuno sceglie se apparire come sé stesso o in forma anonima."),
   ("Cada mesa puede guardar su registro","¿Te perdiste una mesa? Retómala aquí"),
   ("Al final de una mesa, el anfitrión puede guardar aquí la transcripción y las notas. Cualquiera puede aparecer de forma anónima.",
    "Cuando una mesa termina, su vídeo, la transcripción y las notas llegan aquí, listos para volver a ellos y retomarlos. Cada persona elige si aparece como sí misma o de forma anónima."),
   ("Κάθε τραπέζι μπορεί να κρατήσει το αρχείο του","Έχασες ένα τραπέζι; Πιάσ' το ξανά εδώ"),
   ("Στο τέλος ενός τραπεζιού, ο οικοδεσπότης μπορεί να αποθηκεύσει εδώ την απομαγνητοφώνηση και τις σημειώσεις. Ο καθένας μπορεί να εμφανίζεται ανώνυμα.",
    "Όταν τελειώνει ένα τραπέζι, το βίντεο, η απομαγνητοφώνηση και οι σημειώσεις έρχονται εδώ, έτοιμα να τα ξαναδείς και να τα πιάσεις ξανά. Ο καθένας επιλέγει αν θα εμφανίζεται ως ο εαυτός του ή ανώνυμα.")]
# Earlier draft headings (option A) -> final heading (Karim chose B's title)
R+=[("Every table can continue here","Missed a table? Pick it up here"),("Ogni tavolo può continuare qui","Ti sei perso un tavolo? Riprendilo qui"),
    ("Cada mesa puede continuar aquí","¿Te perdiste una mesa? Retómala aquí"),("Κάθε τραπέζι μπορεί να συνεχιστεί εδώ","Έχασες ένα τραπέζι; Πιάσ' το ξανά εδώ")]
for f in ["library/dict-disc-el.txt","library/dict-disc.txt","library/disc-body.html","help/live-pages/discussions.html","i18n/dict-el.txt"]:
    s=open(f,encoding='utf-8').read(); o=s
    for a,b in R: s=s.replace(a,b)
    if s!=o: open(f,'w',encoding='utf-8').write(s); print('patched',f)
