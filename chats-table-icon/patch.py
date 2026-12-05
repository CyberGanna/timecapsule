"""Chats: a table's group chat shows the bottom bar's Tables icon (round table with four chairs,
bottom-nav v5) on its topic-coloured tile, instead of the topic icon (Gabriele 2026-12-05).
Invite and Conversation cards inside chats keep their topic icon. Idempotent, marker "TCTBL_IC".
Usage: python3 chats-table-icon/patch.py [files]  (default: both Chats pages)"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or ['help/live-pages/chats.html', 'invite/pages/chats.html']
OLD = 'if(c.kind==="table")return `<div class="pic grp" style="--c:${THEMES[c.theme]}"><div class="a">${icon(c.theme)}</div></div>`;'
NEW = 'if(c.kind==="table")return `<div class="pic grp" style="--c:${THEMES[c.theme]}"><div class="a">${TCTBL_IC}</div></div>`;'
IC = ('const TCTBL_IC=\'<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.6" '
      'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4.4"/>'
      '<path d="M8.34 5.11A7.8 7.8 0 0 1 15.66 5.11M18.89 8.34A7.8 7.8 0 0 1 18.89 15.66M15.66 18.89A7.8 7.8 0 0 1 8.34 18.89M5.11 15.66A7.8 7.8 0 0 1 5.11 8.34"/></svg>\';\n')
OLDB = '<circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="3.5" r="1.6"/><circle cx="20.5" cy="12" r="1.6"/><circle cx="12" cy="20.5" r="1.6"/><circle cx="3.5" cy="12" r="1.6"/>'
NEWB = '<circle cx="12" cy="12" r="4.4"/><path d="M8.34 5.11A7.8 7.8 0 0 1 15.66 5.11M18.89 8.34A7.8 7.8 0 0 1 18.89 15.66M15.66 18.89A7.8 7.8 0 0 1 8.34 18.89M5.11 15.66A7.8 7.8 0 0 1 5.11 8.34"/>'
for rel in FILES:  # v2: the "Invite to a table" button in the message box gets the same icon
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    if OLDB in s: open(p, 'w', encoding='utf8').write(s.replace(OLDB, NEWB)); print('invite button', rel)
for rel in FILES:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    if 'TCTBL_IC' in s: print('unchanged', rel); continue
    assert OLD in s, rel
    s = s.replace(OLD, NEW).replace('function pic(c){', IC + 'function pic(c){', 1)
    open(p, 'w', encoding='utf8').write(s); print('patched', rel)
