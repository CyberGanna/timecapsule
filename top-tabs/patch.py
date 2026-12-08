#!/usr/bin/env python3
"""Back-to-top arrow goes to the tab row, not the top of the page.

Ask (2026-12-07): on the saved conversation page the round arrow (bottom right) "should take me
to the top of transcript and table notes tabs, not top of the page".
Now the arrow scrolls so the tab row (Transcript, Table notes, My notes) sits just under the
header, with the start of whichever tab is open below it. It shows once the tab row is about a
screen above the view (before: 1.5 screens from the page top). Label "Back to top" becomes
"Back to the start" in EN/IT/ES/EL. The Chapters/People line is below the tabs after the jump,
so it never covers them.

Usage: python3 top-tabs/patch.py library/timecapsule-library.html
Run after the other library patches (conv-calm/, tx-noav/, transcript-size/, tx-aa/, sum5/),
before fouc/. Idempotent.
"""
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "library/timecapsule-library.html"
s = open(P, encoding="utf-8").read()

def rep(old, new):
    global s
    if old in s and new not in s:
        s = s.replace(old, new)
    assert new in s, "not found: " + old[:60]

# 1. Click: scroll to the tab row.
rep('$("cTop").onclick=function(){scrollTo({top:0,behavior:"smooth"})}',
    '$("cTop").onclick=function(){var v=document.querySelector("#vrec .vtabs");'
    'scrollTo({top:v?Math.max(0,v.getBoundingClientRect().top+scrollY-hdr()-12):0,behavior:"smooth"})}')
# 2. Show once the tab row is a screen above the view; truthful label.
rep('t.classList.toggle("show",on&&scrollY>innerHeight*1.5);t.setAttribute("aria-label",TT("Back to top"));t.title=TT("Back to top")',
    'var vt=document.querySelector("#vrec .vtabs");t.classList.toggle("show",on&&(vt?vt.getBoundingClientRect().top<hdr()-innerHeight:scrollY>innerHeight*1.5));'
    't.setAttribute("aria-label",TT("Back to the start"));t.title=TT("Back to the start")')
# 3. Translations.
rep('"Back to top":["Torna su","Volver arriba","Επιστροφή στην αρχή"]',
    '"Back to top":["Torna su","Volver arriba","Επιστροφή στην αρχή"],"Back to the start":["Torna all\'inizio","Volver al inicio","Πίσω στην αρχή"]')

open(P, "w", encoding="utf-8").write(s)
print("top-tabs: ok", P)
