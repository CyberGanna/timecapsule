# Tables page (Gabriele 2026-11-29): a thin divider line between "Tables people are asking for"
# and the "Have a question worth an hour? / Create a table" box. Idempotent; re-run after rebuilding agenda.html.
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
A, B = "<!--tc-ideas-divider-->", "<!--/tc-ideas-divider-->"
CSS = "<style>#tc-ideas+.host-cta{margin-top:0}#tc-ideas:has(+.host-cta){padding-bottom:40px;margin-bottom:40px;border-bottom:1px solid var(--line,#3A4175)}</style>"
f = root / "help/live-pages/agenda.html"; s = f.read_text()
if A in s:
    e = s.index(B) + len(B)
    if s[e:e+1] == "\n": e += 1
    s = s[:s.index(A)] + s[e:]
i = s.rindex("</body>"); s = s[:i] + A + CSS + B + "\n" + s[i:]
f.write_text(s); print("patched agenda")
