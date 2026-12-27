"""Chats: the table icon on a table's group chat tile is a bit bigger (Gabriele 2026-12-26:
"Make the table icon in the chat a bit bigger"): 68% of the tile instead of 52%
(about 27px instead of 21px on the 40px tile). Idempotent. Run after chats-table-icon/patch.py.
Usage: python3 chats-table-icon/patch_bigger.py [files]  (default: both Chats pages)"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or ['help/live-pages/chats.html', 'invite/pages/chats.html']
OLD = '.pic.grp .a svg{width:52%;height:52%;'
NEW = '.pic.grp .a svg{width:68%;height:68%;'
for rel in FILES:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    if NEW in s: print('unchanged', rel); continue
    assert OLD in s, rel
    open(p, 'w', encoding='utf8').write(s.replace(OLD, NEW)); print('patched', rel)
