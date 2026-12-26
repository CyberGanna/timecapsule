#!/usr/bin/env python3
"""Table page on phones: "Invite people" is a full page with an x, not a bottom sheet
(Gabriele 2026-12-14: "I have always issues with the scrolling with these popups on mobile.
Let's make this invite fill page with x").

- Phones (640px and below) only; desktop keeps the pop-up.
- The panel fills the whole screen above the header and the bottom bar; the x stays in the
  upper right while the panel scrolls; the page behind does not scroll.
- The name field is not focused on opening, so the keyboard waits for a tap.
- Only the Invite panel changes; Save a chair, Join, Decline and the others are as before.
Idempotent, marker "tc-invfull". ORDER after a rebuild: after the table-detail patches,
invite-picker/ and table-speaker-line/; before lang-dormant/ and fouc/.
  python3 invite-fullpage/patch.py
"""
import pathlib, re
H = pathlib.Path(__file__).resolve().parent
f = H.parent / "table-detail/timecapsule-table.html"
s = f.read_text(encoding="utf-8")
s = re.sub(r'<style id="tc-invfull-css">.*?</style>', '', s, flags=re.S)
s = re.sub(r'<script id="tc-invfull">.*?</script>', '', s, flags=re.S)
assert 'function openShare(){' in s and 'function closeSheet(){' in s
i = s.rindex('</body>')
s = s[:i] + '<style id="tc-invfull-css">' + (H / "full.css").read_text() + '</style><script id="tc-invfull">' + (H / "full.js").read_text() + '</script>' + s[i:]
f.write_text(s, encoding="utf-8")
print("invite-fullpage patched", f.name)
