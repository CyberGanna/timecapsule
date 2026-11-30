#!/usr/bin/env python3
"""Landing "Find a table": cards instead of list rows (Gabriele 2026-11-30). Idempotent.
Applies to landing/body.html and both built landing pages."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["landing/body.html", "landing/timecapsule-landing.html", "landing/timecapsule-landing-artifact.html"]
MARK = "/*tc-lfcards*/"
CSS = MARK + """
#lfList.lf-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.lf-card{display:flex;flex-direction:column;gap:12px;padding:18px 18px 16px;border:1px solid var(--line);border-radius:16px;background:linear-gradient(160deg,color-mix(in srgb,var(--c) 14%,transparent),rgba(238,241,255,.03) 55%);min-width:0}
.lf-card .lf-ctop{display:flex;align-items:center;justify-content:space-between;gap:10px}
.lf-card .lf-when{display:flex;align-items:baseline;gap:8px;font-size:13px}
.lf-card .lf-when b{font-weight:600;font-size:15px;color:var(--fg);font-variant-numeric:tabular-nums}
.lf-card .lf-when span{color:var(--gold)}
.lf-card .lf-when.lv b{color:var(--live);display:inline-flex;align-items:center;gap:7px}
.lf-card .lf-when.lv b i{width:8px;height:8px;border-radius:50%;background:var(--live);animation:lfbl 1.2s ease-in-out infinite}
.lf-card .lf-when.lv span{color:var(--mute)}
.lf-card .lf-th{width:40px;height:40px;border-radius:12px}
.lf-card h4{font-weight:600;font-size:18px;line-height:1.3;margin:0;color:var(--fg);text-wrap:balance}
.lf-card .lf-meta{margin-top:-6px}
.lf-card .lf-cfoot{margin-top:auto;display:flex;align-items:flex-end;justify-content:space-between;gap:12px;padding-top:4px}
.lf-card .lf-chairs{gap:6px}
.lf-card .lf-btn{justify-self:auto}
@media (max-width:960px){#lfList.lf-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:620px){#lfList.lf-grid{grid-template-columns:minmax(0,1fr);gap:12px}.lf-card h4{font-size:17px}}
"""
ROW_RE = re.compile(r"function row\(r\)\{var c=C\[cur\],live=r\[0\]==='live';\n\s*return '<article class=\"lf-ev\".*?\+\(live\?'Join':'Save a chair'\)\+'</a></article>'\}", re.S)
NEW_ROW = """function row(r){var c=C[cur],live=r[0]==='live';
    return '<article class="lf-card" style="--c:'+c+'"><div class="lf-ctop"><div class="lf-when'+(live?' lv':'')+'">'+(live?'<b><i></i>LIVE</b><span>'+r[2]+'</span>':'<b data-noi18n>'+r[1]+'</b><span>'+r[2]+'</span>')+'</div>'+
      '<div class="lf-th" style="background:radial-gradient(circle at 35% 30%,'+c+','+c+'66 75%,#252B52)"><svg viewBox="0 0 24 24" aria-hidden="true">'+TI[cur]+'</svg></div></div>'+
      '<h4 data-noi18n>'+esc(r[3])+'</h4><div class="lf-meta"><span class="lf-topic"><i></i><span>'+cur+'</span></span> · <span>with</span> <b data-noi18n>'+r[4][0]+'</b></div>'+
      '<div class="lf-cfoot"><div class="lf-chairs"><span class="lf-fc">'+r[4].map(function(n){return '<span>'+av(n)+'</span>'}).join('')+'</span><span>'+r[5]+'</span></div>'+
      '<a class="lf-btn'+(live?'':' ghost')+'" href="'+AG+'" target="_top">'+(live?'Join':'Save a chair')+'</a></div></article>'}"""
OLD_RENDER = "list.innerHTML=(lv.length?'<p class=\"lf-grp\">Live now</p>'+lv.map(row).join(''):'')+(up.length?'<p class=\"lf-grp\">Coming up</p>'+up.map(row).join(''):'');"
NEW_RENDER = "list.className='lf-grid';list.innerHTML=lv.concat(up).map(row).join('');"
for rel in FILES:
    p = os.path.join(ROOT, rel); s = open(p, encoding="utf-8").read(); t = s
    t = ROW_RE.sub(lambda m: NEW_ROW, t, count=1)
    t = t.replace(OLD_RENDER, NEW_RENDER)
    if MARK not in t:
        i = t.index(".lf-res{margin-top:34px}")
        t = t[:i] + CSS + t[i:]
    if t != s:
        open(p, "w", encoding="utf-8").write(t); print("patched", rel)
    assert "lf-card" in t and NEW_RENDER in t, rel
