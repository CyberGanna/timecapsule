#!/usr/bin/env python3
"""Settings and Guides intros (Gabriele 2026-11-30): "Your account, your notifications, and who can find you." Idempotent."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAIRS = [
 # Guides intro (Gabriele 2026-11-30)
 ("Five short reads to find your way around, plus quick answers in the FAQ.", "Five short reads to help you find your way around, plus quick answers in the FAQ."),
 ("Cinque letture brevi per orientarti, più le risposte rapide delle FAQ.", "Cinque letture brevi per aiutarti a orientarti, più le risposte rapide delle FAQ."),
 ("Cinco lecturas breves para orientarte, y respuestas rápidas en las preguntas frecuentes.", "Cinco lecturas breves para ayudarte a orientarte, y respuestas rápidas en las preguntas frecuentes."),
 ("Πέντε σύντομα κείμενα για να βρεις τον δρόμο σου, και γρήγορες απαντήσεις στις συχνές ερωτήσεις.", "Πέντε σύντομα κείμενα που σε βοηθούν να βρεις τον δρόμο σου, και γρήγορες απαντήσεις στις συχνές ερωτήσεις."),
 ("Your account, what we tell you, and who can find you.", "Your account, your notifications, and who can find you."),
 ("Il tuo account, cosa ti comunichiamo e chi può trovarti.", "Il tuo account, le tue notifiche e chi può trovarti."),
 ("Tu cuenta, lo que te contamos y quién puede encontrarte.", "Tu cuenta, tus notificaciones y quién puede encontrarte."),
 ("Ο λογαριασμός σου, τι σου λέμε και ποιος μπορεί να σε βρει.", "Ο λογαριασμός σου, οι ειδοποιήσεις σου και ποιος μπορεί να σε βρει."),
]
SKIP = {".git", "node_modules"}
n = 0
for d, dirs, files in os.walk(ROOT):
    dirs[:] = [x for x in dirs if x not in SKIP]
    for f in files:
        if not f.endswith((".html", ".txt", ".js")) : continue
        p = os.path.join(d, f)
        try: s = open(p, encoding="utf-8").read()
        except Exception: continue
        t = s
        for a, b in PAIRS: t = t.replace(a, b)
        if t != s:
            open(p, "w", encoding="utf-8").write(t); n += 1; print("patched", os.path.relpath(p, ROOT))
print(n, "files")
