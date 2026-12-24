"""My tables: no star score on a past table you hosted (Gabriele 2026-12-24, about "7 guests ·
★ 4.8 · 9 TimeCoins": "No rating here"). Guests rate with words (Mind-blowing, Pleasant, Not so
inspiring), so a score out of 5 meant nothing. The line now reads "7 guests · 9 TimeCoins".
Idempotent. Re-run after rebuilding mytables.html, before lang-dormant/ and fouc/.
  python3 no-star/patch.py            (both copies)
  python3 no-star/patch.py <file>
"""
import pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
OLD = "</b> · ★ ${t.score} · <span"
NEW = "</b> · <span"
files = [pathlib.Path(a) for a in sys.argv[1:]] or [root / "help/live-pages/mytables.html", root / "invite/pages/mytables.html"]
for f in files:
    s = f.read_text()
    n = s.count(OLD)
    if n:
        f.write_text(s.replace(OLD, NEW))
    print("no-star", "patched" if n else "already clean", f)
