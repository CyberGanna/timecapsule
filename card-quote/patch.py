#!/usr/bin/env python3
"""Quote on the card picture (2026-12-13), marker tc-cardquote. Idempotent.

Conversations page cover cards (tablet and desktop): the picture takes 58% of
the card and carries the quote and who said it, on a dark veil so the words
read on any picture. Video chip sits on the picture, three faces in the footer.
No button: the whole card is the link. Phones are unchanged (no pictures).

Run after conv-cover/, picture-edge/ and card-feedback/, before fouc/.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARK = "<!--tc-cardquote-->"
REL = "help/live-pages/discussions.html"

CSS = MARK + """<style>
html .card .qo{display:none}
@media(min-width:641px){
html .card{position:relative}
html .card .cvr{height:58%!important}
html .card .qo{display:flex;flex-direction:column;justify-content:flex-end;position:absolute;left:0;right:0;top:0;height:58%;padding:16px 18px;box-sizing:border-box;pointer-events:none;background:linear-gradient(180deg,rgba(10,12,34,0) 18%,rgba(10,12,34,.55) 52%,rgba(10,12,34,.86) 100%)}
html .card .qo blockquote{display:-webkit-box!important;-webkit-line-clamp:5;-webkit-box-orient:vertical;overflow:hidden;margin:0;padding:0;border:0;font-family:var(--serif,'Newsreader',Georgia,serif);font-style:normal;font-size:19px;line-height:1.22;color:#fff;text-shadow:0 1px 2px rgba(0,0,0,.7)}
html .card .qo cite{display:block!important;margin-top:8px;font-style:normal;font-size:12.5px;color:#fff;opacity:.92;text-shadow:0 1px 2px rgba(0,0,0,.7)}
html .card .cvr.cvd svg{opacity:.3}
html .card .ct .vid{position:absolute;top:12px;right:12px;margin:0;color:#fff;border-color:rgba(255,255,255,.55);background:rgba(10,12,34,.45)}
html .card .ct{padding-top:14px}
html .card h3{-webkit-line-clamp:2!important;padding-top:6px!important}
html .card .cf{display:flex;align-items:center;gap:8px}
html .card .cf .fc{display:flex!important;flex:none}
html .card .cf .fc>span:nth-child(n+4){display:none!important}
html .card .cf .mq{font-size:12.5px}
}
@media(min-width:641px) and (max-width:1100px){html .card .qo blockquote{font-size:17px}}
</style>
"""

OLD = "+cvCover(d)+'<div class=\"ct\">"
NEW = ("+cvCover(d)+'<div class=\"qo\" aria-hidden=\"true\"><blockquote data-noi18n>“'+esc(d.quote[1])+'”</blockquote>"
       "<cite data-noi18n>— '+esc(d.quote[0])+'</cite></div><div class=\"ct\">")

p = os.path.join(ROOT, REL)
s = open(p, encoding="utf8").read()
if MARK in s:
    print("already done:", REL)
else:
    i = s.find("function card(d){")
    j = s.find("</a>'}", i)
    if i < 0 or j < 0 or j - i > 3000:
        raise SystemExit("card() not found")
    body = s[i:j]
    if OLD not in body:
        raise SystemExit("cover call not found in card()")
    out = s[:i] + body.replace(OLD, NEW, 1) + s[j:]
    k = out.find('<header id="tch"')
    if k < 0:
        raise SystemExit("no place for styles")
    out = out[:k] + CSS + out[k:]
    open(p, "w", encoding="utf8").write(out)
    print("patched:", REL)
