#!/usr/bin/env python3
"""Tables page, CARDS view on tablet and desktop (min-width 641px): calm faces, and "Listen in" activates
the card itself (Gabriele 2026-12-14: "the animations of the speakers get confusing because your eyes
follow all those movements and you cannot focus on the target. Maybe let's keep the avatar static and just
have the wave line changing. We can activate the avatars and the listening directly on the card when I
click on the listen in button. Still need to find a solution for the video").
- Not listening: faces stay still (no green ring, no larger face, no glowing chair) and there is NO wave
  ("When not activated don't show the wave. Just Mia is speaking. Once activated show wave"): only the
  words "<name> is speaking" change.
- Click "Listen in" on a card: that card comes alive. A small "Listening" tag sits on the picture, the wave
  appears before "<name> is speaking", the speaker's face gets the green ring and grows (as built in big-cards-live/), and the
  button reads "Stop listening". No floating player. One table at a time; Esc stops too.
- Video (my proposal, he had no solution yet): a "Video" button at the right end of the "<name> is speaking"
  line of the listening card (his pin: "Would put video/hide button here").
  It turns the picture itself into the faces of the people at the table; "Hide" brings the picture back.
  Nothing floats and the card keeps its size.
- When the listening card is scrolled out of sight, one slim line locks under the header (Live, title,
  Listening, Stop listening), the same as the locked row in the list (desktop-listen-inline/). A click on
  the title scrolls back to the card.
Strings carry their own IT/ES (data-noi18n); no Greek (Greek is paused). Rides on listen-bar/ (.tclb-cur).
Idempotent, marker "tc-cli". ORDER after a rebuild of help/live-pages/agenda.html: after listen-bar/,
big-cards-live/, desktop-listen-inline/; before lang-dormant/ and fouc/.
  python3 cards-listen/patch.py [page.html]
"""
import pathlib, re, sys
here = pathlib.Path(__file__).resolve().parent
f = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else here.parent / "help/live-pages/agenda.html"
s = f.read_text(encoding="utf-8")
if 'id="tc-lbar"' not in s:
    sys.exit("no listen-bar on this page, nothing to do: %s" % f)
s = re.sub(r'<style id="tc-cli">.*?</style><script id="tc-cli-js">.*?</script>', '', s, flags=re.S)
block = '<style id="tc-cli">' + (here / "cli.css").read_text(encoding="utf-8") + '</style><script id="tc-cli-js">' + (here / "cli.js").read_text(encoding="utf-8") + '</script>'
i = s.rindex('</body>')
s = s[:i] + block + s[i:]
f.write_text(s, encoding="utf-8")
print("cards-listen patched", f)
