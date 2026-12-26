"""Saved conversation (library page): hide "More from <host>" when the host
views their own conversation. Guests and visitors keep it.
Idempotent; re-run after rebuilding the library page (before fouc/)."""
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "library/timecapsule-library.html"
ANCHOR = 'document.querySelectorAll(".r-host").forEach(function(e){e.hidden=S.role!="host"});'
ADD = 'var tcMH=document.getElementById("moreCard");if(tcMH)tcMH.hidden=S.role=="host";/*more-host*/'
s = open(P, encoding="utf-8").read()
if ADD not in s:
    assert s.count(ANCHOR) == 1, "anchor not found once"
    s = s.replace(ANCHOR, ANCHOR + ADD)
    open(P, "w", encoding="utf-8").write(s)
print("more-host: patched", P)
