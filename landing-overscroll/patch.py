"""Landing (Gabriele 2026-11-30): no bounce past the footer, so the globe never shows under it
(the trackpad rubber-band revealed the fixed globe). Idempotent (marker tc-noover). Re-run after rebuilding the landing."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or ['landing/timecapsule-landing.html', 'landing/timecapsule-landing-artifact.html']
CSS = '<style id="tc-noover">html,body{overscroll-behavior-y:none}</style>'
for rel in FILES:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    if 'id="tc-noover"' in s: print('unchanged', rel); continue
    s = s.replace('</head>', CSS + '</head>', 1); open(p, 'w', encoding='utf8').write(s); print('patched', rel)
