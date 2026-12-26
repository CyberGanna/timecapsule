"""Profile (bug review 2026-12-14, item 9): upcoming dates are always in the future, and the live table
shows the same chairs as the Tables page (7 of 8).
"Stoics at the kitchen table" and the "Hosts ..." lines in Following used fixed November dates that had passed.
Idempotent, marker "tc-bugdates". Re-run after rebuilding Profile v2, before fouc/.
  python3 bug-review/patch_profile.py
"""
import os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'profile', 'timecapsule-profile-v2.html')
t = open(P, encoding='utf-8').read()
def sub(t, old, new, n=1):
    assert t.count(old) == n, (t.count(old), old[:90])
    return t.replace(old, new)
if 'tc-bugdates' in t: print('profile: already patched')
else:
    fn = ('/*tc-bugdates*/function tcNext(wd,min){var W=["Sun","Mon","Tue","Wed","Thu","Fri","Sat"],M=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"],d=new Date();'
          'd.setDate(d.getDate()+(min||2));while(d.getDay()!==wd)d.setDate(d.getDate()+1);return W[wd]+" "+d.getDate()+" "+M[d.getMonth()]}\n')
    old = 'var CUR=[["Is free will an illusion?","Live now · 5 of 6 chairs",["Philosophy"],"live",1],["Stoics at the kitchen table","Thu 5 Nov · 19:00 · 3 of 6 chairs"'
    new = 'var CUR=[["Is free will an illusion?","Live now · 7 of 8 chairs",["Philosophy"],"live",1],["Stoics at the kitchen table",tcNext(4)+" · 19:00 · 3 of 6 chairs"'
    i = t.index(old); j = t.rfind('(function(){', 0, i)
    t = t[:j] + fn + t[j:]
    t = sub(t, old, new)
    tail = ('<script id="tc-bugdates">(function(){function go(){if(typeof tcNext!=="function")return;document.querySelectorAll(".fwnext").forEach(function(e){'
            'e.textContent=e.textContent.replace("Thu 5 Nov",tcNext(4)).replace("Sat 7 Nov",tcNext(6))})}'
            'if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go()})();</script>')
    b = t.rindex('</body>'); t = t[:b] + tail + t[b:]
    open(P, 'w', encoding='utf-8').write(t); print('profile: dates follow today; live table 7 of 8 chairs')
