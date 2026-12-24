#!/usr/bin/env python3
"""Table page of a live table: one line just above the buttons says who is speaking
(Gabriele 2026-12-14: "Let's just add a line above the join button with wave and name of the person
speaking"). Same rule as the Tables cards: the name is always there ("Omar is speaking"); the wave
shows once you listen in. While listening the Listen in button reads "Stop listening", and the
floating player stays away as long as the line is on screen (it comes back when the line is scrolled
out of sight, so there is always a way to stop). Rides on listen-bar/ (class tclb-cur); nothing else
is edited. New words carry their own IT/ES; no Greek.
Idempotent, marker "tc-tsp". ORDER after a rebuild: after listen-bar/patch_table.py, full-table/,
listen-no-video/; before lang-dormant/ and fouc/.
  python3 table-speaker-line/patch.py
"""
import pathlib, re
H = pathlib.Path(__file__).resolve().parent
f = H.parent / "table-detail/timecapsule-table.html"
s = f.read_text(encoding="utf-8")
s = re.sub(r'<style id="tc-tsp-css">.*?</style>', '', s, flags=re.S)
s = re.sub(r'<script id="tc-tsp">.*?</script>', '', s, flags=re.S)
i = s.rindex('</body>')
s = s[:i] + '<style id="tc-tsp-css">' + (H / "tsp.css").read_text() + '</style><script id="tc-tsp">' + (H / "tsp.js").read_text() + '</script>' + s[i:]
f.write_text(s, encoding="utf-8")
print("table-speaker-line patched", f.name)
