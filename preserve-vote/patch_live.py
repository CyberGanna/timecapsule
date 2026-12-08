#!/usr/bin/env python3
"""Live Table without live transcription (Karim 2026-12-08): no Transcript tab, the panel opens on Chat.
Video recording stays. Usage: python3 preserve-vote/patch_live.py live-table/timecapsule-live-table.html (before fouc/). Idempotent."""
import re, sys
P = sys.argv[1] if len(sys.argv) > 1 else "live-table/timecapsule-live-table.html"
s = open(P, encoding="utf-8").read()
s = re.sub(r'<style id="tc-pv-live">.*?</style>', "", s, flags=re.S)
s = re.sub(r'<script id="tc-pv-live-js">.*?</script>', "", s, flags=re.S)
add = ('<style id="tc-pv-live">.tabs [data-tab=tr],#p-tr{display:none!important}</style>'
       '<script id="tc-pv-live-js">(function(){function go(){var t=document.querySelector(\'.tabs [data-tab=msg]\');'
       'var a=document.querySelector(\'.tabs [data-tab=tr]\');if(t&&a&&a.getAttribute("aria-selected")==="true")t.click()}'
       'if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",function(){setTimeout(go,60)});else setTimeout(go,60);setTimeout(go,800)})();</script>')
i = s.rfind("</body>")
s = s[:i] + add + s[i:]
open(P, "w", encoding="utf-8").write(s)
print("preserve-vote live: patched", P)
