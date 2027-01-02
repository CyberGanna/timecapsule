#!/usr/bin/env python3
"""conv-polish (2027-01-02): on the saved Conversation page the video has a full screen button
and "More from the host" is one calm line, not a box.
Patches library/timecapsule-library.html in place; safe to run again. Run after
save-simple/patch.py, before lang-dormant/ and fouc/."""
import os, re
here = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(os.path.dirname(here), "library", "timecapsule-library.html")
src = open(path, encoding="utf-8").read()
assert 'id="tc-video-summary"' in src, "run video-summary/patch.py first"
src = re.sub(r'<style id="tc-conv-polish">.*?</script>\n', "", src, flags=re.S)
css = open(os.path.join(here, "cp.css"), encoding="utf-8").read()
js = open(os.path.join(here, "cp.js"), encoding="utf-8").read()
block = '<style id="tc-conv-polish">\n' + css + '</style>\n<script id="tc-conv-polish-js">\n' + js + '</script>\n'
i = src.rfind("</body>")
open(path, "w", encoding="utf-8").write(src[:i] + block + src[i:])
print("patched", path)
