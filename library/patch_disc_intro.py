"""Conversations page intro copy (Gabriele 2026-11-19). Idempotent text swap in page, body and dicts."""
R=[("Conversations saved at the end of their tables, sorted by topic. Read what was said, then ask the host to join the next round.",
    "Conversations are what a table leaves behind. Saved when a table ends and organized by topic, they let you revisit what was said, then ask the host for a chair at the next round and help write what comes next."),
   ("Conversazioni salvate alla fine dei loro tavoli, divise per argomento. Leggi cosa si è detto, poi chiedi all'host di unirti al prossimo giro.",
    "Le conversazioni sono ciò che un tavolo lascia dietro di sé. Salvate alla fine di un tavolo e organizzate per argomento, ti permettono di rileggere cosa si è detto, poi chiedere all'host una sedia al prossimo giro e aiutare a scrivere ciò che viene dopo."),
   ("Conversaciones guardadas al final de sus mesas, ordenadas por tema. Lee lo que se dijo y pide al anfitrión unirte a la próxima ronda.",
    "Las conversaciones son lo que una mesa deja tras de sí. Guardadas al terminar una mesa y organizadas por tema, te permiten volver a lo que se dijo, pedir al anfitrión una silla en la próxima ronda y ayudar a escribir lo que viene."),
   ("Συζητήσεις που αποθηκεύτηκαν στο τέλος των τραπεζιών τους, ανά θέμα. Διάβασε τι ειπώθηκε και ζήτα από τον οικοδεσπότη να μπεις στον επόμενο γύρο.",
    "Οι συζητήσεις είναι ό,τι αφήνει πίσω του ένα τραπέζι. Αποθηκεύονται όταν τελειώνει το τραπέζι και οργανώνονται ανά θέμα, ώστε να ξαναδιαβάζεις τι ειπώθηκε, να ζητάς από τον οικοδεσπότη μια καρέκλα στον επόμενο γύρο και να βοηθάς να γραφτεί η συνέχεια.")]
for f in ["library/dict-disc-el.txt","library/dict-disc.txt","library/disc-body.html","help/live-pages/discussions.html","i18n/dict-el.txt"]:
    s=open(f).read(); o=s
    for a,b in R: s=s.replace(a,b)
    if s!=o: open(f,'w').write(s); print('patched',f)
