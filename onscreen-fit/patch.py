"""The host's "On screen" message has a place of its own (Gabriele 2026-12-27).
First: "let's adapt the size of the messages accordingly" (a one-word message sat in a box as wide as the table).
Then, on the small box floating over the videos: "can we find a better place or system to display these
on screen messages? It looks random".
Now it is one slim line between the top bar and the videos, always in the same place, covering no face:
host's name in gold, then the words, centred; long messages wrap. Same on phones.
8:03 PM ET, asked whether the same goes for the rules tip and the double-tap tip: "Same for tooltips of rules
and double click for emoji?" So the welcome rules (.tc-fr, teal edge, close button) and the tips (.tc-htip swipe, .rp-tip double tap)
sit in that same line too.
Idempotent, marker "tc-osfit" (the block is replaced in place). Both live-table/*.html, after host-on-screen/,
first-rules/ and chat-font/, before lang-dormant/ and fouc/.
  python3 onscreen-fit/patch.py
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = 'html body .qban'
CSS = ('<style id="tc-osfit">/* onscreen-fit: host message, welcome rules and tips share one line above the videos */\n'
       '@keyframes tcosf{from{opacity:0}to{opacity:1}}\n'
       + S + '{position:relative;left:auto;top:auto;transform:none;width:auto;max-width:none;min-width:0;margin:0 0 12px;flex:none;order:-1;'
       'display:flex;flex-wrap:wrap;align-items:baseline;justify-content:center;gap:2px 10px;text-align:left;'
       'padding:10px 18px;border-radius:12px;box-shadow:none;animation:tcosf .3s ease-out}\n'
       + S + '[hidden]{display:none}\n'
       + S + ' small{margin:0;flex:none;font-size:13px}\n'
       + S + ' p{font-size:15px;min-width:0;overflow-wrap:anywhere}\n'
       + S + '.tc-fr{padding-left:46px;padding-right:46px}\n'
       + S + ' .tc-frx{top:50%;right:6px;margin-top:-18px}\n'
       '/* tips (double tap, swipe to hide): same place, same shape, quiet edge */\n'
       'html body .stagewrap>.tc-htip,html body .stagewrap>.rp-tip{position:static;inset:auto;width:auto;background:#0E1430;color:#fff;text-align:center;font-weight:500;line-height:1.35;transform:none;left:auto;top:auto;max-width:none;order:-1;flex:none;margin:0 0 12px;'
       'padding:10px 18px;border-radius:12px;border:1px solid rgba(255,255,255,.16);box-shadow:none;font-size:15px;animation:tcosf .3s ease-out}\n'
       '@media (max-width:640px){' + S + ',html body .stagewrap>.tc-htip,html body .stagewrap>.rp-tip{margin:0 0 8px;padding:9px 14px}' + S + '.tc-fr{padding-left:40px;padding-right:40px}}\n'
       '</style>')
RX = re.compile(r'<style id="tc-osfit">.*?</style>', re.S)
for name in ("timecapsule-live-table.html", "timecapsule-live-table-real.html"):
    p = os.path.join(ROOT, "live-table", name); t = open(p, encoding="utf8").read(); o = t
    if RX.search(t): t = RX.sub(lambda m: CSS, t, 1)
    else: i = t.rfind("</body>"); assert i > 0; t = t[:i] + CSS + "\n" + t[i:]
    if t != o: open(p, "w", encoding="utf8").write(t); print(name, "patched")
    else: print(name, "already patched")
