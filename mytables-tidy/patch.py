"""My tables: the list looks like the list of the Tables page (Gabriele 2026-12-24, "Let's fix the My Tables
view as well. It's a bit messy compared to Tables. Missing a line under the date for example.").
All widths:
- a line under every day heading (above the first table), headings spaced as on Tables
- second line of a row = topic as dot + name with no box, then "Host <name>" (your own: "You host")
- the caps tags CHAIR SAVED / YOU HOST / WAITLIST are gone; the line by the faces says "2 chairs free",
  "Table full", "Waitlist · 2nd" as Tables does; a host keeps "5 coming · 2 free · 1 invited"
- desktop: the table's picture in the square (sample tables shared with Tables show the same picture)
Phones: the hour sits in a column on the left as on Tables; the one-size button line under the details
stays (2026-12-09); past tables and backed questions keep their day on a line of its own; no pictures.
tidy.js wraps the page's roleTag, pplLine and row, so it must come AFTER backed-guard/patch.py (mine.js).
Idempotent. ORDER after a rebuild of My tables: my-tabs/, mytables-phone/, mytables-rows/, row-lines/,
edit-table/, backed-guard/, then this, before lang-dormant/ and fouc/.
  python3 mytables-tidy/patch.py
"""
import json, pathlib
HERE = pathlib.Path(__file__).resolve().parent
A, B = "<!--tc-mttidy-->", "<!--/tc-mttidy-->"
DICT = {
 "chair free": ["sedia libera", "silla libre"], "chairs free": ["sedie libere", "sillas libres"],
 "Waitlist": ["Lista d'attesa", "Lista de espera"], "at the table": ["al tavolo", "en la mesa"],
}
f = HERE.parent / "help/live-pages/mytables.html"; s = f.read_text(encoding="utf8")
while A in s:
    e = s.index(B) + len(B)
    if s[e:e+1] == "\n": e += 1
    s = s[:s.index(A)] + s[e:]
js = (HERE / "tidy.js").read_text(encoding="utf8").replace("__DICT__", json.dumps(DICT, ensure_ascii=False).replace("</", "<\\/"))
i = s.rindex("</body>")  # the page's own </body>: the Rate and tip template closes before it
s = s[:i] + A + '<style id="tc-mttidy">' + (HERE / "tidy.css").read_text(encoding="utf8") + "</style><script>" + js + "</script>" + B + "\n" + s[i:]
f.write_text(s, encoding="utf8"); print("patched help/live-pages/mytables.html")
