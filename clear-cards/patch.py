#!/usr/bin/env python3
"""My conversations cards: only what can be tapped looks tappable.
The whole card opens the conversation; The one link says "Open" with an arrow (was "New round") and opens the full
conversation as host, where rounds and chair requests are; teal, as it does not host.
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
</style><script id="tc-clearcards-js">(function(){
/* the link says "Open" and opens the full conversation as host (rounds, chair requests, Plan round N) */
function fix(){document.querySelectorAll(".mu .card a.nr").forEach(function(a){var c=a.closest(".card"),l=c&&c.querySelector("a.lk");if(!l)return;var h=l.getAttribute("href");if(h.indexOf("as=")<0)h+="&as=host";if(a.getAttribute("href")!==h)a.setAttribute("href",h)})}
fix();new MutationObserver(fix).observe(document.body,{childList:true,subtree:true});
})();</script>'''
for f in FILES:
    s=open(f,encoding="utf-8").read()
    s=re.sub(r'<style id="tc-clearcards">.*?</style>','',s,flags=re.S)
    s=re.sub(r'<script id="tc-clearcards-js">.*?</script>','',s,flags=re.S)
    s=s.replace('target="_top">New round</a>','target="_top">Open</a>')
    i=s.rindex("</body>")
    new=s[:i]+CSS+s[i:]
    open(f,"w",encoding="utf-8").write(new); print("patched",f)
