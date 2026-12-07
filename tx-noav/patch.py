"""Transcripts without avatars (Karim 2026-12-07: "Do we need the avatars next to the transcripts?" ... "Yes").

Each passage keeps only the speaker line (name, Host tag, time) above the words, flush with the
column: no coloured initial circle on the saved conversation page, the full transcript reader
or the after-the-table excerpt. Faces shown once at the top (video, people) are untouched.

Usage: python3 tx-noav/patch.py library/timecapsule-library.html
Run after conv-calm/, anon-tile/, appear-line/ and the other library patches, before fouc/.
Idempotent.
"""
import re, sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
CSS = '''<style id="tc-tx-noav">
.tx>li>.av{display:none!important}
.tx>li{grid-template-columns:minmax(0,1fr)!important;gap:0!important}
.tx{gap:22px!important}
</style>
'''
s = re.sub(r'<style id="tc-tx-noav">.*?</style>\n', '', s, flags=re.S)
s = s.replace('</head>', CSS + '</head>', 1)
open(p, 'w', encoding='utf-8').write(s)
print('tx-noav: ok')
