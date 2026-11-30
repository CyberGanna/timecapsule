"""Small fixes (Gabriele 2026-11-30):
1. Live Table: a listener's "Skip to the end" goes back to the Tables page (listeners don't rate).
2. Seat-request notification: a clear chair icon (the old one read like an "H")."""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
f = root / "live-table/timecapsule-live-table.html"; s = f.read_text()
o = "location.href=role()==='mod'?'../library/timecapsule-library.html#save&as=host':'../rate-tip/timecapsule-rate-tip.html#as=guest'"
n = "location.href=role()==='mod'?'../library/timecapsule-library.html#save&as=host':role()==='lis'?'../help/live-pages/agenda.html':'../rate-tip/timecapsule-rate-tip.html#as=guest'"
if o in s: f.write_text(s.replace(o, n)); print("patched", f.name)
OLD = '<path d="M7 3v9h10V3"/><path d="M5 12h14v3H5z"/><path d="M7 15v6M17 15v6"/>'
NEW = '<circle cx="10" cy="8" r="3.5"/><path d="M3.5 20a6.5 6.5 0 0 1 13 0"/><path d="M19 8v6M16 11h6"/>'
c = 0
for f in root.rglob("*.html"):
    if "node_modules" in f.parts: continue
    s = f.read_text(encoding="utf-8", errors="ignore")
    if "tc-seat-req" in s and OLD in s: f.write_text(s.replace(OLD, NEW), encoding="utf-8"); c += 1
print("chair icon", c)
f = root / "notifications/notifications.html"; s = f.read_text()
o = "{id:43,g:'today',f:'tables',un:1,ic:['t','chair']"
if o in s: f.write_text(s.replace(o, "{id:43,g:'today',f:'tables',un:1,ic:['p','Amara']")); print("notifications page: Amara avatar")
