"""Host again as a round (Gabriele 2026-12-08):
- page title "Host round N" instead of "Host again";
- the line "✓ Round N of <question>. It goes in the same Conversation." is not shown
  (the title and "Was at round N-1" under each guest already say it);
- Suggestions under the question is hidden while the question is locked (it could not change it).
Usage: python3 round-title/patch.py  (after invite-all/ and invite-ticked/, before fouc/)"""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
f = root / "help/live-pages/create.html"; s = f.read_text(encoding="utf-8")
OLD = 'var ht=T(rd?"Host again":"Host a table");'
NEW = ('var rn=rd?((pg.querySelector("#tcround .tcr").textContent.match(/\\d+/)||[""])[0]):"";'
       'var ht=rd?(rn?T("Host round")+" "+rn:T("Host again")):T("Host a table");/*tc-round-title*/')
if "tc-round-title" not in s:
    assert s.count(OLD) == 1, "title rule not found"
    s = s.replace(OLD, NEW)
DICT = '"Host round":["Ospita il giro","Organiza la ronda","Φιλοξένησε τον γύρο"],'
if '"Host round":' not in s:
    s = s.replace("window.TCI18N_DICT={", "window.TCI18N_DICT={" + DICT, 1)
CSS = ('<style id="tc-round-title">#cpage #tcround .tcr:has(>i){display:none!important}'
       '#cpage .sparks.sgm[hidden]{display:none!important}</style>')
if 'id="tc-round-title"' not in s:
    i = s.rfind("</body>"); s = s[:i] + CSS + s[i:]
f.write_text(s, encoding="utf-8")
print("round-title: patched", f)
