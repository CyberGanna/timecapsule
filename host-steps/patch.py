#!/usr/bin/env python3
"""Host a table as three steps on phones (Gabriele, 2026-12-14: the page felt
overwhelming on a phone and hard to follow; he chose option A of three mock-ups).

- Phones (640px and below) only. Desktop keeps the single page.
- 1 What: the question first, then the topic. 2 When and who: Today, Open and
  6 chairs are already chosen; quick time choices replace the long time list
  ("Other" brings it back). 3 Here is your table: the card as others will see
  it, a quiet "Add a picture" line and the violet Host button.
- Top: "Close", "Step 1 of 3" and three segments. Bottom: teal Next, a Back link.
  The site header, the bottom bar and the footer are hidden during the steps.
- Language is left out of the phone steps for now (Gabriele 2026-12-14); the
  table keeps the default. To bring it back, mark #ntl as step 3 in steps.js.
- Same form, same fields, same Host button: nothing about what gets saved changes.

Idempotent (block is replaced). Run after the other create patches, before fouc/.
"""
import os, re, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
rd = lambda n: open(os.path.join(HERE, n), encoding="utf8").read()
BLOCK = '<style id="tc-host-steps-css">' + rd("steps.css") + '</style><script id="tc-host-steps-js">' + rd("steps.js") + '</script>'
# EN: [IT, ES, EL]. Greek is paused for new strings, so it stays English there.
DICT = {
 "Next": ["Avanti", "Siguiente"],
 "Other": ["Altro", "Otra"],
 "Step 1 of 3": ["Passo 1 di 3", "Paso 1 de 3"],
 "Step 2 of 3": ["Passo 2 di 3", "Paso 2 de 3"],
 "Step 3 of 3": ["Passo 3 di 3", "Paso 3 de 3"],
 "A question or a subject is enough.": ["Basta una domanda o un argomento.", "Basta con una pregunta o un tema."],
 "When, and who can join?": ["Quando, e chi può partecipare?", "¿Cuándo, y quién puede unirse?"],
 "Here is your table": ["Ecco il tuo tavolo", "Aquí está tu mesa"],
}
for rel in ["help/live-pages/create.html", "invite/pages/create.html"]:
    p = os.path.join(ROOT, rel); s = open(p, encoding="utf8").read()
    s = re.sub(r'<style id="tc-host-steps-css">.*?</style><script id="tc-host-steps-js">.*?</script>', "", s, flags=re.S)
    add = "".join(json.dumps(k, ensure_ascii=False) + ":" + json.dumps(v + [k], ensure_ascii=False) + ","
                  for k, v in DICT.items() if json.dumps(k, ensure_ascii=False) + ":[" not in s)
    if add:
        assert "window.TCI18N_DICT={" in s, rel
        s = s.replace("window.TCI18N_DICT={", "window.TCI18N_DICT={" + add, 1)
    i = s.rfind("</body>")
    s = s[:i] + BLOCK + s[i:] if i >= 0 else s + BLOCK
    open(p, "w", encoding="utf8").write(s); print("patched", rel)
