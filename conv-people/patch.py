#!/usr/bin/env python3
"""Saved conversation page: the people at the table are shown one by one,
each as its own circle side by side (no overlap); the name shows on hover,
tap or keyboard focus (host marked in the name bubble). They are the contributors of the conversation.

Idempotent, marker "tc-convpeople". Run after the other library page patches
(appear-line/, after-transcript/ ...), before fouc/.
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["library/timecapsule-library.html"]
CSS = """<style id="tc-convpeople">
.people{display:flex!important;align-items:center;flex-wrap:wrap;gap:10px 16px}
.people .plist{display:flex!important;flex-wrap:wrap;gap:8px;margin:0}
.people .plist .pp{position:relative;flex:none;display:grid!important;place-items:center;width:36px!important;height:36px!important;margin:0!important;border:0!important;border-radius:50%!important;background:var(--a)!important;box-shadow:none!important;font-weight:600;font-size:14px;color:#fff;cursor:default;outline:none}
.people .plist .pp:focus-visible{box-shadow:0 0 0 2px #1B2144,0 0 0 4px #17C3C8!important}
.people .plist .pp::after{content:attr(data-n);position:absolute;left:50%;bottom:calc(100% + 8px);transform:translateX(-50%) translateY(3px);padding:6px 10px;border-radius:8px;background:#0E1330;color:#EEF1FF;font-weight:500;font-size:13px;line-height:1.2;white-space:nowrap;box-shadow:0 8px 20px rgba(4,6,20,.5);opacity:0;pointer-events:none;transition:opacity .12s,transform .12s;z-index:20}
.people .plist .pp:hover::after,.people .plist .pp:focus::after{opacity:1;transform:translateX(-50%)}
.people .plist .pp:first-child::after{left:0;transform:translateY(3px)}
.people .plist .pp:first-child:hover::after,.people .plist .pp:first-child:focus::after{transform:none}
@media(max-width:640px){
.people .plist .pp::after{max-width:62vw;overflow:hidden;text-overflow:ellipsis}
.people .plist .pp:nth-child(-n+4)::after{left:0;transform:translateY(3px)}
.people .plist .pp:nth-child(n+5)::after{left:auto;right:0;transform:translateY(3px)}
.people .plist .pp:hover::after,.people .plist .pp:focus::after{transform:none}
}
</style>
"""
A1 = '<div class="people"><span class="stack" id="rStack"></span>'
B1 = CSS + '<div class="people"><span class="plist" id="rStack"></span>'
A2 = """$("rStack").innerHTML=names.slice(0,6).map(function(x){return '<span style="--a:'+(AC[x]||"#7C5CFF")+'" title="'+esc(x)+'">'+x[0]+'</span>'}).join("");"""
B2 = """/*tc-convpeople*/$("rStack").innerHTML=names.map(function(x){var h=x==(r.host||"Gregory"),t=x+(h?" \u00b7 "+(window.TCI18N&&TCI18N.t?TCI18N.t("Host"):"Host"):"");return '<span class="pp" tabindex="0" role="img" style="--a:'+(AC[x]||"#7C5CFF")+'" data-n="'+esc(t)+'" aria-label="'+esc(t)+'" data-noi18n>'+esc(x[0])+'</span>'}).join("");"""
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
