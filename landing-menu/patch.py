#!/usr/bin/env python3
"""Home page menu: What it is, How it works, Tables (Gabriele 2027-01-01 9:39 PM: "Go deeper here is a bit much.
People that come on the home page and click go deeper they scroll all the way down to a lot of text to read";
he proposed a link to the first section under the world, then How it works; 9:43 PM "try what it is").
"Go deeper" leaves the menu; its section stays at the foot of the page. The new link goes to #what, the first
section under the globe.
9:50 PM he asked whether Join under How it works should go to the centre; Claude advised to keep it at the right,
as the step after Return, and bring it closer to the three columns; he saw the picture and said "merge".
Desktop only: 18px above the button (was 44px); the single column of phones keeps 44px.
Idempotent. Run after landing-123/patch.py (which names the link "Go deeper"), before lang-dormant/ and fouc/,
then landing-share/build.py."""
import os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OLD = '<a href="#how">How it works</a><a href="#deeper">Go deeper</a>'
NEW = '<a href="#what">What it is</a><a href="#how">How it works</a>'
for f in ("landing/timecapsule-landing.html", "landing/timecapsule-landing-artifact.html"):
    p = os.path.join(ROOT, f)
    s = open(p, encoding="utf-8").read()
    if NEW in s and OLD not in s:
        print(f, "already done"); continue
    assert s.count(OLD) == 1, f + ": menu not found"
    assert 'id="what"' in s, f + ": no #what section"
    open(p, "w", encoding="utf-8").write(s.replace(OLD, NEW))
    print(f, "ok")

J0 = ".lp .lp-123 .lp-joinrow{margin-top:44px;justify-content:flex-end"
J1 = ".lp .lp-123 .lp-joinrow{margin-top:18px;justify-content:flex-end"
for f in ("landing-123/style.css", "landing/timecapsule-landing.html", "landing/timecapsule-landing-artifact.html"):
    p = os.path.join(ROOT, f)
    s = open(p, encoding="utf-8").read()
    if J1 in s and J0 not in s:
        print(f, "join already done"); continue
    assert s.count(J0) == 1, f + ": join row not found"
    open(p, "w", encoding="utf-8").write(s.replace(J0, J1))
    print(f, "join ok")
