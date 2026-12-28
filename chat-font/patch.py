"""Chat text one point larger (Gabriele 2026-12-26: "I would increase font 1 point in chat section", then "Both").
1) Chats page (help/live-pages/chats.html): every text size of the list, the open chat, the new-chat
   "To" step, drafts and the report sheet goes up by 1px. The shared header and bottom bar are not touched.
2) Live Table, Chat tab only (both live-table/*.html): the two panel sizes set by panel-type/ go up by 1px
   inside #p-msg (16/14 -> 17/15, phones 17/15 -> 18/16). The top line of the tab keeps the size it
   shares with the Notes and People tabs.
   2026-12-27 (his iPhone test: "that grayish text on the chat should be smaller so they don't compete
   with the actual chat message"; "highlight more the selection in the to: menu"): the chosen name in the
   To menu is white, heavier, with a teal edge; the small grey lines in the Chat tab are 12px (13px on phones).
   2026-12-27 evening (on his computer: "decrease the font size on desktop"): on screens wider than a phone
   the Chat tab is 15/13 (it was 17/15); phones keep 18/16.
   Minutes later: "decrease font size on chat again": 14/12 on desktop.
   Then "use same font size for notes too": the Notes tab is 14/12 on desktop as well.
   8:59 PM ET: "font size too big on mobile. use iphone standards": phones 16/14, grey lines 12 (were 18/16/13),
   Notes too (was 17/15). The box you type in stays 16 (smaller makes iPhone zoom in).
Idempotent, marker "tc-chatfont". Run after every other patch of these pages (Chats: after controls-rule/;
Live Table: after panel-type/, private-chat/, host-on-screen/), before lang-dormant/ and fouc/.
  python3 chat-font/patch.py
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# selector -> size before (px); written +1
CHATS = [
 ('.lh h1', 22), ('.search input', 14), ('.filters button', 12.5),
 ('.cv .nm', 14.5), ('.cv .tm', 11.5), ('.cv .pv', 13), ('.cv .un', 11), ('.tchip', 10.5), ('.modchip', 10.5),
 ('.ch .nm', 15.5), ('.ch .sub', 12.5), ('.day', 11.5), ('.ctx', 12),
 ('.bub', 14), ('.bub .who', 12), ('.bub .tt', 10.5),
 ('.inv .k', 11), ('.inv h3', 15.5), ('.inv .m', 12.5), ('.inv .go', 14),
 ('.composer input', 14.5), ('.att', 13), ('.note', 11.5),
 ('.dlg h2', 18), ('.dlg p', 13), ('.opt b', 14), ('.opt small', 12),
 ('.to label', 11.5), ('.to input', 15), ('.to li', 14), ('.to li small', 12), ('.to li.none', 13),
 ('.to .hint', 13), ('.to .pv', 14), ('.to .pvl', 11.5),
 ('.draft .dl', 11.5), ('.draft .dsend', 14), ('.draft .dx', 14),
]
def px(v): return ('%g' % v) + 'px'
CSS_CHATS = '<style id="tc-chatfont">/* chat-font: chat text one point larger */\n' + \
    '\n'.join('html body %s{font-size:%s}' % (s, px(v + 1)) for s, v in CHATS) + '\n</style>'
CSS_LIVE = ('<style id="tc-chatfont">/* chat-font: Chat tab text one point larger */\n'
            'html .panel #p-msg{--tc-t1:14px;--tc-t2:12px}\n'
            '/* lines closer together (Gabriele, 2026-12-27 9:01 PM ET: "space between lines maybe tight it a bit"): 1.3, was 1.45 */\n'
            'html .panel #p-msg .bub,html .panel #p-notes .nb p,html .panel .inrow textarea{line-height:1.3}\n'
            '/* People tab follows the same sizes (Gabriele, 2026-12-27 9:18 PM ET: "update font sizes in people too") */\n'
            'html .panel #p-pp .pp .i div{font-size:14px}html .panel #p-pp .pp .i small{font-size:12px}html .panel #p-pp .phead,html .panel #pphead,html .panel #p-pp .tc-bal{font-size:13px}\n'
            '@media (max-width:640px){html .panel #p-pp .pp .i div{font-size:16px}html .panel #p-pp .pp .i small{font-size:14px}}\n'
            '/* phones: iPhone text sizes (16 for what you read, 14 around it, 12 for the grey lines) */\n'
            '@media (max-width:640px){html .panel #p-msg,html .panel #p-notes{--tc-t1:16px;--tc-t2:14px}}\n'
            '/* Notes tab: same sizes as Chat on desktop; phones keep theirs */\n'
            '@media (min-width:641px){html .panel #p-notes{--tc-t1:14px;--tc-t2:12px}}\n'
            'html .panel #p-msg>.phead{font-size:13px}\n'
            '@media (max-width:640px){html .panel #p-msg>.phead{font-size:13px}}\n'
            '/* the grey lines (who, when, "Only X sees this") stay small, so the message itself leads */\n'
            'html .panel #p-msg .bub small{font-size:12px;opacity:.7;margin-bottom:2px}\n'
            'html .panel #p-msg .pvbar .pvi{font-size:14px}\n'
            'html .panel #p-msg .pvbar .pvi small{font-size:12px}\n'
            '@media (max-width:640px){html .panel #p-msg .bub small,html .panel #p-msg .pvbar .pvi small{font-size:12px}'
            'html .panel #p-msg .pvbar .pvi{font-size:15px}}\n'
            '/* who the message goes to is plain to see: white, heavier, teal edge */\n'
            'html .panel #p-msg .compose .to select{color:#fff;font-weight:600;border-color:rgba(46,196,198,.7)}\n</style>')
JOBS = [('help/live-pages/chats.html', CSS_CHATS),
        ('live-table/timecapsule-live-table.html', CSS_LIVE),
        ('live-table/timecapsule-live-table-real.html', CSS_LIVE)]
RX = re.compile(r'<style id="tc-chatfont">.*?</style>', re.S)
for rel, css in JOBS:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf-8').read(); o = s
    if RX.search(s): s = RX.sub(lambda m: css, s, 1)  # keep the block where it is
    else: b = s.rindex('</body>'); s = s[:b] + css + s[b:]
    if s != o: open(p, 'w', encoding='utf-8').write(s); print('patched', rel)
    else: print('already patched', rel)
