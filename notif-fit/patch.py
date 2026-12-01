"""Header pop-ups (Notifications, Chats) never grow past the window: the list
scrolls inside and "See all notifications" stays visible at the bottom
(Gabriele 2026-11-30). Applies to every page with the shared header.
Usage: python3 notif-fit/patch.py"""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
OLD = '.tch-pop{width:340px;overflow:hidden}'
NEW = OLD + ('/*tc-notif-fit*/.tch-pop:not([hidden]){display:flex;flex-direction:column;max-height:min(480px,calc(100vh - 90px));max-height:min(480px,calc(100dvh - 90px))}'
             '.tch-pop>*{flex:none}.tch-pop>ul{flex:1 1 auto;min-height:0;overflow-y:auto;overscroll-behavior:contain}')
n = 0
for f in root.rglob("*.html"):
    if "node_modules" in f.parts: continue
    s = f.read_text(encoding="utf-8", errors="ignore")
    if OLD in s and "tc-notif-fit" not in s:
        f.write_text(s.replace(OLD, NEW), encoding="utf-8"); n += 1
print("patched", n)
