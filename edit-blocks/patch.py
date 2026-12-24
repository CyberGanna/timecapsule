"""Edit table pop-up as blocks (Gabriele 2026-12-24: "update this popup with new concept of boxes for each
section. Also, I see the scroll bar. It shouldn't be there.").
Same idea as Host a table (host-steps/): each section sits in its own block. The pop-up still scrolls on a
short window, but the scroll bar is not drawn. Only the look changes; the fields and rules stay as built by edit-table/.
Pages: the table page and both My tables copies. Idempotent: the block is replaced on every run.
Run after edit-table/ patches, before fouc/."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
FILES = ['table-detail/timecapsule-table.html', 'help/live-pages/mytables.html', 'invite/pages/mytables.html']
css = open(os.path.join(HERE, 'blocks.css'), encoding='utf8').read()
js = open(os.path.join(HERE, 'blocks.js'), encoding='utf8').read()
BLOCK = '<style id="tc-edit-blocks-css">' + css + '</style><script id="tc-edit-blocks-js">' + js.replace('</', '<\\/') + '</script>'
PAT = re.compile(r'<style id="tc-edit-blocks-css">.*?</style><script id="tc-edit-blocks-js">.*?</script>', re.S)
for f in FILES:
    p = os.path.join(ROOT, f); h = open(p, encoding='utf8').read()
    h = PAT.sub('', h)
    i = h.rfind('</body>')
    # some copies end with a <template> that holds another page: its </body> is not the page's own
    own = i >= 0 and h[i:].replace('</body>', '').replace('</html>', '').strip() == ''
    h = (h[:i] + BLOCK + h[i:]) if own else h + BLOCK
    open(p, 'w', encoding='utf8').write(h); print('patched', f)
