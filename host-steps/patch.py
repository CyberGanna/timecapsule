#!/usr/bin/env python3
"""Host a table on phones: one screen, one block per section, one button
(Gabriele, 2026-12-24: he likes how Clubhouse hosts a room on a phone, "each
section has its own space"; ours read as "a page full of info without a real
flow". This replaces the three steps of 2026-12-14, PR #536.)

- Phones (640px and below) only. Desktop keeps the single page.
- Blocks, top to bottom: the question (with Suggestions), Topic, When,
  Who can join, Chairs, Picture. Topic, When and Who can join show their value
  on one line and open in place when tapped (one at a time, no pop-up).
  Quick time choices replace the long time list ("Other" brings it back).
- Top: "Close" and a small "Host a table". Bottom: the violet Host button,
  always in view. The header, bottom bar and footer are hidden meanwhile.
- No preview card on phones: after hosting you land on the table page itself.
- Language is left out on phones.
- Also on the Tables page, whose Host button opens its own copy of the form.
- Same form, same fields, same Host button: nothing about what gets saved changes.

Idempotent (block is replaced). Run after the other create patches, before fouc/.
"""
import os, re, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
rd = lambda n: open(os.path.join(HERE, n), encoding="utf8").read()
BLOCK = '<style id="tc-host-steps-css">' + rd("steps.css") + '</style><script id="tc-host-steps-js">' + rd("steps.js") + '</script>'
# EN: [IT, ES, EL]. Greek is paused for new strings, so it stays English there.
DICT = {
 "Other": ["Altro", "Otra"],
}
for rel in ["help/live-pages/create.html", "invite/pages/create.html", "help/live-pages/agenda.html", "invite/pages/agenda.html"]:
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
