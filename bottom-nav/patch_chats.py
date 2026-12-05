"""Chats page with the phone bottom bar (Gabriele 2026-12-05): the chat list is shortened so it ends
above the bar; inside an open chat the bar hides so the message box sits at the bottom, as in other
messaging apps (Back returns to the list and the bar). Run after bottom-nav/patch.py. Marker "tc-bnav-chats".
Usage: python3 bottom-nav/patch_chats.py [files]  (default: both Chats pages)"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or ['help/live-pages/chats.html', 'invite/pages/chats.html']
CSS = ('<style id="tc-bnav-chats">@media (max-width:640px){'
       '.app{height:calc(100vh - 56px - 72px - env(safe-area-inset-bottom,0px))}'
       'body:has(.app.open){padding-bottom:0!important}body:has(.app.open) .tcbn{display:none}'
       'body:has(.app.open) .app{height:calc(100vh - 56px)}}</style>')
for rel in FILES:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    if 'id="tc-bnav-chats"' in s: print('unchanged', rel); continue
    k = s.index('<style id="tc-bnav-css">')
    s = s[:k] + CSS + s[k:]
    open(p, 'w', encoding='utf8').write(s); print('patched', rel)
