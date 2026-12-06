"""Saved conversation video (Gabriele 2026-12-05): drop the line
"People who chose Anonymous aren't in the video." under the video and
label empty frames "Anonymous" instead of "Not in the video".
Usage: python3 anon-tile/patch.py library/timecapsule-library.html
Re-runnable. Run after appear/ and conv-calm/, before fouc/."""
import sys
p = sys.argv[1]
h = open(p, encoding="utf-8").read()
h = h.replace("""$("vNote").innerHTML='<span>People who chose Anonymous aren\\'t in the video.</span>';""",
              """$("vNote").innerHTML='';$("vNote").hidden=true;""")
h = h.replace("""'<span>Not in the video</span>')+'</span></div>'""", """'<span>Anonymous</span>')+'</span></div>'""")
h = h.replace("""<span class="vx"><span>Not in the video</span></span>""", """<span class="vx"><span>Anonymous</span></span>""")
open(p, "w", encoding="utf-8").write(h)
print("anon-tile: ok", "Not in the video" not in h.split("$(\"vGrid\")")[0][-3000:])
