#!/usr/bin/env python3
"""Saved conversation, host view: when people are asking for a chair, the
requests in the Rounds box are shown straight away (no "See who" tap needed).
The host can still fold them. Run after next-card/, before fouc/. Idempotent."""
import re
FILES=["library/timecapsule-library.html"]
JS='''<script id="tc-roundsopen">(function(){
var done="";
function go(){var c=document.getElementById("nxCard"),f=document.getElementById("nxSH"),b=document.getElementById("nxSee");
if(!c||!f||!b||!c.classList.contains("nxhost")||!b.offsetWidth)return;
var k=location.hash;if(done===k)return;
if(f.classList.contains("nxfold")&&f.querySelectorAll("#reqs li").length){done=k;b.click()}else done=k}
function later(){setTimeout(go,300);setTimeout(go,1200)}
later();addEventListener("hashchange",later);addEventListener("load",later);
})();</script>'''
for f in FILES:
    s=open(f,encoding="utf-8").read()
    s=re.sub(r'<script id="tc-roundsopen">.*?</script>','',s,flags=re.S)
    i=s.rindex("</body>")
    new=s[:i]+JS+s[i:]
    open(f,"w",encoding="utf-8").write(new); print("patched",f)
