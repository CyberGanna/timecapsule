#!/usr/bin/env python3
"""No floating listening player on the Table page (any width) and on the Tables page on phones.
While you listen and the place that shows it is out of sight, one slim line locks under the header,
the same as on the home page (#lmini) and the desktop Tables cards (#cli-bar): green wave, a name
(a tap scrolls back to it), teal "Join table" and outlined "Stop" with the square
(Gabriele 2026-12-21, on a phone picture of the old floater: "Didn't we change this floater?",
"We need the join button too right?", then "Do it in tables page").
- Table page: shows once the "<name> is speaking" line is scrolled away; LIVE + who is speaking.
- Tables page, phones up to 640px: shows once the swiped listening card is scrolled away (or when
  listening was not started by a swipe); it names the table. Wider screens are untouched: they
  already have the locked row (desktop-listen-inline/) and #cli-bar (cards-listen/).
The floating player of listen-bar/ stays in the page but hidden; this line presses its Join and
Stop buttons, so the join rule is unchanged (Join table while a chair is free, Enter as listener
when the table is full). New words carry their own IT/ES; no Greek.
Idempotent, marker "tc-tll". ORDER after a rebuild: after listen-bar/, tables-phone-v2/,
live-cards/, table-speaker-line/, faces-room/; before lang-dormant/ and fouc/.
  python3 table-listen-line/patch.py
"""
import pathlib, re
H = pathlib.Path(__file__).resolve().parent
CSS = (H / "tll.css").read_text(); JS = (H / "tll.js").read_text()
HIDE = '#tclb{display:none!important}body.tclb-on{padding-bottom:0!important}'
PAGES = {
 "table-detail/timecapsule-table.html": (HIDE, ""),
 "help/live-pages/agenda.html": ("@media (max-width:640px){" + HIDE + "}", 'window.TLL_PAGE="tables";'),
}
for rel, (hide, pre) in PAGES.items():
    f = H.parent / rel
    s = f.read_text(encoding="utf-8")
    s = re.sub(r'<style id="tc-tll-css">.*?</style>', '', s, flags=re.S)
    s = re.sub(r'<script id="tc-tll">.*?</script>', '', s, flags=re.S)
    i = s.rindex('</body>')
    s = s[:i] + '<style id="tc-tll-css">' + hide + CSS + '</style><script id="tc-tll">' + pre + JS + '</script>' + s[i:]
    f.write_text(s, encoding="utf-8")
    print("table-listen-line patched", rel)
