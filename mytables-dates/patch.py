"""My tables: a date tile on every row, like Tables I hosted (Gabriele 2026-12-26: "I think we could use this
calendar feel in my tables too. Now in my tables every day has a section.").

- Every table starts with a small tile: month over day number. Every tile is dark, today's too (Gabriele: "Don't make the date box white"); a past one is outlined.
- The time moved under the question: "Live · 41 min in", "Today · 22:00 · in 25 min", "Tomorrow · 18:30",
  "Mon 28 Dec · 19:00".
- Upcoming is one list: no heading for every day. Past keeps its one heading, Backed is untouched.
- The week strip still jumps to a day (the day's tables stay grouped in the page, only the heading is hidden).
dates.js wraps the page's timeCell, row and render: run AFTER backed-guard/ and mytables-tidy/ and BEFORE
mytables-week/ (whose strip is drawn after every render) and controls-rule/. Then lang-dormant/ and fouc/.
Idempotent, marker tc-mtdates. No new strings ("Today", "Tomorrow" are in the dictionaries).
  python3 mytables-dates/patch.py
"""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
A, B = "<!--tc-mtdates-->", "<!--/tc-mtdates-->"
f = HERE.parent / "help/live-pages/mytables.html"; s = f.read_text(encoding="utf8")
while A in s:
    e = s.index(B) + len(B)
    if s[e:e+1] == "\n": e += 1
    s = s[:s.index(A)] + s[e:]
i = s.index("<!--/tc-mttidy-->") + len("<!--/tc-mttidy-->")
if s[i:i+1] == "\n": i += 1
s = s[:i] + A + '<style id="tc-mtdates">' + (HERE / "dates.css").read_text(encoding="utf8") + "</style><script>" + (HERE / "dates.js").read_text(encoding="utf8") + "</script>" + B + "\n" + s[i:]
f.write_text(s, encoding="utf8"); print("patched help/live-pages/mytables.html")
