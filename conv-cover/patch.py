#!/usr/bin/env python3
"""Conversations page: the table's picture carries into its conversation.

- Every conversation card opens with the picture as a cover (136px tall).
  Hidden on phones, like the pictures on the Tables page.
- The featured conversation shows the picture behind its quote. The picture
  is not dimmed; the words are white with a soft shadow so they read on
  light pictures too.
- The saved conversation page itself gets no picture.

Sample pictures (the ones the Tables page uses) are in conv-cover/pictures.json;
each sample conversation gets one by its id.

Idempotent, marker "tc-convcover". Run after the other Conversations page
patches (conv-band/, conv-shadow/ ...), before fouc/.
"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ["help/live-pages/discussions.html"]
PICS = json.load(open(os.path.join(HERE, "pictures.json")))
CSS = """<style id="tc-convcover">
.card .cvr{height:136px;margin:-20px -20px 2px;border-radius:15px 15px 0 0;overflow:hidden;background:#252B52;flex:none}
.card .cvr img{width:100%;height:100%;object-fit:cover;display:block}
@media(max-width:640px){.card .cvr{display:none}}
.feat .fq.haspic{background:#18204A!important;overflow:hidden}
.feat .fq>.cvbg{position:absolute;inset:0;z-index:0}
.feat .fq>.cvbg img{width:100%;height:100%;object-fit:cover;display:block}
.feat .fq.haspic>*:not(.cvbg){position:relative;z-index:1}
.feat .fq.haspic blockquote,.feat .fq.haspic cite,.feat .fq.haspic .q,.feat .fq.haspic p,.feat .fq.haspic span{color:#fff!important;text-shadow:0 1px 2px rgba(6,9,28,.85),0 2px 14px rgba(6,9,28,.7)}
</style>"""
JS = ("/*tc-convcover*/const CVPIC=%s;"
      "function cvPic(d){let h=0;for(const ch of String(d.id))h=(h*31+ch.charCodeAt(0))>>>0;return CVPIC[h%%CVPIC.length]}\n")
SWAPS = [
 ("function card(d){return '<a class=\"card\" href=\"'+href(d)+'\" target=\"_top\" style=\"--c:'+d.col+'\"><div class=\"ct\">",
  "function card(d){return '<a class=\"card\" href=\"'+href(d)+'\" target=\"_top\" style=\"--c:'+d.col+'\"><div class=\"cvr\"><img src=\"'+cvPic(d)+'\" alt=\"\" loading=\"lazy\"></div><div class=\"ct\">"),
 ("style=\"--c:'+d.col+'\"><div class=\"fq\"><p class=\"eb\">",
  "style=\"--c:'+d.col+'\"><div class=\"fq haspic\"><div class=\"cvbg\"><img src=\"'+cvPic(d)+'\" alt=\"\"></div><p class=\"eb\">"),
]
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if "tc-convcover" in s:
        continue
    for a, b in SWAPS:
        assert s.count(a) == 1, (rel, a[:40], s.count(a))
        s = s.replace(a, b)
    a = "function card(d){"
    s = s.replace(a, JS % json.dumps(PICS) + a, 1)
    k = s.index("</head>") if "</head>" in s else s.index("<script")
    s = s[:k] + CSS + s[k:]
    open(p, "w", encoding="utf8").write(s)
    print("patched", rel)
