#!/usr/bin/env python3
"""Tables page, list view on tablet and desktop (min-width 641px): "Listen in" activates the row itself
(Gabriele 2026-12-14: "In list view on desktop when I click on listen in I would activate that line.
Without the floater. Maybe just like when you swipe left on mobile. You click, the right part moves to
the left for a bit and the wave shows and you can select video from there." and "when you scroll and it
is still activated that line locks on the header until you close it").
- Click "Listen in" on a live row: the buttons slide left and a small panel appears at the right end of
  the row: moving green sound bars + "Listening", and a "Video" button. The "Listen in" button itself
  becomes "Stop listening" (no x: "Not sure about the x. Shall we turn the listen in button into stop listening instead?").
- "Video" opens the faces of the people at the table inside the row, under its text ("Hide" closes).
  The green edge moves to the person speaking (prototype: at random).
- No floating player while the listening row exists (list view). Cards view keeps the floating player.
- While it is listening the row sticks just under the header when the page scrolls, until it is closed.
  Locked, it is one slim line: Live, title, Stop listening, wave + Listening + Video (faces smaller).
- Video frames sit at the right under the Video button and read left to right, host first.
- Stop: the "Stop listening" button, or Esc. One table at a time.
- Phones (640px and below) are untouched: they keep the swipe (tables-phone-v2/).
Strings carry their own IT/ES (data-noi18n); no Greek (Greek is paused).
It rides on listen-bar/ (which plays and marks the current link with .tclb-cur), so no other script changes.
invite/pages/agenda.html has no "Listen in" and no listen-bar, so there is nothing to patch there.
Idempotent, marker "tc-dli". ORDER after a rebuild of help/live-pages/agenda.html: after listen-row/,
listen-bar/, tables-phone-v2/, live-cards/, width-switch/, big-cards-live/; before lang-dormant/ and fouc/.
  python3 desktop-listen-inline/patch.py [page.html]
"""
import pathlib, re, sys
here = pathlib.Path(__file__).resolve().parent
f = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else here.parent / "help/live-pages/agenda.html"
s = f.read_text(encoding="utf-8")
if 'id="tc-lbar"' not in s:
    sys.exit("no listen-bar on this page, nothing to do: %s" % f)
s = re.sub(r'<style id="tc-dli">.*?</style><script id="tc-dli-js">.*?</script>', '', s, flags=re.S)
block = '<style id="tc-dli">' + (here / "dli.css").read_text(encoding="utf-8") + '</style><script id="tc-dli-js">' + (here / "dli.js").read_text(encoding="utf-8") + '</script>'
i = s.rindex('</body>')
s = s[:i] + block + s[i:]
f.write_text(s, encoding="utf-8")
print("desktop-listen-inline patched", f)
