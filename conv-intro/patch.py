#!/usr/bin/env python3
"""Conversations page intro, Gabriele's wording 2026-11-30. Replaces EN + IT/ES/EL everywhere. Idempotent."""
import pathlib
R = pathlib.Path(__file__).resolve().parent.parent
P = [
("Conversations are what a table leaves behind, saved when it ends and sorted by topic. Read what was said, then ask the host for a chair at the next round, and help write what comes next.",
 "Conversations are what a table leaves behind. Saved when a table ends and organized by topic, they let you revisit what was said, then ask the host for a chair at the next round and help write what comes next."),
("Le conversazioni sono ciò che un tavolo lascia dietro di sé, salvate alla fine e divise per argomento. Leggi cosa si è detto, poi chiedi all'host una sedia al prossimo giro, e aiuta a scrivere ciò che viene dopo.",
 "Le conversazioni sono ciò che un tavolo lascia dietro di sé. Salvate alla fine di un tavolo e organizzate per argomento, ti permettono di rileggere cosa si è detto, poi chiedere all'host una sedia al prossimo giro e aiutare a scrivere ciò che viene dopo."),
("Las conversaciones son lo que una mesa deja tras de sí, guardadas al terminar y ordenadas por tema. Lee lo que se dijo, pide al anfitrión una silla en la próxima ronda y ayuda a escribir lo que viene.",
 "Las conversaciones son lo que una mesa deja tras de sí. Guardadas al terminar una mesa y organizadas por tema, te permiten volver a lo que se dijo, pedir al anfitrión una silla en la próxima ronda y ayudar a escribir lo que viene."),
("Οι συζητήσεις είναι ό,τι αφήνει πίσω του ένα τραπέζι, αποθηκευμένες όταν τελειώνει και ταξινομημένες ανά θέμα. Διάβασε τι ειπώθηκε, ζήτα από τον οικοδεσπότη μια καρέκλα στον επόμενο γύρο και βοήθησε να γραφτεί η συνέχεια.",
 "Οι συζητήσεις είναι ό,τι αφήνει πίσω του ένα τραπέζι. Αποθηκεύονται όταν τελειώνει το τραπέζι και οργανώνονται ανά θέμα, ώστε να ξαναδιαβάζεις τι ειπώθηκε, να ζητάς από τον οικοδεσπότη μια καρέκλα στον επόμενο γύρο και να βοηθάς να γραφτεί η συνέχεια."),
]
for f in ['help/live-pages/discussions.html', 'library/disc-body.html', 'library/dict-disc.txt', 'library/dict-disc-el.txt', 'library/patch_disc_intro.py', 'i18n/dict-el.txt']:
    p = R / f
    if not p.exists(): continue
    s = p.read_text(encoding='utf-8'); o = s
    for a, b in P: s = s.replace(a, b)
    if s != o: p.write_text(s, encoding='utf-8'); print('patched', f)
