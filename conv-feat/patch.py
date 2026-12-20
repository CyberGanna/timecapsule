#!/usr/bin/env python3
"""Conversations page, the big featured card (Gabriele, 2026-12-20: "rounds like
that look like pages to scroll" and "In the big conversation card show all
avatars"):
- no round dots (they read as page dots); the rounds are plain words in the
  line under the faces: "Host Mia · 6 people · 3 rounds";
- every person at the table is shown as a face (40px), host first, side by
  side and almost touching (4px gap, no overlap, as on the World globe); people
  without a name in the data show as a grey silhouette, as Anonymous does on
  the conversation page (the small cards show no faces at all).
Uses words already in the dictionaries. Idempotent, marker tc-convfeat.
Run after conv-faces/ and conv-count/, before lang-dormant/ and fouc/.
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REL = "help/live-pages/discussions.html"
MARK = "/*tc-convfeat*/"
OLD = """+rounds(d)+'<div class="cf" style="border:0;padding:0">'+stack(d)+'<span class="who"><span>Hosted by</span> <b data-noi18n>'+esc(d.host)+'</b> · '+d.people+' <span>people</span></span></div>"""
NEW = ("""+'<div class="cf fcf" style="border:0;padding:0">'+""" + MARK +
       """'<span class="fc" aria-hidden="true">'+d.names.map((n,i)=>'<span class="'+(i?"":"h")+'" style="z-index:'+(20-i)+'">'+av(n)+'</span>').join("")+Array(Math.max(0,(d.people||0)-d.names.length)).fill('<span class="an" title="Anonymous"><svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" fill="#2B3260"/><circle cx="32" cy="25" r="11" fill="#535C92"/><path d="M10 66c0-17 10-24 22-24s22 7 22 24z" fill="#535C92"/></svg></span>').join("")+'</span>'"""
       """+'<span class="who"><span>Host</span> <b data-noi18n>'+esc(d.host)+'</b> · '+Math.max(d.people||0,d.names.length)+' <span>people</span>'"""
       """+(d.rounds>1?' · '+d.rounds+' <span>rounds</span>':'')+'</span></div>""")
CSS = """<style id="tc-convfeat">
html .feat .cf.fcf{display:flex;flex-wrap:wrap;align-items:center;gap:14px;margin:22px 0}
html .feat .cf.fcf .fc{display:flex!important;flex-wrap:wrap;gap:4px;flex:0 0 100%}
html .feat .cf.fcf .who{flex:0 0 100%;margin:0;order:-1}
html .feat .cf.fcf .fc>span,html .feat .cf.fcf .fc>span:first-child{display:block!important;width:40px;height:40px;border:0;margin-left:0!important;flex:none;box-sizing:border-box}
html .feat .cf.fcf .fc>span svg{width:100%;height:100%;display:block}
@media(max-width:640px){html .feat .cf.fcf .fc>span,html .feat .cf.fcf .fc>span:first-child{width:36px;height:36px}}
</style>
"""
p = os.path.join(ROOT, REL)
s = open(p, encoding="utf8").read()
if MARK in s:
    print("already done:", REL)
else:
    i = s.find("function feat(d){")
    j = s.find("</a>'}", i)
    if i < 0 or j < 0 or OLD not in s[i:j]:
        raise SystemExit("feat() parts not found")
    out = s[:i] + s[i:j].replace(OLD, NEW, 1) + s[j:]
    k = out.find('<header id="tch"')
    if k < 0:
        raise SystemExit("no place for styles")
    out = out[:k] + CSS + out[k:]
    open(p, "w", encoding="utf8").write(out)
    print("patched:", REL)
