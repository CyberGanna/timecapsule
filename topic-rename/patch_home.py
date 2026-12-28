"""Home page "Find a table" chips use only the 16 table topics (Gabriele 2026-12-28: "change it now").
Climate and Technology tables move under Science & Tech, Design under Art & Design,
Food becomes Home, Psychology becomes Wellbeing. Run after landing-now/ and topic-rename/patch.py.
The frozen page A (landing/timecapsule-home.html) is left alone. Safe to run twice."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["landing/body.html", "landing/sitdown-home.html", "landing/timecapsule-landing.html", "landing/timecapsule-landing-artifact.html"]
MERGE = [("Climate", '"Science & Tech"'), ("Technology", '"Science & Tech"'), ("Design", '"Art & Design"')]
RENAME = [("Food", "Home"), ("Psychology", "Wellbeing")]
HOME_COL = 'Home:"#5FE0DE"'
HOME_ICON = """Home:'<path d="M4 11l8-7 8 7M6 9.5V20h12V9.5M10 20v-5h4v5"/>'"""
WELL_ICON = """Wellbeing:'<path d="M5 19.5C5 11 10 5 20 4.5c-.3 9.8-6 15-14.5 15"/><path d="M5 19.5c3-4.3 6.3-7.3 10-9.5"/>'"""

def block(s, key):
    """(start, end, rows) of `key:[[...]]` in the table data; end is after the closing ]]."""
    a = s.find("\n    " + key + ":[[")
    if a < 0: return None
    a += 5
    b = s.index("]]", a) + 2
    return a, b, s[a + len(key) + 2:b - 1]

def chip(q):
    return re.compile(r'<button type="button" class="lf-tag" data-q="%s" aria-pressed="false"><i></i><span>%s</span></button>' % (q, q))

for rel in FILES:
    p = os.path.join(ROOT, rel); s = open(p, encoding="utf-8").read(); t = s
    for old, new in MERGE:
        if 'data-q="%s"' % old not in t: continue
        src = block(t, old); assert src, (rel, old)
        rows = src[2]
        # take the block out with its comma
        a, b = src[0], src[1]
        t = t[:a] + t[b:].lstrip(",").lstrip("\n").lstrip(" ") if t[b] == "," else t[:a].rstrip().rstrip(",") + t[b:]
        dst = block(t, new); assert dst, (rel, new)
        t = t[:dst[1] - 1] + ",\n      " + rows + t[dst[1] - 1:]
        t, n = chip(old).subn("", t); assert n == 1, (rel, old, n)
    for old, new in RENAME:
        if 'data-q="%s"' % old not in t: continue
        src = block(t, old); assert src, (rel, old)
        t = t[:src[0]] + new + t[src[0] + len(old):]
        t, n = chip(old).subn('<button type="button" class="lf-tag" data-q="%s" aria-pressed="false"><i></i><span>%s</span></button>' % (new, new), t)
        assert n == 1, (rel, old, n)
    m = re.search(r'var C=\{[^}]*Philosophy:"#F29BD0"[^}]*\}', t); assert m, rel
    if HOME_COL not in m.group(0): t = t[:m.start()] + 'var C={' + HOME_COL + "," + t[m.start() + 7:]
    a = t.index("var TI={"); b = t.index("var D={", a); ti = t[a:b]
    if "Home:'" not in ti: ti = ti.replace("var TI={", "var TI={" + HOME_ICON + ",\n   ", 1)
    if "Wellbeing:'" not in ti: ti = ti.replace("var TI={", "var TI={" + WELL_ICON + ",\n   ", 1)
    t = t[:a] + ti + t[b:]
    if t != s: open(p, "w", encoding="utf-8").write(t)
    print("1" if t != s else "0", rel)
