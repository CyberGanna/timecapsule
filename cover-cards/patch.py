#!/usr/bin/env python3
"""The new card look wherever a card shows a table or a conversation
(not on People): no border, one soft shadow, the Tables card blue (#20264A).

- My conversations: the same cover cards as the Conversations page (picture on
  the top half, serif title, host line and date; four to a row, phones keep the
  plain cards without picture).
- Profile, Conversations tab: the same cover cards, three to a row.
- Tables page, "Tables people are asking for": no border, soft shadow.

Pictures are the samples from conv-cover/pictures.json, picked by the
conversation id, so a conversation has the same picture on every page.

Idempotent, marker "tc-covercards". Run after conv-cover/, conv-shadow/,
profile-conv-cards/, table-ideas/ and table-card-shadow/, before fouc/.
"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PICS = json.load(open(os.path.join(ROOT, "conv-cover", "pictures.json")))
SH = "0 14px 28px rgba(4,6,20,.5)"

def pick(i):
    h = 0
    for ch in str(i):
        h = (h * 31 + ord(ch)) & 0xFFFFFFFF
    return h % len(PICS)

def put(s, css, anchor_first_script=True):
    k = s.index("</head>") if "</head>" in s else s.index("<script")
    return s[:k] + css + s[k:]

# ---------- My conversations ----------
MYC_CSS = """<style id="tc-covercards">
.mu .card .cvr{display:none}
@media(min-width:641px){
.mu .grid{grid-template-columns:repeat(4,minmax(0,1fr))!important;gap:22px!important}
.mu .grid .card{aspect-ratio:2/3;overflow:hidden;border:0!important;border-radius:12px!important;padding:0!important;gap:0!important;background:#20264A!important;box-shadow:%(sh)s!important}
.mu .grid .card .lk{border-radius:12px!important}
.mu .grid .card .cvr{display:block;height:50%%;flex:none;overflow:hidden;background:#181D3E}
.mu .grid .card .cvr img{width:100%%;height:100%%;object-fit:cover;display:block}
.mu .grid .card blockquote,.mu .grid .card cite,.mu .grid .card .cf .fc{display:none!important}
.mu .grid .card .ct{padding:16px 20px 0;min-height:42px;box-sizing:border-box;align-items:center}
.mu .grid .card h3{font-family:var(--serif)!important;font-weight:400!important;letter-spacing:-.01em;font-size:23px!important;line-height:1.15!important;padding:8px 20px 0;color:#fff;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.mu .grid .card h3::after{content:"";display:block;width:34px;height:2px;background:rgba(255,255,255,.38);margin-top:12px;border-radius:2px}
.mu .grid .card .cf{border:0!important;margin-top:auto!important;padding:0 20px 16px!important}
.mu .grid .card:hover{transform:translateY(-3px)}
}
@media(min-width:641px) and (max-width:1100px){.mu .grid{grid-template-columns:repeat(3,minmax(0,1fr))!important}.mu .grid .card h3{font-size:21px!important}}
@media(min-width:641px) and (max-width:820px){.mu .grid{grid-template-columns:repeat(2,minmax(0,1fr))!important}}
@media(max-width:640px){.mu .grid .card{border:0!important;background:#20264A!important;box-shadow:%(sh)s!important}}
</style>""" % {"sh": SH}
MYC_JS = ("/*tc-covercards*/const CVPIC=%s;"
          "function cvPic(d){let h=0;for(const ch of String(d.id))h=(h*31+ch.charCodeAt(0))>>>0;return CVPIC[h%%CVPIC.length]}\n")
def myconv(s):
    a = 'target="_top" aria-label="Open ${esc(r.title)}"></a>'
    assert s.count(a) == 1, s.count(a)
    s = s.replace(a, a + '<div class="cvr"><img src="${cvPic(r)}" alt="" loading="lazy"></div>')
    f = "function card(r){"
    assert s.count(f) == 1
    s = s.replace(f, MYC_JS % json.dumps(PICS) + f)
    return put(s, MYC_CSS)

# ---------- Profile, Conversations tab ----------
def prof_css():
    pics = "".join("#p-lb .lbc .cvr.p%d{background-image:url(%s)}\n" % (i, p) for i, p in enumerate(PICS))
    return """<style id="tc-covercards">
#p-lb .lbc .cvr{display:none}
@media(min-width:641px){
#p-lb .lbcs{grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:18px!important}
#p-lb .lbc a{aspect-ratio:2/3;overflow:hidden;border:0!important;border-radius:12px!important;padding:0!important;gap:0!important;background:#20264A!important;box-shadow:%(sh)s!important}
#p-lb .lbc a:hover{transform:translateY(-3px)}
#p-lb .lbc .cvr{display:block;height:50%%;flex:none;background-color:#181D3E;background-size:cover;background-position:center}
#p-lb .lbc .qt,#p-lb .lbc .said,#p-lb .lbc .cf .fc{display:none!important}
#p-lb .lbc .ct{padding:14px 16px 0}
#p-lb .lbc .ttl{font-family:'Newsreader',Georgia,serif!important;font-weight:400!important;letter-spacing:-.01em;font-size:20px!important;line-height:1.15!important;padding:8px 16px 0;color:#fff;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
#p-lb .lbc .ttl::after{content:"";display:block;width:30px;height:2px;background:rgba(255,255,255,.38);margin-top:10px;border-radius:2px}
#p-lb .lbc .cf{border:0!important;margin-top:auto!important;padding:0 16px 14px!important}
}
@media(max-width:640px){#p-lb .lbc a{border:0!important;background:#20264A!important;box-shadow:%(sh)s!important}}
%(pics)s</style>""" % {"sh": SH, "pics": pics}
def profile(s):
    n = [0]
    def add(m):
        n[0] += 1
        return m.group(0) + '<span class="cvr p%d" aria-hidden="true"></span>' % pick(m.group(1))
    a = s.index('<section class="panel" id="p-lb"')
    b = s.index("</section>", a)
    region = re.sub(r'<li class="lbr lbc[^"]*"[^>]*><a [^>]*data-r="([^"]+)"[^>]*>', add, s[a:b])
    assert n[0] > 0
    s = s[:a] + region + s[b:]
    return put(s, prof_css())

# ---------- Tables page: "Tables people are asking for" ----------
TCI_CSS = """<style id="tc-covercards">
html .tci-c{border:0!important;background:#20264A!important;box-shadow:%(sh)s!important}
html .tci-c.on{box-shadow:inset 0 0 0 1.5px var(--teal,#17C3C8),%(sh)s!important}
html .tci-c.ask{background:none!important;border:1px dashed var(--line,#3A4175)!important;box-shadow:none!important}
html .tci-row{padding-bottom:40px!important;margin-bottom:-38px!important}
@media(min-width:641px){html .tci-row{padding-left:24px!important;padding-right:24px!important;margin-left:-24px!important;margin-right:-24px!important;scroll-padding-left:24px}}
</style>
""" % {"sh": SH}
def agenda(s):
    a = '<header id="tch"'
    assert s.count(a) == 1
    return s.replace(a, TCI_CSS + a)

JOBS = [("help/live-pages/myconversations.html", myconv),
        ("profile/timecapsule-profile-v2.html", profile),
        ("help/live-pages/agenda.html", agenda)]
for rel, fn in JOBS:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if "tc-covercards" in s:
        continue
    open(p, "w", encoding="utf8").write(fn(s))
    print("patched", rel)
