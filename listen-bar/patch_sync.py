"""Keep the floating Listen in player identical on every page (Gabriele 2026-12-05):
copies listen-bar/bar.css into each page's <style id="tc-lbar-css">. bar.css now also
hides the live caption (no transcription on the floater). Re-runnable; run after
patch.py / patch_table.py and whenever bar.css changes.
Usage: python3 listen-bar/patch_sync.py"""
import pathlib, re
H = pathlib.Path(__file__).resolve().parent; root = H.parent
css = (H / "bar.css").read_text()
for rel in ["help/live-pages/agenda.html", "table-detail/timecapsule-table.html"]:
    f = root / rel; s = f.read_text()
    s2, n = re.subn(r'(<style id="tc-lbar-css">).*?(</style>)', lambda m: m.group(1) + css + m.group(2), s, count=1, flags=re.S)
    f.write_text(s2); print(rel, "synced" if n else "NO PLAYER CSS")
