# Tables page: "Listen in" on live tables (Gabriele 2026-11-29, proposal, not approved yet).
# Live rows and live cards get a quiet outlined "Listen in" (speaker icon) next to the teal
# "Join table". When a live table is full, "Join table" is gone and "Listen in" becomes the
# teal button. Upcoming tables don't get it. No listener count. Links to the Live Table as a
# listener (live-table/timecapsule-live-table.html#listen).
# List view (2026-11-29, Gabriele): on desktop the outlined button reads "Listen in"; up to 900px it is the speaker icon only (label/tooltip
# "Listen in"), just before Join; on phones the chairs line sits below the avatars.
# A full table shows a teal speaker + "Listen in" in place of Join. "Go back in" rows unchanged.
# Re-run after rebuilding help/live-pages/agenda.html (before pills-scroll/patch.py). Idempotent.
import pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
f = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "help/live-pages/agenda.html"
s = f.read_text()

HP = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="5" height="7" rx="2"/><rect x="16" y="14" width="5" height="7" rx="2"/></svg>'
LINK = '../../live-table/timecapsule-live-table.html#listen'
def lsn(cls): return f'<a class="jbtn {cls}" href="{LINK}" target="_top" aria-label="Listen in" title="Listen in">{HP}<span>Listen in</span></a>'

# list view (evRow)
old = '''l2>0?`<button class="jbtn go" data-id="${t.id}">Join<span class="lg"> table</span></button>`:`<button class="jbtn ghost" data-id="${t.id}">Listen in</button>`}</article>`'''
new = '''l2>0?`<span class="lsw">''' + lsn("ghost lsn") + '''<button class="jbtn go" data-id="${t.id}">Join<span class="lg"> table</span></button></span>`:`<span class="lsw">''' + lsn("lsn solo") + '''</span>`}</article>`'''
# card view (liveCard)
old2 = '''left>0?`<button class="jbtn" data-id="${t.id}">Join table</button>`:`<button class="jbtn ghost" data-id="${t.id}">Listen in</button>`;\n  }'''
new2 = '''left>0?`<span class="lsw">''' + lsn("ghost lsn") + '''<button class="jbtn" data-id="${t.id}">Join table</button></span>`:`<span class="lsw">''' + lsn("lsn solo") + '''</span>`;\n  }'''
if 'class="lsw"' not in s:
    assert s.count(old) == 1 and s.count(old2) == 1, "anchors not found"
    s = s.replace(old, new).replace(old2, new2)

CSS = '''<style id="tc-listen-row">
a.jbtn.lsn{display:inline-flex;align-items:center;justify-content:center;gap:7px;box-sizing:border-box;text-decoration:none}
a.jbtn.lsn svg{width:16px;height:16px;flex:none;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
a.jbtn.lsn.ghost{color:var(--fg)}
.lsw{display:flex;align-items:center;gap:10px}
@media(min-width:901px){.ev{grid-template-columns:110px minmax(0,1fr) 210px 290px}}
.ev .lsw{justify-self:end}
.ev a.jbtn.lsn.solo:not(.on),a.jbtn.lsn.solo{background:var(--lamp)!important;border:0!important;color:var(--lamp-ink)!important}
.ev a.jbtn.lsn.solo:hover{filter:brightness(1.06)}
@media(max-width:900px){.ev .lsw{grid-area:b}}
@media(max-width:640px){.ev .chairs{flex-direction:column!important;align-items:flex-start!important;gap:6px!important}.ev .lsw{gap:8px}}
@media(max-width:900px){.ev a.jbtn.lsn.ghost{aspect-ratio:1;width:auto;padding:0!important;gap:0}.ev a.jbtn.lsn.ghost span{display:none}
.ev a.jbtn.lsn.ghost svg{width:19px!important;height:19px!important}}
 .ev a.jbtn.lsn.ghost{height:34px;padding:0 12px;font-size:13px;gap:6px}.ev a.jbtn.lsn.ghost svg{width:14px;height:14px}}
main .live .tbl.cc .cc-foot .lsw{width:100%;gap:8px}
main .live .tbl.cc .cc-foot .lsw .jbtn{flex:1 1 0;min-width:0}
main .live .tbl.cc .cc-foot .lsw a.jbtn.lsn.ghost{flex:1 1 0;padding:0 12px!important;background:transparent!important;box-shadow:inset 0 0 0 1px var(--line)!important;border:0!important}
</style>
'''
import re
s = re.sub(r'<style id="tc-listen-row">.*?</style>\n', '', s, flags=re.S)
if True:
    i = s.rindex('</body>'); s = s[:i] + CSS + s[i:]
f.write_text(s)
print("listen-row patched", f)
