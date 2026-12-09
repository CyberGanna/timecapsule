#!/usr/bin/env python3
"""Conversations page: the table's picture carries into its conversation.

- Desktop and tablet: every conversation is an upright cover card (2:3):
  picture on the top half, then topic, a serif title on a band in the topic
  colour, host and date. No quote and no faces on the cover, no book spine.
  Four to a row (three, then two on narrower screens).
- Phones: the cards stay as they were, without a picture.
- The featured conversation shows the picture behind its quote, not dimmed,
  white words with a soft shadow.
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
/* cover cards: picture on top, serif title on a band in the topic colour (no spine) */
.card .cvr{display:none}
@media(min-width:641px){
.grid{grid-template-columns:repeat(4,minmax(0,1fr))!important;gap:22px!important}
.card{aspect-ratio:2/3;overflow:hidden;border-radius:12px!important;box-shadow:0 14px 28px rgba(4,6,20,.5)!important;padding:0!important;gap:0!important;border:0!important;background:#20264A!important}
.card .cvr{display:block;height:50%;margin:0;overflow:hidden;background:#252B52;flex:none}
.card .cvr img{width:100%;height:100%;object-fit:cover;display:block}
.card blockquote,.card cite,.card .cf .fc{display:none!important}
.card .ct{padding:16px 20px 0}
.card h3{font-family:var(--serif)!important;font-weight:600!important;letter-spacing:-.01em;font-size:23px!important;line-height:1.15!important;padding:8px 20px 0;color:#fff;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.card h3::after{content:"";display:block;width:34px;height:2px;background:rgba(255,255,255,.38);margin-top:12px;border-radius:2px}
.card .cf{border:0!important;margin-top:auto!important;padding:0 20px 16px!important}
.card .cf .dt{margin-left:auto}
.card:hover{transform:translateY(-3px)}
.card .cvr.cvd{display:grid;place-items:center;background:radial-gradient(90% 90% at 50% 40%,color-mix(in srgb,var(--c) 16%,transparent),transparent 70%),#181D3E}
.card .cvr.cvd svg{width:46%;height:auto;color:var(--c);opacity:.7}
}
/* big one on top: no border, same shadow and blue as the cards, half picture half text */
a.feat h2{font-family:var(--serif)!important;font-weight:600!important;letter-spacing:-.01em;font-size:30px!important;line-height:1.15!important;color:#fff}
@media(max-width:640px){a.feat h2{font-size:24px!important}}
a.feat{border:0!important;border-radius:12px!important;background:#20264A!important;box-shadow:0 14px 28px rgba(4,6,20,.5)!important}
@media(min-width:641px) and (max-width:1100px){.grid{grid-template-columns:repeat(3,minmax(0,1fr))!important}.card h3{font-size:21px!important}}
@media(min-width:641px) and (max-width:820px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))!important}}
.feat .fq.haspic{background:#18204A!important;overflow:hidden}
.feat .fq>.cvbg{position:absolute;inset:0;z-index:0}
.feat .fq>.cvbg img{width:100%;height:100%;object-fit:cover;display:block}
.feat .fq.haspic>*:not(.cvbg){position:relative;z-index:1}
.feat .fq.haspic blockquote,.feat .fq.haspic cite,.feat .fq.haspic .q,.feat .fq.haspic p,.feat .fq.haspic span{color:#fff!important;text-shadow:0 1px 2px rgba(6,9,28,.85),0 2px 14px rgba(6,9,28,.7)}
</style>"""
JS = ("/*tc-convcover*/const CVPIC=%s;"
      "function cvPic(d){let h=0;for(const ch of String(d.id))h=(h*31+ch.charCodeAt(0))>>>0;return CVPIC[h%%CVPIC.length]}"
      "const CVDEF='<svg viewBox=\"0 0 120 120\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.2\" aria-hidden=\"true\"><circle cx=\"60\" cy=\"60\" r=\"27\"/>'+[0,1,2,3,4,5].map(function(i){var a=-Math.PI/2+i*Math.PI/3;return '<circle cx=\"'+(60+45*Math.cos(a)).toFixed(1)+'\" cy=\"'+(60+45*Math.sin(a)).toFixed(1)+'\" r=\"6.5\"/>'}).join('')+'</svg>';"
      "function cvCover(d){return d.nopic?'<div class=\"cvr cvd\">'+CVDEF+'</div>':'<div class=\"cvr\"><img src=\"'+cvPic(d)+'\" alt=\"\" loading=\"lazy\"></div>'}\n")
SWAPS = [
 ("function card(d){return '<a class=\"card\" href=\"'+href(d)+'\" target=\"_top\" style=\"--c:'+d.col+'\"><div class=\"ct\">",
  "function card(d){return '<a class=\"card\" href=\"'+href(d)+'\" target=\"_top\" style=\"--c:'+d.col+'\">'+cvCover(d)+'<div class=\"ct\">"),
 ("style=\"--c:'+d.col+'\"><div class=\"fq\"><p class=\"eb\">",
  "style=\"--c:'+d.col+'\">'+(d.nopic?'<div class=\"fq\">':'<div class=\"fq haspic\"><div class=\"cvbg\"><img src=\"'+cvPic(d)+'\" alt=\"\"></div>')+'<p class=\"eb\">"),
 # four in "Most picked up this month"; the fourth sample has no picture, to show the default cover
 (".sort((a,b)=>b.rounds-a.rounds||b.key-a.key).slice(0,3);", ".sort((a,b)=>b.rounds-a.rounds||b.key-a.key).slice(0,4);if(top[3])top[3].nopic=1;"),
 (".feat{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);", ".feat{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);"),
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
