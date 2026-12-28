"""Live Table: tighter corners everywhere (Gabriele 2026-12-27 8:26 PM ET, after the chat messages went from
14px to 8px corners: "I think it's much better. Less radius on the type message box and send button I guess.
All around in the video conference. Maybe frames too?").
8:29 PM ET: "the radius a bit more. In between the original and this one."
One scale for the room: 9px for video frames, buttons, boxes you type in, tabs, the line above the videos
and small action buttons; 11px for notes; 14px for the side panel. Round things (faces, the Live pill,
badges, the hand mark) stay round.
Idempotent, marker "tc-livecorners". Both live-table/*.html, LAST of the Live Table patches
(after onscreen-fit/, chat-box/, to-quiet/), before lang-dormant/ and fouc/.
  python3 live-corners/patch.py
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R6 = ['.tile', '.ctrl .cb', '.end', '.panel .tab', '.panel .pnlx', '.inrow input', '.inrow textarea', '.inrow .send',
      '.panel textarea', '.act', '.pp .act', '.qban', '.stagewrap>.tc-htip', '.stagewrap>.rp-tip', '.quick button', '.pvbar .pvback']
CSS = ('<style id="tc-livecorners">/* live-corners: one tighter corner scale for the room */\n'
       + ','.join('html body ' + s for s in R6) + '{border-radius:9px!important}\n'
       'html body .panel .note,html body .panel .nb{border-radius:11px!important}\n'
       'html body .panel{border-radius:14px!important}\n'
       '@media (max-width:640px){html.rsheet body .panel{border-radius:0!important}}\n'
       '</style>')
RX = re.compile(r'<style id="tc-livecorners">.*?</style>', re.S)
for name in ("timecapsule-live-table.html", "timecapsule-live-table-real.html"):
    p = os.path.join(ROOT, "live-table", name); t = open(p, encoding="utf8").read(); o = t
    if RX.search(t): t = RX.sub(lambda m: CSS, t, 1)
    else: i = t.rfind("</body>"); assert i > 0; t = t[:i] + CSS + "\n" + t[i:]
    if t != o: open(p, "w", encoding="utf8").write(t); print(name, "patched")
    else: print(name, "already patched")
