#!/usr/bin/env python3
"""Mock-up pages: the table pictures come from our own /pictures/ (pictures/list.js),
chosen by topic and title, with the old link kept as the fallback. Safe to run again.
Run it again after a page listed here is rebuilt."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
TAG = '<script src="/pictures/list.js"></script>'
OWN = "(window.SDSPics&&SDSPics.url(%s,%s))"
PAGES = ["help/live-pages/agenda.html", "help/live-pages/mytables.html", "help/live-pages/table.html",
         "invite/pages/agenda.html", "invite/pages/table.html", "table-detail/timecapsule-table.html",
         "landing/body.html", "landing/sitdown-home.html", "landing/timecapsule-landing.html"]
for name in PAGES:
    f = ROOT / name
    s = f.read_text(encoding="utf-8")
    if TAG in s:
        print("already", name); continue
    n = 0
    # Tables page
    s, k = re.subn(r"function tblU\(t,sm\)\{", "function tblU(t,sm){const own=t&&!t._new&&%s;if(own)return own;" % (OWN % ("t.theme", "t.title")), s); n += k
    # My tables
    s, k = re.subn(r"""<img src="https://images\.unsplash\.com/photo-'\+p\+'(\?[^'"]*)" """,
                   lambda m: """<img src="'+(%s||'https://images.unsplash.com/photo-'+p+'%s')+'" """ % (OWN % ("t.theme", "t.title"), m.group(1)), s); n += k
    # one table's page
    s, k = re.subn(r'TD_IMG=\{open:("[^"]+")', lambda m: "TD_IMG={open:%s||%s" % (OWN % ('"Philosophy"', '"Is free will an illusion?"'), m.group(1)), s); n += k
    # home page cards
    s, k = re.subn(r"""\(LNP\[r\[3\]\]\?('https://images\.unsplash\.com/photo-'\+LNP\[r\[3\]\]\+'[^']*'):LFPIC\[pi\]\)""",
                   lambda m: "(%s||(LNP[r[3]]?%s:LFPIC[pi]))" % (OWN % ("cur", "r[3]"), m.group(1)), s); n += k
    if not n:
        print("NOTHING FOUND", name); continue
    s = s.replace("<script", TAG + "\n<script", 1)
    f.write_text(s, encoding="utf-8")
    print("patched", n, name)
