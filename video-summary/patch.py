#!/usr/bin/env python3
"""video-summary (2027-01-02): the saved Conversation page is video + summary + chapters, with no
transcript to read. The transcript stays in the page, hidden, and feeds chapters, search and captions.
Patches library/timecapsule-library.html in place; safe to run again. Re-run after the library page
is rebuilt, after every other library patch."""
import os, re
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
path = os.path.join(root, "library", "timecapsule-library.html")
src = open(path, encoding="utf-8").read()
src = re.sub(r'<style id="tc-video-summary">.*?</script>\n', "", src, flags=re.S)
css = open(os.path.join(here, "vs.css"), encoding="utf-8").read()
js = open(os.path.join(here, "vs.js"), encoding="utf-8").read()
block = '<style id="tc-video-summary">\n' + css + '</style>\n<script id="tc-video-summary-js">\n' + js + '</script>\n'
i = src.rfind("</body>")
assert i > 0
open(path, "w", encoding="utf-8").write(src[:i] + block + src[i:])
print("patched", path)
