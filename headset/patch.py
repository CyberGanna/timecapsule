"""One icon for Listen in: the headset, everywhere (Gabriele 2026-11-30).
Replaces the old speaker icon on the Tables page rows/cards."""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
OLD = '<path d="M11 5 6 9H3v6h3l5 4z"/><path d="M15.5 8.5a5 5 0 0 1 0 7"/><path d="M18.5 5.5a9 9 0 0 1 0 13"/>'
NEW = '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="5" height="7" rx="2"/><rect x="16" y="14" width="5" height="7" rx="2"/>'
for f in list(root.rglob("*.html")) + [root / "listen-row/patch.py"]:
    if "node_modules" in f.parts or not f.exists(): continue
    s = f.read_text(encoding="utf-8", errors="ignore")
    if OLD in s: f.write_text(s.replace(OLD, NEW), encoding="utf-8"); print("patched", f.relative_to(root))
