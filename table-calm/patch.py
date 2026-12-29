#!/usr/bin/env python3
"""Calmer table page (2026-12-29).
Run on table-detail/timecapsule-table.html after edit-table/, edit-blocks/, backed-guard/,
pictures/patch_edit.py; before lang-dormant/ and fouc/. Safe to run twice."""
import re, sys, pathlib
here = pathlib.Path(__file__).parent
f = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else here.parent / "table-detail/timecapsule-table.html")
s = f.read_text()
s = re.sub(r'<style id="tc-tcalm">.*?</style>\n?', '', s, flags=re.S)
s = re.sub(r'<script id="tc-tcalm-js">.*?</script>\n?', '', s, flags=re.S)
css = '<style id="tc-tcalm">\n' + (here / "calm.css").read_text() + '</style>\n'
js = '<script id="tc-tcalm-js">' + (here / "calm.js").read_text() + '</script>\n'
# style goes last in <head> so it wins over the earlier table-page styles
i = s.index('</head>')
s = s[:i] + css + s[i:]
i = s.rindex('</body>')
s = s[:i] + js + s[i:]
# a hosted table with no picture of its own shows its topic picture, like everywhere else
old = ':`<div class="tcplain"><svg viewBox="0 0 24 24" aria-hidden="true">${TICON[t.topic]||TICON.Philosophy}</svg></div>`}'
new = ':/*tc-tcalm-pic*/(window.SDSPics&&SDSPics.url(t.topic,t.title))?`<img src="${SDSPics.url(t.topic,t.title)}" alt="">`' + old
if '/*tc-tcalm-pic*/' not in s:
    assert s.count(old) == 1, "host placeholder not found"
    s = s.replace(old, new)
f.write_text(s)
print("table-calm applied to", f)
