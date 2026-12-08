#!/usr/bin/env python3
"""After-the-table screens (library #save): a calm teal "Learn more" link on its own line under the serif
sub-line of the vote screen and of the two after-the-vote screens (Gabriele 2026-12-08). It opens the guide
"Your first table" at the step "Preserve it, or let it go" (Guides #first&vote; the Guides page gets a tiny
script that scrolls to that step). EN/IT/ES (Greek paused). Idempotent.
Usage: python3 learn-more/patch.py   Run after preserve-vote/patch*.py and help-preserve/patch.py, before fouc/.
Re-run after rebuilding the library page or the Guides page."""
import re
LIB = "library/timecapsule-library.html"
GUIDES = "help/timecapsule-guides.html"
HREF = "../help/timecapsule-guides.html#first&vote"
DICT = '"Learn more":["Scopri di più","Más información"],'

CSS = """<style id="tc-learn-more">
#pvVote .pvq .tc-lm,#pvThanks .tl .tc-lm{display:inline-block;margin-top:12px;padding:4px 2px;font-family:Sora,system-ui,sans-serif;font-size:15px;font-weight:400;line-height:1.4;color:var(--teal,#17C3C8);text-decoration:none}
#pvVote .pvq .tc-lm:hover,#pvThanks .tl .tc-lm:hover{text-decoration:underline;text-underline-offset:3px}
#pvVote .pvq .tc-lm:focus-visible,#pvThanks .tl .tc-lm:focus-visible{outline:2px solid var(--teal,#17C3C8);outline-offset:3px;border-radius:4px}
</style>"""
JS = """<script id="tc-learn-more-js">(function(){
function add(){document.querySelectorAll("#pvVote .pvq,#pvThanks .tl").forEach(function(p){
 if(p.querySelector(".tc-lm"))return;
 p.insertAdjacentHTML("beforeend",'<br><a class="tc-lm" href="%s" target="_top"><span>Learn more</span></a>')})}
add();new MutationObserver(add).observe(document.body,{childList:true,subtree:true});
})();</script>""" % HREF

s = open(LIB, encoding="utf-8").read()
s = re.sub(r'<style id="tc-learn-more">.*?</style>', "", s, flags=re.S)
s = re.sub(r'<script id="tc-learn-more-js">.*?</script>', "", s, flags=re.S)
key = "window.TCI18N_DICT={"
assert key in s
if DICT not in s:
    s = s.replace(key, key + DICT, 1)
i = s.rfind("</body>"); s = s[:i] + CSS + JS + s[i:]
open(LIB, "w", encoding="utf-8").write(s); print("learn-more:", LIB)

GJS = """<script id="tc-learn-more-go">(function(){
function go(){if(!/[#&]vote(&|$)/.test(location.hash))return;var e=document.querySelector(".hp-vote");
 if(e&&e.offsetParent)setTimeout(function(){var y=e.getBoundingClientRect().top+scrollY-96;scrollTo(0,Math.max(0,y))},60)}
if(document.readyState==="complete")go();else addEventListener("load",go);addEventListener("hashchange",go);
})();</script>"""
g = open(GUIDES, encoding="utf-8").read()
assert "hp-vote" in g, "run help-preserve/patch.py first"
g = re.sub(r'<script id="tc-learn-more-go">.*?</script>', "", g, flags=re.S)
i = g.rfind("</body>"); g = g[:i] + GJS + g[i:]
open(GUIDES, "w", encoding="utf-8").write(g); print("learn-more:", GUIDES)
