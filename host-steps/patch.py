#!/usr/bin/env python3
"""Host a table: one block per section, on phones and on desktop
(Gabriele, 2026-12-24: he likes how Clubhouse hosts a room, "each section has
its own space"; after the phone version he asked to adapt it for desktop too.
This replaces the three steps of 2026-12-14, PR #536.)

- Blocks, top to bottom: the question (with Suggestions), Topic, When,
  Who can join, Chairs, Picture. Topic, When and Who can join show their value
  on one line and open in place when tapped (one at a time, no pop-up).
  Quick time choices replace the long time list ("Other" brings it back).
- Phones (640px and below): full screen, "Close" and a small "Host a table"
  at the top, the violet Host button always in view at the bottom, header,
  bottom bar and footer hidden, no preview card, no language.
- Wider screens: the blocks sit in the left column, the preview card stays on
  the right, Cancel and Host stay under the blocks; a language block shows only
  where the page still shows the language field.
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
 "Plan it for later": ["Programmalo per dopo", "Planéala para más tarde"],
 "Need more? You can add chairs from your table page.": ["Ne servono di più? Puoi aggiungere posti dalla pagina del tuo tavolo.", "¿Necesitas más? Puedes añadir sitios desde la página de tu mesa."],
}
for rel in ["help/live-pages/create.html", "invite/pages/create.html", "help/live-pages/agenda.html", "invite/pages/agenda.html"]:
    p = os.path.join(ROOT, rel); s = open(p, encoding="utf8").read()
    # a page that has the block keeps it in its place: later patches come after it
    s, had = re.subn(r'<style id="tc-host-steps-css">.*?</style><script id="tc-host-steps-js">.*?</script>', lambda m: BLOCK, s, flags=re.S)
    add = "".join(json.dumps(k, ensure_ascii=False) + ":" + json.dumps(v + [k], ensure_ascii=False) + ","
                  for k, v in DICT.items() if json.dumps(k, ensure_ascii=False) + ":[" not in s)
    if add:
        assert "window.TCI18N_DICT={" in s, rel
        s = s.replace("window.TCI18N_DICT={", "window.TCI18N_DICT={" + add, 1)
    # the Tables page copy of the form said "Seats"; the wording everywhere else is "Chairs"
    if s.count(">Seats</label>") == 1:
        s = s.replace(">Seats</label>", "><!--tc-chairslbl-->Chairs</label>")
    # hosting leads where steps.js says: straight into the live table for Now, the table page for a planned table
    if "tcHostDest?" not in s:
        s, n = re.subn(r'"table-detail/timecapsule-table\.html#"\+window\.tcNewTable(\+\(window\.tcNewExtra\|\|""\))?\+"&made=1"',
                       lambda m: "(window.tcHostDest?tcHostDest():" + m.group(0) + ")", s)
        assert n == 1, (rel, n)
    if not had:
        i = s.rfind("</body>")
        s = s[:i] + BLOCK + s[i:] if i >= 0 else s + BLOCK
    open(p, "w", encoding="utf8").write(s); print("patched", rel)

# the live table: one quiet line for a host who has just opened a table with Now
LW = ('<style id="tc-live-wait-css">' + open(os.path.join(HERE, "live-wait.css"), encoding="utf8").read() + '</style><script id="tc-live-wait-js">'
      + open(os.path.join(HERE, "live-wait.js"), encoding="utf8").read().replace("</", "<\\/") + "</script>")
p = os.path.join(ROOT, "live-table/timecapsule-live-table.html"); s = open(p, encoding="utf8").read()
s, had = re.subn(r'<style id="tc-live-wait-css">.*?</style><script id="tc-live-wait-js">.*?</script>', lambda m: LW, s, flags=re.S)
if not had:
    i = s.rfind("</body>")
    s = s[:i] + LW + s[i:] if i >= 0 else s + LW
open(p, "w", encoding="utf8").write(s); print("patched live table")
