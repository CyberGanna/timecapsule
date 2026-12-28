#!/usr/bin/env python3
"""Builds app/join.html, the REAL sign-up page, from the sign-up page of the mock-up.

The screens, wording and look of sign-up are decided on the mock-up page
(onboarding/timecapsule-onboarding.html and its patches). The real page is that
same page with one more script, app/join.js, which sends the answers to the
real service (/api/app/, see server/account.js) instead of keeping them in the
browser, and shows real tables at the end.

Run it again after the mock-up sign-up page is rebuilt or patched:
    python3 app/build.py
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT / "onboarding" / "timecapsule-onboarding.html").read_text(encoding="utf-8")

def once(s, old, new, what):
    if s.count(old) != 1:
        sys.exit(f"app/build.py: expected exactly one {what!r} in the sign-up page, found {s.count(old)}")
    return s.replace(old, new)

s = src
s = re.sub(r"<title>.*?</title>", "<title>Join SitDownSociety</title>", s, count=1, flags=re.S)
s = once(s, '<script src="../places/places.js"></script>', '<script src="/places/places.js"></script>', "city search script")
# the book and film lists are not part of the real sign-up
s = once(s, '<script src="../titles/titles.js"></script>', "", "titles script")
s = once(s, 'href="../landing/timecapsule-landing.html"', 'href="/app/"', "logo link")

# topics: five at sign-up; a member who comes back to edit their profile may keep up to eight (app/join.js sets SDS_TOPICS_MAX)
s = once(s, "else if(S.topics.length<5)S.topics.push(t)", "else if(S.topics.length<(window.SDS_TOPICS_MAX||5))S.topics.push(t)", "topics limit")
s = once(s, "vTopics=()=>{const full=S.topics.length>=5;", "vTopics=()=>{const full=S.topics.length>=(window.SDS_TOPICS_MAX||5);", "topics full")
s = once(s, "Pick up to five. We'll show you tables about them first.", "Pick up to ${window.SDS_TOPICS_MAX===8?'eight':'five'}. We'll show you tables about them first.", "topics lead")

HEAD = """<meta name="robots" content="noindex">
<style id="real-css">
/* the real page: no prototype tools, and nothing shows until we know who is here */
.hright,.tcmail .pr{display:none!important}
html.real-wait #flow,html.real-wait #uniBox{visibility:hidden}
.auth .mail .cmsg{color:var(--text)}
.tb .more .tcmail{margin:0}
.rnone{margin:-6px 0 0;font-size:16px;font-weight:300;line-height:1.55;color:var(--soft)}
</style>
<script>document.documentElement.classList.add("real-wait")</script>
"""
s = once(s, "<title>Join SitDownSociety</title>", "<title>Join SitDownSociety</title>\n" + HEAD, "title")
s = s.rstrip() + '\n<script src="/app/tables.js"></script>\n<script src="/app/join.js"></script>\n'

(ROOT / "app" / "join.html").write_text(s, encoding="utf-8")
print("app/join.html", len(s), "bytes")
