"""Chats: the table icon inside the message box (the "Invite to a table" button beside Send) is
bigger (Gabriele 2026-12-26: "Make the table icon in the chat a bit bigger", with a picture of
the message box): 24px instead of 17px, line 1.6 like the bottom bar's Tables icon.
The icon on a table's tile in the chat list keeps its size (52% of the tile).
Idempotent. Run after chats-table-icon/patch.py.
Usage: python3 chats-table-icon/patch_bigger.py [files]  (default: both Chats pages)"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or ['help/live-pages/chats.html', 'invite/pages/chats.html']
OLD = '.att svg{width:17px;height:17px}'
NEW = '.att svg{width:24px;height:24px;stroke-width:1.6}'
TILE_BIG = '.pic.grp .a svg{width:68%;height:68%;'   # a first reading of the ask, undone
TILE = '.pic.grp .a svg{width:52%;height:52%;'
for rel in FILES:
    p = os.path.join(ROOT, rel); s = o = open(p, encoding='utf8').read()
    s = s.replace(TILE_BIG, TILE)
    if NEW not in s:
        assert OLD in s, rel
        s = s.replace(OLD, NEW)
    if s != o: open(p, 'w', encoding='utf8').write(s)
    print('patched' if s != o else 'unchanged', rel)
