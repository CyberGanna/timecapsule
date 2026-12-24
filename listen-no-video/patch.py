#!/usr/bin/env python3
"""Listening is sound only, everywhere (Gabriele 2026-12-14: "I think that if we leave the video out
here we should do it everywhere", after I advised taking Video off the cards: a card has one job,
pulling up a chair). One rule: Listen in = sound; faces are seen by joining or entering the table.
Hides, without deleting anything:
- the Video button and the faces in the phone swipe panel (tables-phone-v2/),
- the Video button and the face frames in the desktop list row (desktop-listen-inline/),
- the Video button, the faces in the picture and the "Listening" tag on desktop cards (cards-listen/;
  the tag repeated what the wave, the lit face and "Stop listening" already say),
- the Video button and the tiles of the floating player (listen-bar/), on the Tables page and the Table page.
- on the desktop list the freed place in the green panel holds a "Stop" button (Gabriele: "Maybe we have
  space for a stop button here now"), so the row's Listen in button hides while it plays (one stop, not two).
To bring video back, remove the block (python3 listen-no-video/patch.py --undo).
Idempotent, marker "tc-novideo". ORDER after a rebuild: after listen-bar/, tables-phone-v2/,
desktop-listen-inline/, cards-listen/; before lang-dormant/ and fouc/.
  python3 listen-no-video/patch.py [--undo]
"""
import pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
CSS = """.tp2-vid,.tp2-faces,.dli-vid,.dli-faces,.cli-vbtn,.cli-vid,.cli-tag,#tclb .lbvid,#tclb .lbv{display:none!important}
body.tclb-on.tclb-v{padding-bottom:110px}
@media (min-width:641px){.dli-stop{display:inline-flex!important}#main .agenda>.ev.dli-on>.lsw a.lsn{display:none!important}}"""
undo = "--undo" in sys.argv
for rel in ("help/live-pages/agenda.html", "table-detail/timecapsule-table.html"):
    f = root / rel
    s = f.read_text(encoding="utf-8")
    s = re.sub(r'<style id="tc-novideo">.*?</style>', '', s, flags=re.S)
    if not undo:
        i = s.rindex('</body>')
        s = s[:i] + '<style id="tc-novideo">' + CSS + '</style>' + s[i:]
    f.write_text(s, encoding="utf-8")
    print("listen-no-video", "removed from" if undo else "patched", rel)
