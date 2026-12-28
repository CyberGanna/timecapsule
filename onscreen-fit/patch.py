"""The host's "On screen" message has a place of its own (Gabriele 2026-12-27).
First: "let's adapt the size of the messages accordingly" (a one-word message sat in a box as wide as the table).
Then, on the small box floating over the videos: "can we find a better place or system to display these
on screen messages? It looks random".
Now it is one slim line between the top bar and the videos, always in the same place, covering no face:
host's name in gold, then the words, centred; long messages wrap. Same on phones.
The first-rules box (.tc-fr, with its close button) is not touched.
Idempotent, marker "tc-osfit" (the block is replaced in place). Both live-table/*.html, after host-on-screen/,
first-rules/ and chat-font/, before lang-dormant/ and fouc/.
  python3 onscreen-fit/patch.py
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = 'html body .qban:not(.tc-fr)'
CSS = ('<style id="tc-osfit">/* onscreen-fit: the host\'s message is a line above the videos */\n'
       '@keyframes tcosf{from{opacity:0}to{opacity:1}}\n'
       + S + '{position:static;transform:none;width:auto;max-width:none;min-width:0;margin:0 0 12px;flex:none;'
       'display:flex;flex-wrap:wrap;align-items:baseline;justify-content:center;gap:2px 10px;text-align:left;'
       'padding:10px 18px;border-radius:12px;box-shadow:none;animation:tcosf .3s ease-out}\n'
       + S + '[hidden]{display:none}\n'
       + S + ' small{margin:0;flex:none;font-size:13px}\n'
       + S + ' p{font-size:15px;min-width:0;overflow-wrap:anywhere}\n'
       '@media (max-width:640px){' + S + '{margin:0 0 8px;padding:9px 14px}}\n'
       '</style>')
RX = re.compile(r'<style id="tc-osfit">.*?</style>', re.S)
for name in ("timecapsule-live-table.html", "timecapsule-live-table-real.html"):
    p = os.path.join(ROOT, "live-table", name); t = open(p, encoding="utf8").read(); o = t
    if RX.search(t): t = RX.sub(lambda m: CSS, t, 1)
    else: i = t.rfind("</body>"); assert i > 0; t = t[:i] + CSS + "\n" + t[i:]
    if t != o: open(p, "w", encoding="utf8").write(t); print(name, "patched")
    else: print(name, "already patched")
