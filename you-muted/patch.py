"""Live Table People tab (host): the red line under a muted person reads "You muted" and never breaks onto
two lines (Gabriele 2026-12-27 9:24 PM ET, on a picture of "Muted by / you": "can we avoid to go on two lines?
Maybe You muted."). The lines under a name stay on one line; a long name is cut with three dots rather than
pushing the buttons.
9:28 PM ET, after seeing first and last names cut: "we could put the badge on the top right like a facebook
check. Show me the example on two lines": the Trusted mark sits on the face. 9:33 PM ET, on two lines:
"not sure. Badge is good. Maybe leave one line and hover would reveal whole name?": one line again, the whole
name shows in the small bubble on hover (computers only; phones have no hover).
Idempotent, marker "tc-youmuted". Both live-table/*.html, after the people-* patches and chat-font/,
before lang-dormant/ and fouc/.
  python3 you-muted/patch.py
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = ('<style id="tc-youmuted">/* you-muted: one line under a name, long names cut with dots */\n'
       'html .panel #p-pp .pp .i small{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n'
       '/* a long name stays on one line, cut with dots, and shows whole on hover; the Trusted mark sits on the top right of the face */\n'
       'html .panel #p-pp .pp .i div{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n'
       'html .panel #p-pp .pp{position:relative}\n'
       'html .panel #p-pp .pp .i div .tchip{position:absolute;left:27px;top:50%;margin:-23px 0 0;padding:2px;border-radius:50%;box-shadow:0 0 0 2px var(--panel,#1F2548);line-height:0}\n'
       'html .panel #p-pp .pp .i div .tchip svg{width:12px;height:12px;display:block}\n'
       '</style>'
       '<script id="tc-youmuted-js">/* the whole name in the small bubble when a cut name is hovered */\n'
       '(function(){if(!window.matchMedia||!matchMedia("(hover:hover)").matches)return;var cur=null;\n'
       'function tip(){return document.querySelector(".pptip")}\n'
       'function hide(){var t=tip();if(cur&&t)t.classList.remove("on");cur=null}\n'
       'document.addEventListener("mouseover",function(e){var el=e.target&&e.target.closest?e.target.closest("#p-pp .pp .i div"):null;\n'
       ' if(!el||el.scrollWidth<=el.clientWidth+1){if(cur)hide();return}if(el===cur)return;var t=tip();if(!t)return;cur=el;\n'
       ' var n="";el.childNodes.forEach(function(c){if(c.nodeType===3)n+=c.textContent});t.textContent=n.trim();\n'
       ' var r=el.getBoundingClientRect(),w=t.offsetWidth,h=t.offsetHeight,x=Math.min(Math.max(8,r.left),innerWidth-w-8),y=r.top-h-6;if(y<8)y=r.bottom+6;\n'
       ' t.style.transform="translate("+Math.round(x)+"px,"+Math.round(y)+"px)";t.classList.add("on")});\n'
       'document.addEventListener("scroll",hide,true);})();</script>')
RX = re.compile(r'<style id="tc-youmuted">.*?</style>(\s*<script id="tc-youmuted-js">.*?</script>)?', re.S)
OLD = '(S.role==="mod"?"Muted by you":"Muted")'
NEW = '(S.role==="mod"?"You muted":"Muted")'
for name in ("timecapsule-live-table.html", "timecapsule-live-table-real.html"):
    p = os.path.join(ROOT, "live-table", name); t = open(p, encoding="utf8").read(); o = t
    t = t.replace(OLD, NEW)
    if '"You muted":[' not in t: t = t.replace('"Muted by you":[', '"You muted":["Hai silenziato","Silenciaste","Σε σίγαση από εσένα"],"Muted by you":[', 1)
    if RX.search(t): t = RX.sub(lambda m: CSS, t, 1)
    else: i = t.rfind("</body>"); assert i > 0; t = t[:i] + CSS + "\n" + t[i:]
    assert NEW in t or name.endswith("real.html"), name
    if t != o: open(p, "w", encoding="utf8").write(t); print(name, "patched")
    else: print(name, "already patched")
d = os.path.join(ROOT, "i18n", "dict3.txt"); s = open(d, encoding="utf8").read()
if "You muted|" not in s: open(d, "w", encoding="utf8").write(s.rstrip("\n") + "\nYou muted|Hai silenziato|Silenciaste\n")
