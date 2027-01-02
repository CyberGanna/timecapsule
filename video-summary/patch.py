#!/usr/bin/env python3
"""video-summary mock-up (2027-01-02): the saved Conversation page as video + summary + chapters,
with no transcript to read. Writes a COPY, library/timecapsule-library-video.html; the live page
(library/timecapsule-library.html) is not touched. Re-run after the library page is rebuilt."""
import os
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
src = open(os.path.join(root, "library", "timecapsule-library.html"), encoding="utf-8").read()
css = open(os.path.join(here, "vs.css"), encoding="utf-8").read()
js = open(os.path.join(here, "vs.js"), encoding="utf-8").read()
block = '<style id="tc-video-summary">\n' + css + '</style>\n<script id="tc-video-summary-js">\n' + js + '</script>\n'
i = src.rfind("</body>")
assert i > 0 and "tc-video-summary" not in src
out = src[:i] + block + src[i:]
open(os.path.join(root, "library", "timecapsule-library-video.html"), "w", encoding="utf-8").write(out)
print("written", len(out))
