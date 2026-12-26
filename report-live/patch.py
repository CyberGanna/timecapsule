#!/usr/bin/env python3
"""Report and Block from a picture on the Live Table; mind-blown on a double tap (2026-12-26).

Adds rep.css, rep.js and the IT/ES words to both Live Table pages.
Safe to run again. Run after the other Live Table patches, before lang-dormant/ and fouc/.
"""
import json, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
PAGES = ["live-table/timecapsule-live-table.html", "live-table/timecapsule-live-table-real.html"]
css = (HERE / "rep.css").read_text(encoding="utf-8")
js = (HERE / "rep.js").read_text(encoding="utf-8")
words = json.dumps(json.loads((HERE / "dict.json").read_text(encoding="utf-8")), ensure_ascii=False, separators=(",", ":"))
block = ('<!--tc-report-live--><style id="tc-report-live">' + css + '</style>'
         '<script id="tc-report-live-dict">(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,' + words + ');</script>'
         '<script id="tc-report-live-js">' + js + '</script><!--/tc-report-live-->')
for page in PAGES:
    p = ROOT / page
    s = p.read_text(encoding="utf-8")
    s = re.sub(r"<!--tc-report-live-->.*?<!--/tc-report-live-->", "", s, flags=re.S)
    i = s.rfind("</body>")
    if i < 0:
        raise SystemExit(page + ": no </body>")
    p.write_text(s[:i] + block + s[i:], encoding="utf-8")
    print("patched", page)
