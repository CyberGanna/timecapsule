"""Avatar menu order (Gabriele 2026-12-05): My profile, My tables,
My conversations, My universe, then the rest. Re-runnable; run on any
page with the header after rebuilding it (before fouc/).
Usage: python3 menu-order/patch.py file.html [...]"""
import re, sys
PAT = re.compile(r'(<a\b[^>]*>My universe</a>)(\s*)(<a\b[^>]*>My conversations</a>)')
n = 0
for p in sys.argv[1:]:
    h = open(p, encoding="utf-8").read()
    h2, k = PAT.subn(lambda m: m.group(3) + m.group(2) + m.group(1), h)
    if k:
        open(p, "w", encoding="utf-8").write(h2); n += 1
        print(p, k)
print("files changed:", n)
