#!/usr/bin/env python3
"""Sign-up city search: the "use what I typed" row.
Gabriele 2026-12-10: the dashed "+" tile did not look like a call to action; it read as
"click to add something else". Now the row shows the typed text and a clear teal button.
Idempotent. Run after location/patch.py, before fouc/."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, "onboarding/timecapsule-onboarding.html")
s = open(p, encoding="utf8").read()
MARK = "tc-usebtn"
if MARK not in s:
    def rep(a, b):
        global s
        assert s.count(a) == 1, a[:60]
        s = s.replace(a, b)
    # Book and film rows stay as they were (Gabriele 2026-12-10: "change the book part like before").
    rep('<li><button type="button" data-cityadd="1"><span class="add">+</span><span class="t"><b>Use “${esc(S.q.trim())}”</b><small>Can’t find it? Type it your way</small></span></button></li>',
        '<li><button type="button" class="userow" data-cityadd="1"><span class="t"><b>“${esc(S.q.trim())}”</b><small>Not in the list? Use it as you typed it.</small></span><span class="usebtn">Use this city</span></button></li>')
    css = ('<style id="%s">\n'
           '.res .userow{display:flex;align-items:center;gap:14px;width:100%%}\n'
           '.res .userow .t{flex:1;min-width:0}\n'
           '.res .userow .t b{overflow-wrap:anywhere}\n'
           '.res .usebtn{flex:none;margin-left:auto;padding:9px 16px;border-radius:999px;background:#17C3C8;color:#0E1430;font-weight:600;font-size:14px;line-height:1.2;white-space:nowrap}\n'
           '.res .userow:hover .usebtn,.res .userow:focus-visible .usebtn{background:#3ED6DA}\n'
           '</style>\n') % MARK
    rep('<div class="app">', css + '<div class="app">')
    open(p, "w", encoding="utf8").write(s)
    print("patched")
