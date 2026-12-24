"""Extra chairs are sold ONE at a time, 5 TimeCoins each, up to 12 chairs (Gabriele 2026-12-24).
The table page already works this way (table-extras/patch_stepper*.py). This aligns the wording that
still sold them in twos: the TimeCoins page (extras card, price 10 -> 5, open question) the Guides, and a new FAQ question under Hosting.
Plain text replacements, so it is idempotent. Re-run after rebuilding any of the pages below, before fouc/.
Greek is paused: the Greek slot of new entries holds the English text."""
import os, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['timecoins/body.html', 'timecoins/dict-coins.txt', 'timecoins/timecapsule-timecoins.html', 'help/live-pages/coins.html',
         'help/guides-body.html', 'help/dict-help.txt', 'help/timecapsule-guides.html', 'legal/guides-live.html',
         'help/faq-body.html', 'help/timecapsule-faq.html', 'legal/timecapsule-legal.html', 'i18n/dict-el.txt']
REP = [
 # TimeCoins page: the extras card and its confirmation line
 ("n:'Two more chairs',d:", "n:'One more chair',d:"),
 ("p:10,pick:'up',ok:'Two more chairs at'", "p:5,pick:'up',ok:'One more chair at'"),
 ("Open 2 extra chairs at one of your tables, up to 12.", "Open one more chair at one of your tables. 5 TimeCoins each, up to 12 chairs."),
 ("Apri 2 posti in più a uno dei tuoi tavoli, fino a 12.", "Apri un posto in più a uno dei tuoi tavoli. 5 TimeCoins ciascuno, fino a 12 posti."),
 ("Abre 2 sillas más en una de tus mesas, hasta 12.", "Abre una silla más en una de tus mesas. 5 TimeCoins cada una, hasta 12 sillas."),
 # TimeCoins page: open question
 ("Are 10 coins for two more chairs and", "Are 5 coins for one more chair and"),
 ("10 monete per due posti in più e", "5 monete per un posto in più e"),
 ("¿Son adecuadas 10 monedas por dos sillas más y", "¿Son adecuadas 5 monedas por una silla más y"),
 # Guides
 ("such as two more chairs at a table you host or", "such as extra chairs at a table you host (5 TimeCoins each, up to 12 chairs) or"),
 ("come due posti in più a un tavolo che ospiti o", "come posti in più a un tavolo che ospiti (5 TimeCoins ciascuno, fino a 12 posti) o"),
 ("como dos sitios más en una mesa que organizas o", "como sitios extra en una mesa que organizas (5 TimeCoins cada uno, hasta 12 sitios) o"),
]
# FAQ: a new question under Hosting
FAQ_AFTER = "only people with your link can join.</p></details>"
FAQ_Q = ("Can I add more chairs to my table?", "Posso aggiungere posti al mio tavolo?", "¿Puedo añadir sitios a mi mesa?")
FAQ_A = ("Yes. A table starts with up to 8 chairs. On your table page, choose Add more chairs to add them one at a time, for 5 TimeCoins each, up to 12 chairs.",
         "Sì. Un tavolo parte con un massimo di 8 posti. Nella pagina del tuo tavolo scegli Aggiungi posti per aggiungerne uno alla volta, a 5 TimeCoins ciascuno, fino a 12 posti.",
         "Sí. Una mesa empieza con un máximo de 8 sitios. En la página de tu mesa elige Añadir más sillas para añadirlos de uno en uno, por 5 TimeCoins cada uno, hasta 12 sitios.")
FAQ_HTML = '\n <details><summary><span>' + FAQ_Q[0] + '</span><svg><use href="#i-plus"/></svg></summary><p><!--tc-onechair-->' + FAQ_A[0] + '</p></details>'
NEW = [("One more chair", "Un posto in più", "Una silla más"), ("One more chair at", "Un posto in più a", "Una silla más en")]
for f in FILES:
    p = os.path.join(ROOT, f)
    if not os.path.exists(p): continue
    h = o = open(p, encoding='utf8').read()
    for a, b in REP: h = h.replace(a, b)
    if f.endswith('.html') and "ok:'One more chair at'" in h and 'window.TCI18N_DICT={' in h:
        k = h.find('window.TCI18N_DICT={') + len('window.TCI18N_DICT={')
        h = h[:k] + ''.join(json.dumps(en) + ':' + json.dumps([it, es, en], ensure_ascii=False) + ','
                            for en, it, es in NEW if json.dumps(en) + ':' not in h) + h[k:]
    if f in ('help/faq-body.html', 'help/timecapsule-faq.html') and 'tc-onechair' not in h:
        i = h.find(FAQ_AFTER, h.find('id="hosting"'))
        if i < 0: raise SystemExit('FAQ anchor missing in ' + f)
        i += len(FAQ_AFTER); h = h[:i] + FAQ_HTML + h[i:]
        if 'window.TCI18N_DICT={' in h:
            k = h.find('window.TCI18N_DICT={') + len('window.TCI18N_DICT={')
            h = h[:k] + ''.join(json.dumps(x[0]) + ':' + json.dumps([x[1], x[2], x[0]], ensure_ascii=False) + ',' for x in (FAQ_Q, FAQ_A)) + h[k:]
    if f == 'help/dict-help.txt':
        for x in (FAQ_Q, FAQ_A):
            if ('\n' + x[0] + '|') not in h: h = h.rstrip('\n') + '\n' + '|'.join(x) + '\n'
    if f == 'timecoins/dict-coins.txt':
        for en, it, es in NEW:
            if ('\n' + en + '|') not in h: h = h.rstrip('\n') + '\n' + en + '|' + it + '|' + es + '\n'
    if h != o: open(p, 'w', encoding='utf8').write(h); print('patched', f)
