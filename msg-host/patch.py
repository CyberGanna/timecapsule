"""Live Table, Messages "To" menu: the host comes first and is marked
"Gregory (host) only" (Gabriele 2026-11-30). Idempotent.
Usage: python3 msg-host/patch.py [live-table/timecapsule-live-table.html]"""
import pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
f = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "live-table/timecapsule-live-table.html"
s = f.read_text()
OLD = 'here().filter(p=>p.n!==ME).map(p=>`<option value="${p.n}">${p.n} only</option>`)'
NEW = 'here().filter(p=>p.n!==ME).sort((a,b)=>(b.n===MOD)-(a.n===MOD)).map(p=>`<option value="${p.n}">${p.n===MOD?p.n+" (host) only":p.n+" only"}</option>`)'
D = '"Gregory (host) only":["Solo Gregory (host)","Solo Gregory (anfitrión)","Μόνο ο Gregory (οικοδεσπότης)"],'
if OLD in s:
    s = s.replace(OLD, NEW)
if D not in s:
    s = s.replace("window.TCI18N_DICT={", "window.TCI18N_DICT={" + D, 1)
f.write_text(s); print("patched", f)
