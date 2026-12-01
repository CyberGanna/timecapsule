"""Conversation reader (library page), phone: the Chapters picker becomes one
calm panel. The button and its list share one rounded box, the word
"Chapters" appears once (the list's own small heading is hidden on phone),
a chevron sits on the right, the list scrolls inside the box when long.
Tapping a chapter still jumps there and closes the list (reader JS).
Desktop is unchanged (the sidebar list keeps its heading).
Idempotent; re-run after rebuilding the library page (before fouc/)."""
import re, sys
P = sys.argv[1] if len(sys.argv) > 1 else "library/timecapsule-library.html"
CSS = """<style id="tc-chapters-phone">@media(max-width:760px){
#tcReader details.rchd{border:1px solid var(--line,rgba(255,255,255,.14));border-radius:12px;overflow:hidden;margin-top:2px}
#tcReader details.rchd>summary{display:flex;align-items:center;justify-content:space-between;gap:12px;border:0;border-radius:0;padding:0 16px;min-height:46px;font-size:14.5px;color:var(--text,#E9ECF8)}
#tcReader details.rchd[open]>summary{border-bottom:1px solid var(--line,rgba(255,255,255,.1))}
#tcReader details.rchd>summary::after,#tcReader details.rchd[open]>summary::after{content:"";flex:none;width:7px;height:7px;border-right:1.5px solid var(--muted,#9AA3C7);border-bottom:1.5px solid var(--muted,#9AA3C7);transform:translateY(-2px) rotate(45deg);transition:transform .2s}
#tcReader details.rchd[open]>summary::after{transform:translateY(2px) rotate(-135deg)}
#tcReader details.rchd .rlbl{display:none}
#tcReader details.rchd .rch{padding:2px 16px;max-height:min(52vh,380px);overflow-y:auto;overscroll-behavior:contain}
#tcReader details.rchd .rch button{padding:11px 0}
#tcReader details.rchd .rch li:last-child button{border-bottom:0}
#tcReader details.rchd .rch button[aria-current=true]{box-shadow:none;padding-left:0}
}</style>"""
s = open(P, encoding="utf-8").read()
s = re.sub(r'<style id="tc-chapters-phone">.*?</style>', "", s, flags=re.S)
i = s.rfind("</body>")
s = s[:i] + CSS + s[i:]
open(P, "w", encoding="utf-8").write(s)
print("chapters-phone: patched", P)
