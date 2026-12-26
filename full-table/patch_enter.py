"""Tables page, desktop and tablet: the card and the list row of a FULL live table get a second
button, "Enter as listener" (teal, opens the Live Table as a listener), next to "Listen in"
(outlined, plays in the floating player). Same pair as on the full table's own page.
Gabriele 2026-12-19: "In a full table I should be able to join as a listener from the card too."
Phones (640px and below) are unchanged: there the one link already says Enter as listener and
listening in place is the swipe.
Idempotent, marker "tc-fullenter". Run after full-table/patch.py, patch_page.py and live-cards/,
and after rebuilding help/live-pages/agenda.html; before fouc/.
  python3 full-table/patch_enter.py
"""
import os, re
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'help', 'live-pages', 'agenda.html')
s = open(A, encoding='utf-8').read()
if 'tc-fullenter' in s:
    print('agenda: already patched')
else:
    ENTER = ('<a class="jbtn tcent" href="../../live-table/timecapsule-live-table.html#listen${tcRoom(t)?"&"+tcRoom(t):""}" '
             'target="_top"><span>Enter as listener</span></a>')
    n = 0
    for m in reversed(list(re.finditer(r'<a class="jbtn lsn solo"', s))):
        e = s.index('</a>', m.start()) + 4
        assert s[e:e + 7] == '</span>', 'unexpected markup after the full-table Listen in'
        s = s[:e] + ENTER + s[e:]; n += 1
    assert n == 2, 'expected the card and the row template, found %d' % n
    CSS = ('<style id="tc-fullenter">'
           'a.jbtn.tcent{display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box;text-decoration:none;'
           'background:var(--lamp);color:var(--lamp-ink)}a.jbtn.tcent:hover{filter:brightness(1.06)}'
           '@media(max-width:640px){a.jbtn.tcent{display:none!important}}'
           '@media(min-width:641px){'
           '.ev a.jbtn.lsn.solo:not(.on):has(+ .tcent),a.jbtn.lsn.solo:has(+ .tcent){background:transparent!important;'
           'box-shadow:inset 0 0 0 1px var(--line)!important;color:var(--fg)!important}'
           '.ev a.jbtn.lsn.solo:has(+ .tcent):hover{filter:none}'
           # in a list row the pair looks like the other live rows: small grey Listen in, teal main button
           '.ev a.jbtn.lsn.solo:not(.on):has(+ .tcent){height:34px;padding:0 12px;font-size:13px;gap:6px;background:rgba(255,255,255,.07)!important;'
           'border:1px solid rgba(255,255,255,.1)!important;box-shadow:none!important}.ev a.jbtn.lsn.solo:has(+ .tcent) svg{width:14px;height:14px}'
           '.ev a.jbtn.tcent{background:var(--lamp)!important;border:0!important;color:var(--lamp-ink)!important}}'
           '@media(min-width:641px) and (max-width:900px){.ev a.jbtn.lsn.solo:not(.on):has(+ .tcent){aspect-ratio:1;width:auto;padding:0!important;gap:0}'
           '.ev a.jbtn.lsn.solo:has(+ .tcent) span{display:none}.ev a.jbtn.lsn.solo:has(+ .tcent) svg{width:19px!important;height:19px!important}}'
           '</style>')
    b = s.rindex('</body>')
    s = s[:b] + CSS + s[b:]
    open(A, 'w', encoding='utf-8').write(s); print('agenda: full live tables have Enter as listener')
