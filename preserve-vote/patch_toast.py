#!/usr/bin/env python3
"""Live Table: fewer and quieter confirmation pop-ups (Karim 2026-12-08: "hovering over the buttons, annoying").
- Pop-ups that only repeat what the screen already shows are dropped (hand up, mute/unmute, kept, deleted, sent, view switch).
- The rest appear at the top, under the header, never over the control bar.
Usage: python3 preserve-vote/patch_toast.py [html...] (prototype + real copy). Idempotent."""
import re, sys
CSS = '<style id="tc-toast2">.toast{top:84px!important;bottom:auto!important}</style>'
JS = r"""<script id="tc-toast2-js">(function(){
var DROP=["Your hand is up","Hand lowered","Now viewing as Gregory, the host","Now viewing as Gabriele, a guest","Kept. It stays with you after the table.","No longer kept","Note deleted","Everyone is muted. Tap the same button to unmute them all.","Everyone can speak again","Everyone is muted. Tap the same button to let everyone speak again.","Everyone can speak again. They unmute themselves when they want to talk.","Now listening, as a listener","You're listening.","Sent to everyone"];
var PRE=["Sent to ","You muted ",];var SUF=[" can speak again"];
function tx(x){try{return window.TCI18N&&TCI18N.t?TCI18N.t(x):x}catch(e){return x}}
function quiet(t){t=String(t||"");for(var i=0;i<DROP.length;i++)if(t===DROP[i]||t===tx(DROP[i]))return true;
 for(i=0;i<PRE.length;i++)if(t.indexOf(PRE[i])===0||t.indexOf(tx(PRE[i].trim()))===0)return true;
 for(i=0;i<SUF.length;i++)if(t.slice(-SUF[i].length)===SUF[i])return true;return false}
function wrap(){if(typeof window.toast!=="function"||window.toast.q)return;var o=window.toast;var w=function(t){if(quiet(t))return;return o.apply(this,arguments)};w.q=1;window.toast=w}
wrap();document.addEventListener("DOMContentLoaded",wrap);setTimeout(wrap,500);
})();</script>"""
for P in (sys.argv[1:] or ["live-table/timecapsule-live-table.html", "live-table/timecapsule-live-table-real.html"]):
    s = open(P, encoding="utf-8").read()
    s = re.sub(r'<style id="tc-toast2">.*?</style>', "", s, flags=re.S)
    s = re.sub(r'<script id="tc-toast2-js">.*?</script>', "", s, flags=re.S)
    i = s.rfind("</body>"); s = s[:i] + CSS + JS + s[i:]
    open(P, "w", encoding="utf-8").write(s); print("toast2:", P)
