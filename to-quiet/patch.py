"""Live Table Chat: one way to choose who you write to (Gabriele 2026-12-27 8:20 PM ET: "once selected you
should only see the bold text without box around. When I select a private chat maybe it's better if we keep
the same system: To: Mia only. Instead of the Back to table. I will still maintain a different header.").
- The To menu is a quiet menu: "To", the chosen name in bold white and a small arrow; no box.
- In a private chat the To line stays ("To Mia only"); choosing "Everyone at the table" there goes back
  to the table chat, so the "Table chat" button in the private header is gone. The header itself stays.
- 8:27 PM ET "do we need avatars in the chat?": no; the small face in the private header is gone.
- 8:56 PM ET, with a picture of a teal ring around "Mia only" after choosing: "just show name not teal border".
  The ring was the focus outline; it is gone (the name is underlined for keyboard focus instead).
Idempotent, marker "tc-toquiet". Both live-table/*.html, after private-chat/, chat-font/ and chat-box/,
before lang-dormant/ and fouc/.
  python3 to-quiet/patch.py
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARROW = ("url(\\\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' "
         "stroke='%23C9CFF0' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M6 9l6 6 6-6'/%3E%3C/svg%3E\\\")")
S = 'html .panel #p-msg .compose .to select'
CSS = ('<style id="tc-toquiet">/* to-quiet: the To menu is a bold name with a small arrow, also in a private chat */\n'
       + S + '{-webkit-appearance:none;appearance:none;flex:0 1 auto;field-sizing:content;min-width:0;max-width:100%;height:30px;'
       'border:0;border-radius:6px;box-shadow:none;background:' + ARROW.replace('\\"', '"') + ' no-repeat right 0 center/15px;'
       'padding:0 21px 0 0;color:#fff;font-weight:600;cursor:pointer;text-overflow:ellipsis}\n'
       + S + ',' + S + ':focus,' + S + ':focus-visible{outline:0!important;border:0!important;box-shadow:none!important}\n'
       '/* keyboard users still see where they are: the name is underlined */\n'
       + S + ':focus-visible{text-decoration:underline;text-underline-offset:4px}\n'
       + S + ' option{color:#111;font-weight:400}\n'
       'html .panel #p-msg.pv .compose .to{display:flex}\n'
       'html .panel #p-msg .pvbar .pvback{display:none}\n'
       '/* no face in the private header: the name says it, the person is on screen */\n'
       'html .panel #p-msg .pvbar .pva{display:none}\n'
       '</style>')
RX = re.compile(r'<style id="tc-toquiet">.*?</style>', re.S)
for name in ("timecapsule-live-table.html", "timecapsule-live-table-real.html"):
    p = os.path.join(ROOT, "live-table", name); t = open(p, encoding="utf8").read(); o = t
    if RX.search(t): t = RX.sub(lambda m: CSS, t, 1)
    else: i = t.rfind("</body>"); assert i > 0; t = t[:i] + CSS + "\n" + t[i:]
    if t != o: open(p, "w", encoding="utf8").write(t); print(name, "patched")
    else: print(name, "already patched")
