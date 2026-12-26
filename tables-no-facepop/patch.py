#!/usr/bin/env python3
"""Tables page: faces are pictures only, no person pop-up on hover, click or keyboard
(Gabriele 2026-12-14: "get rid of the hovering on avatars on tables and make it only on full table
page"). The pop-up stays on the Table page, where a click on the card or row takes you.
A click on a face now falls through to the card or row underneath. Nothing is deleted: the faces keep
their data-u, the pop-up code stays; remove the block to bring it back.
Idempotent, marker "tc-nofacepop". ORDER after a rebuild: after tables-faces/, big-cards-live/,
cards-listen/; before lang-dormant/ and fouc/.
  python3 tables-no-facepop/patch.py
"""
import pathlib, re
f = pathlib.Path(__file__).resolve().parent.parent / "help/live-pages/agenda.html"
s = f.read_text(encoding="utf-8")
s = re.sub(r'<style id="tc-nofacepop">.*?</style>', '', s, flags=re.S)
s = re.sub(r'<script id="tc-nofacepop-js">.*?</script>', '', s, flags=re.S)
CSS = '<style id="tc-nofacepop">[data-u]{pointer-events:none!important;cursor:default!important}</style>'
JS = ('<script id="tc-nofacepop-js">(function(){function fix(){document.querySelectorAll("[data-u][tabindex]").forEach(function(e){e.removeAttribute("tabindex")})}'
      'var r=0;new MutationObserver(function(){if(r)return;r=requestAnimationFrame(function(){r=0;fix()})}).observe(document.body,{childList:true,subtree:true});fix()})();</script>')
i = s.rindex('</body>')
f.write_text(s[:i] + CSS + JS + s[i:], encoding="utf-8")
print("tables-no-facepop patched", f.name)
