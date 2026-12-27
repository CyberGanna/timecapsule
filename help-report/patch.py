#!/usr/bin/env python3
"""FAQ and Guides after Report and Block came to the Live Table (2026-12-26, PRs #671 and #672):
- report or block at a live table: tap the picture, then the three dots (Profile keeps its three dots);
- a person you report or block leaves your screen at that table, you still hear them;
- the mind-blown button is hidden: a double tap on a picture sends it (new FAQ question).
Idempotent. Run after help-review/ and the other help patches, before lang-dormant/ and fouc/.
Greek is paused: the Greek slot of new entries holds the English text."""
import os, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# old text, (new EN, IT, ES)
REP = [
 # Guides, Report abuse
 ("Open their profile, tap the three dots next to the Follow button and choose Report. Pick a reason and, if you want, add a few words. Only our team reads it.",
  ("At a live table, tap the person's picture, then the three dots, and choose Report. Anywhere else, open their profile and tap the three dots next to the Follow button. Pick a reason and, if you want, add a few words. Only our team reads it, and nobody at the table sees that you reported.",
   "A un tavolo dal vivo, tocca il riquadro della persona, poi i tre puntini, e scegli Segnala. Altrove, apri il suo profilo e tocca i tre puntini accanto al pulsante Segui. Scegli un motivo e, se vuoi, aggiungi qualche parola. Lo legge solo il nostro team, e nessuno al tavolo vede che hai segnalato.",
   "En una mesa en vivo, toca la imagen de la persona, luego los tres puntos, y elige Denunciar. En cualquier otro lugar, abre su perfil y toca los tres puntos junto al botón Seguir. Elige un motivo y, si quieres, añade unas palabras. Solo lo lee nuestro equipo, y nadie en la mesa ve que has denunciado.")),
 ("Also block is on by default when you report. A blocked person can't see your profile or tables, sit at yours, chat or follow you. They aren't told. You can unblock in Settings.",
  ("Also block is on by default when you report. A blocked person can't see your profile or tables, sit at yours, chat or follow you. They aren't told. At a live table, the picture of a person you report or block leaves your screen. You still hear them, and a tap on their name under the pictures brings the picture back. You can unblock in Settings.",
   "Blocca anche è attivo per impostazione predefinita quando segnali. Una persona bloccata non può vedere il tuo profilo o i tuoi tavoli, sedersi ai tuoi, scriverti in chat o seguirti. Non viene avvisata. A un tavolo dal vivo, il riquadro di una persona che segnali o blocchi esce dal tuo schermo. La senti ancora, e toccando il suo nome sotto i riquadri il riquadro torna. Puoi sbloccare nelle Impostazioni.",
   "Bloquear también está activado por defecto cuando denuncias. Una persona bloqueada no puede ver tu perfil ni tus mesas, sentarse en las tuyas, chatear contigo ni seguirte. No se le avisa. En una mesa en vivo, la imagen de una persona que denuncias o bloqueas sale de tu pantalla. Sigues oyéndola, y al tocar su nombre bajo las imágenes la imagen vuelve. Puedes desbloquear en Ajustes.")),
 # FAQ
 ("Open their profile, tap the three dots next to the Follow button and choose Block or Report. Blocking is silent: they aren't told. You can see and undo blocks in Settings.",
  ("At a live table, tap the person's picture, then the three dots. Anywhere else, open their profile and tap the three dots next to the Follow button. Choose Block or Report. Blocking is silent: they aren't told. At a live table their picture leaves your screen, and you still hear them. You can see and undo blocks in Settings.",
   "A un tavolo dal vivo, tocca il riquadro della persona, poi i tre puntini. Altrove, apri il suo profilo e tocca i tre puntini accanto al pulsante Segui. Scegli Blocca o Segnala. Il blocco è silenzioso: la persona non viene avvisata. A un tavolo dal vivo il suo riquadro esce dal tuo schermo, e la senti ancora. Puoi vedere e annullare i blocchi nelle Impostazioni.",
   "En una mesa en vivo, toca la imagen de la persona y luego los tres puntos. En cualquier otro lugar, abre su perfil y toca los tres puntos junto al botón Seguir. Elige Bloquear o Denunciar. El bloqueo es silencioso: no se le avisa. En una mesa en vivo su imagen sale de tu pantalla, y sigues oyéndola. Puedes ver y deshacer los bloqueos en Ajustes.")),
 ("Bring the table back to the question. If it goes on, open People to mute the person or remove them from the table, and report them from their profile. Reports are read by our team.",
  ("Bring the table back to the question. If it goes on, open People to mute the person or remove them from the table. To report them, tap their picture, then the three dots. Reports are read by our team.",
   "Riporta il tavolo alla domanda. Se continua, apri Persone per silenziare la persona o rimuoverla dal tavolo. Per segnalarla, tocca il suo riquadro, poi i tre puntini. Le segnalazioni le legge il nostro team.",
   "Vuelve a llevar la mesa a la pregunta. Si sigue, abre Personas para silenciar a la persona o quitarla de la mesa. Para denunciarla, toca su imagen y luego los tres puntos. Nuestro equipo lee las denuncias.")),
]
# new FAQ question, placed before "Who can see my notes?"
QA = [
 (("How do I send a mind-blown?", "Come invio un mind-blown?", "¿Cómo envío un mind-blown?"),
  ("Double tap the person's picture at a live table. On a computer, double click it. It's a quick way to say that what they just said struck you.",
   "Tocca due volte il riquadro della persona a un tavolo dal vivo. Al computer, fai doppio clic. È un modo rapido per dire che ciò che ha appena detto ti ha colpito.",
   "Toca dos veces la imagen de la persona en una mesa en vivo. En un ordenador, haz doble clic. Es una forma rápida de decir que lo que acaba de decir te ha impresionado.")),
]
QA_AT = '<summary><span>Who can see my notes?</span>'
WORDS = [n for _, n in REP] + [x for qa in QA for x in qa]

def split_dict(h):  # page text without the dictionary, so old keys stay untouched
    k = h.find('window.TCI18N_DICT={')
    if k < 0: return h, '', ''
    e = h.find('</script>', k)
    return h[:k], h[k:e], h[e:]

def content(h):
    for a, n in REP: h = h.replace(a, n[0])
    if QA_AT in h and QA[0][0][0] not in h:
        i = h.rindex(' <details', 0, h.index(QA_AT))
        h = h[:i] + ''.join(' <details><!--tc-helpreport--><summary><span>%s</span><svg><use href="#i-plus"/></svg></summary><p>%s</p></details>\n' % (q[0], a[0]) for q, a in QA) + h[i:]
    return h

for f in ['help/faq-body.html', 'help/guides-body.html', 'help/timecapsule-faq.html', 'help/timecapsule-guides.html', 'legal/guides-live.html']:
    p = os.path.join(ROOT, f)
    if not os.path.exists(p): continue
    h = o = open(p, encoding='utf8').read()
    a, d, z = split_dict(h); a, z = content(a), content(z)
    if d:
        head = 'window.TCI18N_DICT={'
        add = ''.join(json.dumps(w[0]) + ':' + json.dumps([w[1], w[2], w[0]], ensure_ascii=False) + ',' for w in WORDS if json.dumps(w[0]) + ':' not in d)
        d = head + add + d[len(head):]
    h = a + d + z
    if h != o: open(p, 'w', encoding='utf8').write(h); print('patched', f)
p = os.path.join(ROOT, 'help/dict-help.txt'); h = o = open(p, encoding='utf8').read()
for w in WORDS:
    if ('\n' + w[0] + '|') not in h: h = h.rstrip('\n') + '\n' + '|'.join(w) + '\n'
if h != o: open(p, 'w', encoding='utf8').write(h); print('patched help/dict-help.txt')
