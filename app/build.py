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
import json, pathlib, re, sys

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

# ---- app/universe.html: the mock-up's My universe page, on the member's own books and films (app/universe.js) ----
s = (ROOT / "help" / "live-pages" / "myuniverse.html").read_text(encoding="utf-8")
s = re.sub(r"<title>.*?</title>", "<title>My universe · SitDownSociety</title>", s, count=1, flags=re.S)
s = once(s, "<title>My universe · SitDownSociety</title>", """<title>My universe · SitDownSociety</title>
<meta name="robots" content="noindex">
<style>
/* the real page: the header keeps only what works on the members' side; no sample footer, coins or pop-ups */
#tch .tch-pg,#tch .tch-search,#tch [data-tch="search"],#tch .tch-pop,#tch .tch-n,#tch .tch-d,#tcf,#tcsug{display:none!important}
#tch a.tch-ic,#tch a.tch-me{text-decoration:none;color:inherit;display:inline-grid;place-items:center}
#tch #me{display:grid;place-items:center;font:600 15px/1 Sora,sans-serif;color:#fff}
#tch #me img{width:100%;height:100%;object-fit:cover;border-radius:50%}
#sds-unsaved{position:fixed;left:16px;right:16px;top:8px;z-index:99;margin:0;padding:10px 14px;border-radius:10px;background:#20264A;border:1px solid #3A4175;color:#F2B25C;font:14px Sora,sans-serif;text-align:center}
</style>
<script src="/app/universe.js"></script>""", "title")
# the header's buttons become plain links to the members' side
for kind, to in (("msg", "/app/#chats"), ("ntf", "/app/#notifications"), ("menu", "/app/#"), ):
    cls = "tch-me" if kind == "menu" else "tch-ic"
    label = {"msg": "Chats", "ntf": "Notifications", "menu": "Your page"}[kind]
    m = re.search(r'<button class="%s" type="button" data-tch="%s"[^>]*>(.*?)</button>' % (cls, kind), s, flags=re.S)
    if not m:
        sys.exit("app/build.py: header button %s not found in My universe" % kind)
    s = s[:m.start()] + '<a class="%s" href="%s" aria-label="%s">%s</a>' % (cls, to, label, m.group(1)) + s[m.end():]
# no sample coins, and no line about the mock-up's first table
for tag in ("tc-coins-sync", "tc-2step-mu", "tc-myphoto"):
    s, n = re.subn(r'<script id="%s">.*?</script>' % tag, "", s, flags=re.S)
    if n != 1:
        sys.exit("app/build.py: %s not found in My universe" % tag)
# nothing is matched from the list yet, so the page does not say so
s = s.replace(" What you add helps us find tables and people for you.</p>", "</p>")
s = once(s, 'src="../../titles/titles.js"', 'src="/titles/titles.js"', "titles script")
# the list: from the service, not this browser; a new member starts with empty shelves
s = once(s, 'const KEY="tc-myuni-readings-v4";', 'const KEY="sds-uni";', "list key")
s = once(s, "try{R=JSON.parse(localStorage.getItem(KEY))}catch(e){}", "R=window.SDS_UNI;", "list read")
s = once(s, "if(!Array.isArray(R))R=seed();", "if(!Array.isArray(R)||!R.length)R=GENRES.map(g=>({n:g.n,c:g.c,g:1,b:[]}));", "sample list")
s = once(s, "function save(){try{localStorage.setItem(KEY,JSON.stringify(R))}catch(e){}}", "function save(){window.SDS_SAVE(R)}", "save")
(ROOT / "app" / "universe.html").write_text(s, encoding="utf-8")
print("app/universe.html", len(s), "bytes")

# ---- app/map.html: the Universe map of the mock-up's Profile page, alone, for a member's profile (in a frame) ----
s = (ROOT / "profile" / "timecapsule-profile-v2.html").read_text(encoding="utf-8")
s = re.sub(r"<title>.*?</title>", "<title>Universe</title>", s, count=1, flags=re.S)
s = once(s, "<title>Universe</title>", """<title>Universe</title>
<meta name="robots" content="noindex">
<style>
html,body{background:transparent!important;min-height:0!important;margin:0!important;padding:0!important;overflow:hidden}
body::before,body::after{display:none!important}
.sds-off{display:none!important}
.sds-on{margin:0!important;padding:0!important;max-width:none!important;width:auto!important;min-height:0!important;border:0!important;background:none!important;box-shadow:none!important;display:block!important}
#uni-h,#uniview .qhelp,#uniview .wm,.reads [data-h="title"]{display:none!important}
#uniview [data-m="lib"],#ulink{display:none!important}
</style>""", "title")
# the member's own books and films take the sample's place; no sample tables
s = once(s, "var RT=window.__RT=T", """(function(){var M={};try{M=JSON.parse(sessionStorage.getItem("sds-map"))||{}}catch(e){}var R=M.shelves||[];
 // the middle of the map is the member's own picture, or their initial
 var pic=document.querySelector(".lbh img.big");if(pic)pic.src=M.photo||"data:image/svg+xml;charset=utf-8,"+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="60" height="60"><defs><linearGradient id="g" x2="1" y2="1"><stop stop-color="#17C3C8"/><stop offset="1" stop-color="#7C5CFF"/></linearGradient></defs><rect width="60" height="60" fill="url(#g)"/><text x="30" y="40" text-anchor="middle" font-family="sans-serif" font-size="28" fill="#fff">'+String(M.name||"?").charAt(0).toUpperCase().replace(/[<&]/g,"")+'</text></svg>');
 var bk=[],fl=[];R.forEach(function(t){
  var b=t.b.filter(function(x){return x.k!=="film"}).map(function(x){return [x.t,x.a||""]}),
      f=t.b.filter(function(x){return x.k==="film"}).map(function(x){return [x.t,x.a||"","","film"]});
  if(b.length)bk.push({n:t.n,c:t.c,b:b});if(f.length)fl.push({n:t.n,c:t.c,b:f})});
 T.length=0;T.push.apply(T,bk.concat(fl));})();
var RT=window.__RT=T""", "universe data")
at = s.index("LT=window.__LT=[") + len("LT=window.__LT=")
_, end = json.JSONDecoder().raw_decode(s, at)
s = s[:at] + "[]" + s[end:]
s = s.rstrip() + '\n<script src="/app/map.js"></script>\n'
(ROOT / "app" / "map.html").write_text(s, encoding="utf-8")
print("app/map.html", len(s), "bytes")
