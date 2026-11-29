"""Tables page list rows on phones: time on its own line above the title (Gabriele 2026-11-29,
"mobile there is a lot of dead space, especially under LIVE"). Phones only (max-width 640px):
the left time column ("Live / 33 min in", "18:00 / in 2 h") becomes one short line at the top
of the row, so title, chairs and buttons use the full width. Desktop unchanged.
Idempotent: re-run after any rebuild of the Tables page, after tables-phone/patch.py and
listen-row/patch.py.  python3 tables-phone/patch_toprow.py
"""
import os, re, sys
P = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'help', 'live-pages', 'agenda.html')
CSS = """<style id="tc-toprow">@media (max-width:640px){
body .ev{grid-template-columns:minmax(0,1fr) auto!important;grid-template-areas:"t t" "i i" "c b"!important;gap:8px 12px!important;padding:16px 0!important}
body .ev:has(.lsw){grid-template-areas:"t t" "i i" "c c" "b b"!important}
body .ev .tm{grid-area:t;display:flex;align-items:center;gap:8px;min-width:0}
body .ev .tm b,body .ev .tm.lv b{display:flex;align-items:center;gap:6px;font-size:14px!important;line-height:1.2}
body .ev .tm.lv b i{width:7px;height:7px}
body .ev .tm span{font-size:13px!important}
body .ev .tm span::before{content:"\\00B7";margin-right:8px;color:var(--mute)}
body .ev .tm.lv b{text-transform:none}
body .ev .ei{margin-top:-2px}
body .ev .lsw{margin-top:4px!important}
}</style>"""
s = open(P, encoding='utf-8').read()
s = re.sub(r'<style id="tc-toprow">.*?</style>', '', s, flags=re.S)
i = s.rfind('</body>'); assert i > 0
open(P, 'w', encoding='utf-8').write(s[:i] + CSS + s[i:]); print('patched', P)
