#!/usr/bin/env python3
"""save-simple (2027-01-02): the host's "Save this table to Conversations" screen is shorter:
no transcript to read, chapters folded into one line, no separate video section.
Patches library/timecapsule-library.html in place; safe to run again. Run after
notes-calm/patch.py, before lang-dormant/ and fouc/."""
import os, re
here = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(os.path.dirname(here), "library", "timecapsule-library.html")
src = open(path, encoding="utf-8").read()
assert 'id="tc-video-summary"' in src, "run video-summary/patch.py first"
src = re.sub(r'<style id="tc-save-simple">.*?</script>\n', "", src, flags=re.S)
css = open(os.path.join(here, "ss.css"), encoding="utf-8").read()
js = open(os.path.join(here, "ss.js"), encoding="utf-8").read()
block = '<style id="tc-save-simple">\n' + css + '</style>\n<script id="tc-save-simple-js">\n' + js + '</script>\n'
i = src.rfind("</body>")
open(path, "w", encoding="utf-8").write(src[:i] + block + src[i:])
print("patched", path)
