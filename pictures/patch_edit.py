"""Gabriele 2026-12-28: "in edit table i can not select pictures from the new library. shall we add the option?"
Edit table (My tables and the table page) and Change picture (past tables on My tables) get the same choice
as Host a table: "See all" opens the pictures of the table's topic, "Use my own" uploads one.
Drag and zoom stay for the host's own picture only. Tables people asked for (backed-guard/) keep their own set.
Pages: the table page and both My tables copies. Idempotent: the block is replaced on every run.
Run after edit-table/, edit-blocks/ and backed-guard/, before lang-dormant/ and fouc/."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
FILES = ['table-detail/timecapsule-table.html', 'help/live-pages/mytables.html', 'invite/pages/mytables.html']
css = open(os.path.join(HERE, 'edit.css'), encoding='utf8').read()
js = open(os.path.join(HERE, 'edit.js'), encoding='utf8').read()
I18N = {"See all": ["Vedi tutte", "Ver todas", "See all"], "Use my own": ["Usa la mia", "Usar la mía", "Use my own"]}
import json
PAT = re.compile(r'<!--tc-pkedit-->.*?<!--/tc-pkedit-->', re.S)
for f in FILES:
    p = os.path.join(ROOT, f); h = open(p, encoding='utf8').read()
    h = PAT.sub('', h)
    block = '<!--tc-pkedit--><style>' + css + '</style>'
    if '/pictures/list.js' not in h: block += '<script src="/pictures/list.js"></script>'
    if '/pictures/picker.js' not in h: block += '<script src="/pictures/picker.js"></script>'
    block += '<script>(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,' + json.dumps(I18N, ensure_ascii=False) + ');</script>'
    block += '<script>' + js.replace('</', '<\\/') + '</script><!--/tc-pkedit-->'
    i = h.rfind('</body>')
    own = i >= 0 and h[i:].replace('</body>', '').replace('</html>', '').strip() == ''
    h = (h[:i] + block + h[i:]) if own else h + block
    open(p, 'w', encoding='utf8').write(h); print('patched', f)
