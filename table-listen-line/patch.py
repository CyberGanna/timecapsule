#!/usr/bin/env python3
"""Table page of a live table: no floating player any more. While you listen and the
"<name> is speaking" line is scrolled out of sight, one slim line locks under the header, the same
as on the home page (#lmini) and the Tables cards (#cli-bar): LIVE, green wave, who is speaking
(a tap scrolls back up), teal "Join table" and outlined "Stop" with the square
(Gabriele 2026-12-21, on a phone picture of the old floater: "Didn't we change this floater?",
"We need the join button too right?").
The floating player of listen-bar/ stays in the page but is never shown here; this line presses its
Join and Stop buttons, so the join rule is unchanged (Join table while a chair is free, Enter as
listener when the table is full). New words carry their own IT/ES; no Greek.
Idempotent, marker "tc-tll". ORDER after a rebuild: after listen-bar/patch_table.py and
table-speaker-line/; before lang-dormant/ and fouc/.
  python3 table-listen-line/patch.py
"""
import pathlib, re
H = pathlib.Path(__file__).resolve().parent
f = H.parent / "table-detail/timecapsule-table.html"
s = f.read_text(encoding="utf-8")
s = re.sub(r'<style id="tc-tll-css">.*?</style>', '', s, flags=re.S)
s = re.sub(r'<script id="tc-tll">.*?</script>', '', s, flags=re.S)
i = s.rindex('</body>')
s = s[:i] + '<style id="tc-tll-css">' + (H / "tll.css").read_text() + '</style><script id="tc-tll">' + (H / "tll.js").read_text() + '</script>' + s[i:]
f.write_text(s, encoding="utf-8")
print("table-listen-line patched", f.name)
