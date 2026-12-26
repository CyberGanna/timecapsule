#!/usr/bin/env python3
"""Live Table: every question put to the table stays in Chat for everyone (Karim 2026-12-08: "don't see them in host view").
When a question is asked (host asks one from a guest, or anyone asks the table), a gold "Asked the table" card is added to Chat.
Usage: python3 preserve-vote/patch_asked.py [html...]. Idempotent."""
import re, sys, json
OLD = 'S.msgs.map(m=>`<div class="bub${m.to==="all"?"":" priv"}">'
NEW = 'S.msgs.map(m=>m.q?`<div class="bub qasked"><small>${tqa("Asked the table")} · ${m.at}</small>${m.t.replace(/</g,"&lt;")}<span class="qfrom">${tqa("Question from")} ${m.q}</span></div>`:`<div class="bub${m.to==="all"?"":" priv"}">'
CSS = ('<style id="tc-asked">.bub.qasked{margin-left:0!important;margin-right:0!important;max-width:none!important;align-self:stretch;box-sizing:border-box;width:auto!important;border:1px solid rgba(244,196,90,.4);background:rgba(244,196,90,.08)}'
       '.bub.qasked small{color:#F4C45A}.bub.qasked .qfrom{display:block;margin-top:4px;font-size:12px;color:var(--soft)}</style>')
JS = """<script id="tc-asked-js">(function(){
window.tqa=window.tqa||function(x){return window.TCI18N&&TCI18N.t?TCI18N.t(x):x};
function wrap(){if(typeof window.showBanner!=="function"||window.showBanner.q)return;var o=window.showBanner;
 var w=function(from,t){try{S.msgs.push({to:"all",t:String(t),at:stamp(),q:from});renderMsgs();document.querySelector("#msgs .empty")&&document.querySelector("#msgs .empty").remove()}catch(e){}return o.apply(this,arguments)};
 w.q=1;window.showBanner=w}
wrap();setTimeout(wrap,500);})();</script>"""
D = {"Asked the table": ["Chiesta al tavolo", "Preguntada a la mesa"], "Question from": ["Domanda di", "Pregunta de"]}
for P in (sys.argv[1:] or ["live-table/timecapsule-live-table.html", "live-table/timecapsule-live-table-real.html"]):
    s = open(P, encoding="utf-8").read()
    if OLD in s: s = s.replace(OLD, NEW)
    elif NEW not in s: print("renderMsgs not found in", P)
    s = re.sub(r'<style id="tc-asked">.*?</style>', "", s, flags=re.S)
    s = re.sub(r'<script id="tc-asked-js">.*?</script>', "", s, flags=re.S)
    i = s.rfind("</body>"); s = s[:i] + CSS + JS + s[i:]
    k = "window.TCI18N_DICT={"
    for e, v in D.items():
        key = json.dumps(e) + ":"
        if key not in s: s = s.replace(k, k + key + json.dumps(v, ensure_ascii=False) + ",", 1)
    open(P, "w", encoding="utf-8").write(s); print("asked:", P)
