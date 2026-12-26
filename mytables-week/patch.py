"""My tables on phones: a week strip, and the role filter as one small menu (Gabriele 2026-12-26).

He asked "Shall we create a calendar visual interface for my tables?", saw a week strip and a month, liked
the strip but found the screen busy "mostly because of the toggles", then: "Keep buttons for upcoming and
past. All is ok."

Phones (640px and narrower) only; desktop is unchanged:
- Upcoming | Past stay as buttons; All / Hosting / Joined / Backed become one quiet menu ("All") at the
  right end of the same line.
- Above the Upcoming list: seven days starting today, today in a light circle, one teal dot per table
  (three at most). A tap on a day with tables scrolls to that day. Not on Past, not on Backed.
week.js wraps the page's render, so it must come AFTER backed-guard/ and mytables-tidy/.
Idempotent. Before lang-dormant/ and fouc/. No new strings.
  python3 mytables-week/patch.py
"""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
A, B = "<!--tc-mtweek-->", "<!--/tc-mtweek-->"
f = HERE.parent / "help/live-pages/mytables.html"; s = f.read_text(encoding="utf8")
while A in s:
    e = s.index(B) + len(B)
    if s[e:e+1] == "\n": e += 1
    s = s[:s.index(A)] + s[e:]
assert "<!--/tc-mttidy-->" in s, "run mytables-tidy/patch.py first"
i = s.index("<!--/tc-mttidy-->") + len("<!--/tc-mttidy-->")
if s[i:i+1] == "\n": i += 1
s = s[:i] + A + '<style id="tc-mtweek">' + (HERE / "week.css").read_text(encoding="utf8") + "</style><script>" + (HERE / "week.js").read_text(encoding="utf8") + "</script>" + B + "\n" + s[i:]
f.write_text(s, encoding="utf8"); print("patched help/live-pages/mytables.html")
