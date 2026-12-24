#!/usr/bin/env python3
"""A host alone at a table opened with Host it now: leaving keeps it open 10 minutes, ending it just closes it (2026-12-23).
Injects alone.css + alone.js at the end of the Live Table, the Table page and both Tables pages.
steps.js (host-steps/) writes the "tc-mylive" state when Host it now is pressed.
Idempotent. Run after host-steps/patch.py and every table-extras/, edit-blocks/ patch, before lang-dormant/ and fouc/."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
rd = lambda f: open(os.path.join(HERE, f), encoding='utf8').read()
B = '<style id="tc-alone-css">' + rd('alone.css') + '</style><script id="tc-alone-js">' + rd('alone.js').replace('</', '<\\/') + '</script>'
for f in ['live-table/timecapsule-live-table.html', 'table-detail/timecapsule-table.html', 'help/live-pages/agenda.html', 'invite/pages/agenda.html']:
    p = os.path.join(ROOT, f); s = open(p, encoding='utf8').read()
    s = re.sub(r'<style id="tc-alone-css">.*?</style><script id="tc-alone-js">.*?</script>', '', s, flags=re.S)
    i = s.rfind('</body>')
    if i >= 0 and '</template>' in s[i:]: i = -1   # that </body> belongs to a page kept inside a template
    s = s[:i] + B + s[i:] if i >= 0 else s + B
    open(p, 'w', encoding='utf8').write(s); print('patched', f)

# FAQ: three questions under Hosting
import json
QA = [
 (("What if nobody joins my table?", "E se nessuno entra al mio tavolo?", "¿Y si nadie se une a mi mesa?"),
  ("You can end it any time: it just closes, nothing is saved and it never counts against you. You can also leave for up to 10 minutes, for example to edit it, and people can still join while you're away.",
   "Puoi chiuderlo quando vuoi: si chiude e basta, non viene salvato nulla e non conta mai contro di te. Puoi anche uscire per un massimo di 10 minuti, per esempio per modificarlo, e le persone possono entrare mentre non ci sei.",
   "Puedes terminarla cuando quieras: simplemente se cierra, no se guarda nada y nunca cuenta en tu contra. También puedes salir hasta 10 minutos, por ejemplo para editarla, y la gente puede unirse mientras no estás.")),
 (("What if I leave my table or my connection drops?", "E se lascio il mio tavolo o cade la connessione?", "¿Y si dejo mi mesa o se corta mi conexión?"),
  ("You have 10 minutes to come back. If you don't, the table ends like any other, and the people who sat long enough decide whether to preserve it. It never counts against you, and you get back the TimeCoins you paid for extras nobody used.",
   "Hai 10 minuti per tornare. Se non torni, il tavolo finisce come tutti gli altri, e chi è rimasto abbastanza a lungo decide se preservarlo. Non conta mai contro di te, e riavrai i TimeCoins pagati per gli extra che nessuno ha usato.",
   "Tienes 10 minutos para volver. Si no vuelves, la mesa termina como cualquier otra, y quienes estuvieron el tiempo suficiente deciden si preservarla. Nunca cuenta en tu contra, y recuperas los TimeCoins que pagaste por extras que nadie usó.")),
 (("Can I try hosting first?", "Posso provare a ospitare prima?", "¿Puedo probar a organizar antes?"),
  ("Yes. At the end of Host a table, choose Open a practice table. Only you can see it, and nothing is saved.",
   "Sì. In fondo a Ospita un tavolo, scegli Apri un tavolo di prova. Lo vedi solo tu e non viene salvato nulla.",
   "Sí. Al final de Organiza una mesa, elige Abre una mesa de prueba. Solo la ves tú y no se guarda nada.")),
]
ALL = [x for qa in QA for x in qa]
AT = '<summary><span>Can I invite more people than I have chairs?</span>'; ALT = '<summary><span>What if someone is unkind at my table?</span>'
for f in ['help/faq-body.html', 'help/timecapsule-faq.html']:
    p = os.path.join(ROOT, f); s = o = open(p, encoding='utf8').read()
    s = re.sub(r' <details><!--tc-alone-->.*?</details>\n', '', s, flags=re.S)
    i = s.rindex(' <details', 0, s.index(AT if AT in s else ALT))
    s = s[:i] + ''.join(' <details><!--tc-alone--><summary><span>%s</span><svg><use href="#i-plus"/></svg></summary><p>%s</p></details>\n' % (q[0], a[0]) for q, a in QA) + s[i:]
    H = 'window.TCI18N_DICT={'
    if H in s:
        k = s.index(H) + len(H)
        s = s[:k] + ''.join(json.dumps(x[0]) + ':' + json.dumps([x[1], x[2], x[0]], ensure_ascii=False) + ',' for x in ALL if json.dumps(x[0]) + ':' not in s) + s[k:]
    if s != o: open(p, 'w', encoding='utf8').write(s); print('patched', f)
p = os.path.join(ROOT, 'help/dict-help.txt'); s = open(p, encoding='utf8').read()
for x in ALL:
    if ('\n' + x[0] + '|') not in s: s = s.rstrip('\n') + '\n' + '|'.join(x) + '\n'
open(p, 'w', encoding='utf8').write(s)
