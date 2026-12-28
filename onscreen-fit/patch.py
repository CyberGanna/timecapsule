"""The message shown over the video fits its words (Gabriele 2026-12-27, with a picture of a one-word
message in a box as wide as the table: "let's adapt the size of the messages accordingly").
The host's "On screen" box is now as wide as its text, up to the width it had; long messages wrap as before.
The first-rules box (.tc-fr, with its close button) is not touched.
Idempotent, marker "tc-osfit". Both live-table/*.html, after host-on-screen/, first-rules/ and chat-font/,
before lang-dormant/ and fouc/.
  python3 onscreen-fit/patch.py
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = ('<style id="tc-osfit">/* onscreen-fit: the box over the video is as wide as its words */\n'
       '@keyframes tcosf{from{opacity:0}to{opacity:1}}\n'
       '/* centred with side margins, so the widest it can be is the room it has, not half of it */\n'
       'html body .qban:not(.tc-fr){left:16px;right:16px;margin:0 auto;transform:none;width:-moz-fit-content;width:fit-content;min-width:0;max-width:min(720px,calc(100% - 32px));padding:12px 20px;animation:tcosf .3s ease-out}\n'
       'html body .qban:not(.tc-fr) p{overflow-wrap:anywhere}\n'
       '@media (max-width:640px){html body .qban:not(.tc-fr){transform:translateY(-50%);max-width:min(420px,calc(100% - 32px));padding:14px 20px}}\n'
       '</style>')
for name in ("timecapsule-live-table.html", "timecapsule-live-table-real.html"):
    p = os.path.join(ROOT, "live-table", name); t = open(p, encoding="utf8").read()
    if 'id="tc-osfit"' in t: print(name, "already patched"); continue
    i = t.rfind("</body>"); assert i > 0
    open(p, "w", encoding="utf8").write(t[:i] + CSS + "\n" + t[i:]); print(name, "patched")
