"""Host a table: the picture reaches the new table's page (Gabriele 2026-12-24: "the next page with my table
doesn't show the picture I uploaded").
made-direct/patch.py cleared "tc-created" from the browser session just before opening the table page, and that
record is what carries the picture (with its position and zoom) to the table page. It is no longer cleared.
Idempotent. Run after made-direct/patch.py, on the same four pages."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = '/* tc-made: straight to the new table (Gabriele 2026-11-30) */try{sessionStorage.removeItem("tc-created")}catch(e){}'
NEW = '/* tc-made: straight to the new table (Gabriele 2026-11-30) *//* tc-keeppic: the saved record carries the picture to the table page */'
for rel in ['help/live-pages/create.html', 'invite/pages/create.html', 'help/live-pages/agenda.html', 'invite/pages/agenda.html']:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    if 'tc-keeppic' in s: print('unchanged', rel); continue
    assert s.count(OLD) == 1, rel
    open(p, 'w', encoding='utf8').write(s.replace(OLD, NEW)); print('patched', rel)
