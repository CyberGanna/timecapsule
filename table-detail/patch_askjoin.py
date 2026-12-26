#!/usr/bin/env python3
"""A link with "ask=join" opens the live table's page with the join step (camera check) already open.
Used by "Join table" on the last sign-up screen, so nobody has to press Join twice (Gabriele 2026-12-24).
Idempotent. Run after the other table page patches, before fouc/."""
import os, re
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "timecapsule-table.html")
JS = '''<script id="tc-askjoin">(function(){if(!/[#&]ask=join\\b/.test(location.hash))return;
 try{history.replaceState(null,"",location.hash.replace(/&?ask=join\\b/,""))}catch(e){}
 function go(){if(isLive())openJoin()}
 if(document.readyState==="complete")go();else addEventListener("load",go)})();</script>
'''
s = open(P, encoding="utf8").read()
n = re.sub(r'<script id="tc-askjoin">.*?</script>\n', "", s, flags=re.S)
i = n.rindex("</body>")
n = n[:i] + JS + n[i:]
if n != s: open(P, "w", encoding="utf8").write(n); print("patched", P)
