#!/usr/bin/env python3
"""faces-room: roomier faces in the globe's listening headline, bigger stop square on every player.

Gabriele 2026-12-14: "Expand the avatars. They are too cramped. Also make the square icon of the
stop of the players bit bigger".

1. Globe (World + home hero), listening headline: the faces no longer overlap. They sit side by
   side, almost touching (4px gap; "Bit closer together almost touching") and wrap to a second line if a table is too large for the screen.
2. The stop square is 13px (was 9 to 10px, and under 6px in the line under the header of the
   globe) on: the globe's "Stop listening" and "Stop", the Tables page cards and list rows while
   listening, the line under the header, and the Table page.

CSS only. Idempotent, marker "tc-faces-room". Run after globe-calm/, cards-listen/,
desktop-listen-inline/, table-speaker-line/; before lang-dormant/ and fouc/.
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GLOBE = '''
/* faces side by side, none hidden behind another */
#lbar .lb-faces{flex-wrap:wrap;gap:4px}
#lbar .lb-faces .f,#lbar .lb-faces .f:first-child{flex:none;margin-left:0!important}
#lbar .lb-x:before{width:13px!important;height:13px!important;border-radius:3px!important}
#lmini .x svg{width:31px!important;height:31px!important;margin:-9px -7px!important}
'''
TABLES = '''
main .live article.tbl.cc.cli-on .lsw a.lsn:before,#cli-bar .cb-stop:before,#main .agenda>.ev.dli-on>.lsw a.lsn:before,.acts2 a.lsn.tclb-cur:before{width:13px!important;height:13px!important;border-radius:3px!important}
.dli-stop i{width:12px!important;height:12px!important;border-radius:3px!important}
'''
FILES = {
 'world/timecapsule-world.html': GLOBE, 'landing/world-base.html': GLOBE,
 'landing/timecapsule-landing.html': GLOBE, 'landing/timecapsule-landing-artifact.html': GLOBE,
 'help/live-pages/agenda.html': TABLES, 'table-detail/timecapsule-table.html': TABLES,
}
for rel, css in FILES.items():
    f = os.path.join(ROOT, rel)
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'<style id="tc-faces-room">.*?</style>', '', s, flags=re.S)
    i = s.rindex('</body>')
    s = s[:i] + '<style id="tc-faces-room">' + css + '</style>' + s[i:]
    open(f, 'w', encoding='utf-8').write(s)
    print('faces-room patched', rel)
