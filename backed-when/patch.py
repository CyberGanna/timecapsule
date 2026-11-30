"""Notifications page: "A table you backed is happening" shows when (day and time)
(Gabriele 2026-11-30). Usage: python3 backed-when/patch.py"""
import pathlib
f = pathlib.Path(__file__).resolve().parent.parent / "notifications/notifications.html"
s = f.read_text()
o = "Hosted by Lena'],meta:[{tag:'Energy'},'Your chair is held until tomorrow']"
n = "Hosted by Lena'],meta:[{tag:'Energy'},'Fri at 19:00','Your chair is held until tomorrow']"
if o in s: f.write_text(s.replace(o, n)); print("patched")
else: print("unchanged")
