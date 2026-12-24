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

# FAQ: one question under Hosting
import json
Q = ("What if nobody joins my table?", "E se nessuno entra al mio tavolo?", "¿Y si nadie se une a mi mesa?")
A = ("You can end it any time: it just closes, nothing is saved and it never counts against you. You can also leave without ending it, for example to edit it. The table stays open and people can still join. If nobody does within 10 minutes, it closes. If someone does, we let you know so you can go back in, and your guests can keep talking until the time is up.",
     "Puoi chiuderlo quando vuoi: si chiude e basta, non viene salvato nulla e non conta mai contro di te. Puoi anche uscire senza chiuderlo, per esempio per modificarlo. Il tavolo resta aperto e le persone possono ancora entrare. Se non entra nessuno entro 10 minuti, si chiude. Se entra qualcuno, ti avvisiamo così puoi rientrare, e i tuoi ospiti possono continuare a parlare fino alla fine del tempo.",
     "Puedes terminarla cuando quieras: simplemente se cierra, no se guarda nada y nunca cuenta en tu contra. También puedes salir sin terminarla, por ejemplo para editarla. La mesa sigue abierta y la gente puede unirse. Si nadie lo hace en 10 minutos, se cierra. Si alguien se une, te avisamos para que vuelvas a entrar, y tus invitados pueden seguir hablando hasta que acabe el tiempo.")
AT = '<summary><span>Can I invite more people than I have chairs?</span>'; ALT = '<summary><span>What if someone is unkind at my table?</span>'
for f in ['help/faq-body.html', 'help/timecapsule-faq.html']:
    p = os.path.join(ROOT, f); s = o = open(p, encoding='utf8').read()
    s = re.sub(r' <details><!--tc-alone-->.*?</details>\n', '', s, flags=re.S)
    i = s.rindex(' <details', 0, s.index(AT if AT in s else ALT))
    s = s[:i] + ' <details><!--tc-alone--><summary><span>%s</span><svg><use href="#i-plus"/></svg></summary><p>%s</p></details>\n' % (Q[0], A[0]) + s[i:]
    H = 'window.TCI18N_DICT={'
    if H in s:
        k = s.index(H) + len(H)
        s = s[:k] + ''.join(json.dumps(x[0]) + ':' + json.dumps([x[1], x[2], x[0]], ensure_ascii=False) + ',' for x in (Q, A) if json.dumps(x[0]) + ':' not in s) + s[k:]
    if s != o: open(p, 'w', encoding='utf8').write(s); print('patched', f)
p = os.path.join(ROOT, 'help/dict-help.txt'); s = open(p, encoding='utf8').read()
for x in (Q, A):
    if ('\n' + x[0] + '|') not in s: s = s.rstrip('\n') + '\n' + '|'.join(x) + '\n'
open(p, 'w', encoding='utf8').write(s)
