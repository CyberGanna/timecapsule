#!/usr/bin/env python3
"""shorts (2027-01-02): on the saved Conversation page each person can make a short of something
they said themselves (Chapters tab: "Make a short"). Mock-up only: nothing is cut or uploaded.
Patches library/timecapsule-library.html in place; safe to run again. Run after video-summary/patch.py
(which removes and re-adds its own block), before lang-dormant/ and fouc/."""
import os, re
here = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(os.path.dirname(here), "library", "timecapsule-library.html")
src = open(path, encoding="utf-8").read()
assert 'id="tc-video-summary"' in src, "run video-summary/patch.py first"
src = re.sub(r'<style id="tc-shorts">.*?</script>\n', "", src, flags=re.S)
css = open(os.path.join(here, "sh.css"), encoding="utf-8").read()
js = open(os.path.join(here, "sh.js"), encoding="utf-8").read()
block = '<style id="tc-shorts">\n' + css + '</style>\n<script id="tc-shorts-js">\n' + js + '</script>\n'
i = src.rfind("</body>")
assert i > 0
open(path, "w", encoding="utf-8").write(src[:i] + block + src[i:])
print("patched", path)
