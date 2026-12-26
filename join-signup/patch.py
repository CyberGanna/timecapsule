#!/usr/bin/env python3
"""Joining from the home page goes through sign-up (Gabriele 2026-12-24, first finding of the sign-up audit).

Signed out, "Join table", "Save chair" and "Listen in" under "Find a table" on the home page opened the
signed-in Tables page: the visitor never signed up and the table they picked was forgotten. Now:

1. Home page: those buttons, and "Join on video" and the two buttons of the "Enjoying the table?" card of
   the globe, open sign-up (or sign-in) and remember the table and what the visitor wanted (pick.js, home.js).
2. Sign-up: the first screen names the table, the last button says "Join table" / "Save my chair" /
   "Listen in", and the visitor then arrives at the table's own page instead of "These tables are for you".
   A chair they asked to save is already saved there (onb.js).
3. Sign-in: "Go to the tables" opens the picked table too.

The pick lives in the browser tab only (sessionStorage "tc-pick"), for two hours, and is used once.
Sign-up comes first: a visitor cannot take a chair without an account.

Idempotent. Run after onboarding-2step/ (and the other home page patches); before lang-dormant/ and fouc/;
then landing-share/build.py.
"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
rd = lambda n: open(os.path.join(HERE, n), encoding="utf8").read()
def load(p): return open(os.path.join(ROOT, p), encoding="utf8").read()
def put(p, s): open(os.path.join(ROOT, p), "w", encoding="utf8").write(s); print("patched", p)
def rep(s, a, b, n=1):
    if b in s: return s
    assert s.count(a) == n, (s.count(a), a[:80])
    return s.replace(a, b)
def tail(s, tag, body):
    """one <script id=tag> just before </body> (or at the end)"""
    s = re.sub(r'<script id="%s">.*?</script>\n?' % tag, "", s, flags=re.S)
    i = s.rfind("</body>"); i = len(s) if i < 0 else i
    return s[:i] + '<script id="%s">' % tag + body.strip() + "</script>\n" + s[i:]
PICK = rd("pick.js")

# ---------------- home page ----------------
for P in ("landing/timecapsule-landing.html", "landing/timecapsule-home.html"):
    s = load(P)
    s = rep(s, "var AG='../help/live-pages/agenda.html';", "var AG='../help/live-pages/agenda.html',SU='../onboarding/timecapsule-onboarding.html';/*tc-joinsignup*/")
    old = "    var btn=live?'<a class=\"cc-gh\" href=\"'+AG+'\""
    new = ("    /*tc-joinsignup: what the table's own page needs to show this table after sign-up*/\n"
           "    var at=0;if(!live){var hm=r[1].split(':'),dt=new Date();dt.setHours(+hm[0],+hm[1],0,0);if(r[2]!=='Today'||dt<Date.now())dt.setDate(dt.getDate()+1);at=+dt}\n"
           "    var pick=JSON.stringify({id:900,title:r[3],theme:cur,host:r[4][0],country:'',seats:tot,people:r[4],talk:live&&r[4][1]||null,live:live?Math.max(1,mins):0,at:at,pic:LNP[r[3]]||null,'in':0}).replace(/&/g,'&amp;').replace(/\"/g,'&quot;');\n"
           "    var btn=live?'<a class=\"cc-gh\" href=\"'+SU+'\"")
    s = rep(s, old, new)
    s = s.replace("<a class=\"cc-go\" href=\"'+AG+'\"", "<a class=\"cc-go\" href=\"'+SU+'\"").replace("<a class=\"cc-sv\" href=\"'+AG+'\"", "<a class=\"cc-sv\" href=\"'+SU+'\"")
    s = rep(s, "return '<article class=\"lf-cc\" style=\"--c:'+c+'\">'", "return '<article class=\"lf-cc\" data-pick=\"'+pick+'\" style=\"--c:'+c+'\">'")
    s = rep(s, "function gateOpen(){lisStop();", "function gateOpen(){window.tcGateT=LIS.T;/*tc-joinsignup*/lisStop();")
    s = tail(s, "tc-joinsignup", PICK + rd("home.js"))
    put(P, s)

# ---------------- sign-up ----------------
P = "onboarding/timecapsule-onboarding.html"
s = load(P); assert "tc-2step-js" in s, "run onboarding-2step/patch.py first"
s = tail(s, "tc-joinsignup", PICK + rd("onb.js"))
put(P, s)

# ---------------- sign-in ----------------
P = "auth/timecapsule-signin.html"
s = load(P)
s = tail(s, "tc-joinsignup", PICK + '''/* "Go to the tables" opens the table picked on the home page */
document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href]"),p=tcPick.get();
 if(!a||!p||a.getAttribute("href").indexOf(AGENDA)!==0)return;e.preventDefault();tcPick.clear();window.top.location.href=tcPick.link(p)},true);''')
put(P, s)
