#!/usr/bin/env python3
"""notes-calm (2027-01-02): on the saved Conversation page the Table notes and My notes tabs read
like Chapters: time pill first, the whole row jumps the video, thin lines instead of boxes.
Patches library/timecapsule-library.html in place; safe to run again. Run after
video-summary/patch.py (needs its go()), before lang-dormant/ and fouc/."""
import os, re
here = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(os.path.dirname(here), "library", "timecapsule-library.html")
src = open(path, encoding="utf-8").read()
assert 'id="tc-video-summary"' in src, "run video-summary/patch.py first"
src = re.sub(r'<style id="tc-notes-calm">.*?</script>\n', "", src, flags=re.S)
css = open(os.path.join(here, "nc.css"), encoding="utf-8").read()
js = open(os.path.join(here, "nc.js"), encoding="utf-8").read()
block = '<style id="tc-notes-calm">\n' + css + '</style>\n<script id="tc-notes-calm-js">\n' + js + '</script>\n'
i = src.rfind("</body>")
open(path, "w", encoding="utf-8").write(src[:i] + block + src[i:])
print("patched", path)
