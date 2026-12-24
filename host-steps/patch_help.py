"""FAQ and Guides say what Host a table does now: it goes live straight away, planning is optional (2026-12-23).
Plain text replacements, idempotent. Re-run after rebuilding the help or legal pages, before fouc/.
Greek is paused: its old translation stays under the new English key."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['help/faq-body.html', 'help/guides-body.html', 'help/dict-help.txt', 'help/timecapsule-faq.html',
         'help/timecapsule-guides.html', 'legal/timecapsule-legal.html', 'legal/guides-live.html', 'i18n/dict-el.txt']
REP = [
 ("write your question, pick a time and open it.", "write your question and choose Host it now. Your table opens straight away. To set a day and time instead, choose Plan it for later."),
 ("scrivi la tua domanda, scegli un orario e aprilo.", "scrivi la tua domanda e scegli Ospitalo ora. Il tavolo si apre subito. Per fissare giorno e ora scegli Programmalo per dopo."),
 ("escribe tu pregunta, elige una hora y ábrela.", "escribe tu pregunta y elige Organízala ahora. La mesa se abre enseguida. Para fijar día y hora elige Planéala para más tarde."),
 ("Start now, later today or on a date you pick.", "Your table opens right now, unless you choose Plan it for later and set a day and time."),
 ("Inizia ora, più tardi oggi o in una data a scelta.", "Il tavolo si apre subito, a meno che tu non scelga Programmalo per dopo e fissi giorno e ora."),
 ("Empieza ahora, más tarde hoy o en la fecha que elijas.", "La mesa se abre enseguida, a menos que elijas Planéala para más tarde y fijes día y hora."),
]
for f in FILES:
    p = os.path.join(ROOT, f)
    h = o = open(p, encoding='utf8').read()
    for a, b in REP: h = h.replace(a, b)
    if h != o: open(p, 'w', encoding='utf8').write(h); print('patched', f)
