"""Table page: no "Good to know" on a table you host (Gabriele 2026-12-24: "Do we need this in My table page?").
The three tips (listen first, camera on, one hour) are for guests; a host already knows them.
Guests still see the section. Past tables are unchanged (they show kept notes there instead).
Idempotent (marker tc-nogood-host). Re-run after rebuilding the table page, before fouc/."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, 'table-detail/timecapsule-table.html')
h = open(F, encoding='utf8').read()
if 'tc-nogood-host' in h: print('already applied'); sys.exit()
old = 'return `<h2>Good to know</h2>'
if h.count(old) != 1: sys.exit('anchor %d' % h.count(old))
h = h.replace(old, '/*tc-nogood-host*/if(st.kind==="host")return "";\n  ' + old)
# an empty section must not leave its divider and spacing behind
h = h.replace('</head>', '<style id="tc-nogood-host-css">.tds-good:empty{display:none!important}</style></head>', 1) if '</head>' in h else h + '<style id="tc-nogood-host-css">.tds-good:empty{display:none!important}</style>'
open(F, 'w', encoding='utf8').write(h); print('done')
