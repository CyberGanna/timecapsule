#!/usr/bin/env python3
"""My conversations cards: only what can be tapped looks tappable.
The whole card opens the conversation; "New round" is the one separate link.
"Video" loses its pill outline (it is a label, not a button) and "You host"
goes neutral (gold belongs to TimeCoins). Idempotent. Run before fouc/."""
import re,sys
FILES=["help/live-pages/myconversations.html"]
CSS='''<style id="tc-clearcards">
.mu .card .vid{border:0!important;padding:0!important;border-radius:0!important;background:none!important;color:#A9B0D6!important;font-size:12.5px}
.mu .card .vid svg{opacity:.8}
.mu .cf .host{color:#C9CFF0!important;font-weight:500!important}
.mu .cf .nr:after{content:"\\2192";display:inline-block;margin-left:6px;transition:transform .15s}
.mu .cf .nr:hover:after{transform:translateX(3px)}
@media (prefers-reduced-motion:reduce){.mu .cf .nr:after{transition:none}}
</style>'''
for f in FILES:
    s=open(f,encoding="utf-8").read()
    s=re.sub(r'<style id="tc-clearcards">.*?</style>','',s,flags=re.S)
    i=s.rindex("</body>")
    new=s[:i]+CSS+s[i:]
    open(f,"w",encoding="utf-8").write(new); print("patched",f)
