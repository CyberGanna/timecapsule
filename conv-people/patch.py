#!/usr/bin/env python3
"""Saved conversation page: the people at the table are shown one by one,
each with a face circle and a name (host marked), instead of a small
overlapping stack. They are the contributors of the conversation.

Idempotent, marker "tc-convpeople". Run after the other library page patches
(appear-line/, after-transcript/ ...), before fouc/.
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["library/timecapsule-library.html"]
CSS = """<style id="tc-convpeople">
.people{display:block!important}
.people .plist{display:flex!important;flex-wrap:wrap;gap:12px 24px;margin:0 0 12px}
.people .plist .pp{display:inline-flex;align-items:center;gap:10px;margin:0!important;width:auto!important;height:auto!important;border:0!important;background:none!important;border-radius:0!important;font-size:14.5px;color:inherit;box-shadow:none!important}
.people .plist .pp i{flex:none;width:36px;height:36px;border-radius:50%;background:var(--a);display:grid;place-items:center;font-style:normal;font-weight:600;font-size:14px;color:#fff}
.people .plist .pp b{font-weight:500}
.people .plist .pp em{font-style:normal;font-size:12px;opacity:.65;margin-left:-3px}
@media(max-width:640px){.people .plist{gap:10px 18px}.people .plist .pp i{width:32px;height:32px;font-size:13px}}
</style>
"""
A1 = '<div class="people"><span class="stack" id="rStack"></span>'
B1 = CSS + '<div class="people"><span class="plist" id="rStack"></span>'
A2 = """$("rStack").innerHTML=names.slice(0,6).map(function(x){return '<span style="--a:'+(AC[x]||"#7C5CFF")+'" title="'+esc(x)+'">'+x[0]+'</span>'}).join("");"""
B2 = """/*tc-convpeople*/$("rStack").innerHTML=names.map(function(x){return '<span class="pp" style="--a:'+(AC[x]||"#7C5CFF")+'"><i aria-hidden="true" data-noi18n>'+esc(x[0])+'</i><b data-noi18n>'+esc(x)+'</b>'+(x==(r.host||"Gregory")?'<em>Host</em>':'')+'</span>'}).join("");"""
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if "tc-convpeople" in s:
        continue
    for a, b in ((A1, B1), (A2, B2)):
        assert s.count(a) == 1, (rel, a[:40], s.count(a))
        s = s.replace(a, b)
    open(p, "w", encoding="utf8").write(s)
    print("patched", rel)
