#!/usr/bin/env python3
"""Prototype Live Table, desktop with the side panel closed: the video grid keeps the same (big) size as with the chat open, centred (Karim 2026-12-08). Usage: python3 preserve-vote/patch_fit.py [html]. Idempotent."""
import re, sys
FIT = "calc((100dvh - var(--fitoff,270px)) * 2 + 36px)"
CSS = ('<style id="tc-fit">@media (min-width:981px){'
       
       'html:not(.real) .stage{width:100%;margin:0 auto}'
       'html:not(.real) body.pnl-off .stage{width:min(calc(100% - 380px),1012px)}'
       'html:not(.real) body.pnl-off .stagewrap{justify-content:center}'
       '}</style>')
for P in (sys.argv[1:] or ["live-table/timecapsule-live-table.html"]):
    s = open(P, encoding="utf-8").read()
    s = re.sub(r'<style id="tc-fit">.*?</style>', "", s, flags=re.S)
    i = s.rfind("</body>"); s = s[:i] + CSS + s[i:]
    open(P, "w", encoding="utf-8").write(s); print("fit:", P)
