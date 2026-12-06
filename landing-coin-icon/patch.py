#!/usr/bin/env python3
"""Landing How it works step "Recognize good conversations": icon = a gold line-drawn TimeCoin (rim, dotted inner ring, clock hands)
in the same size and stroke style as the other step icons (Gabriele 2026-12-06: "smaller and more stylized"). Gabriele 2026-12-06. Run after landing-ideas-alive (before fouc/). Idempotent."""
import pathlib
R = pathlib.Path(__file__).resolve().parent.parent
L = R / 'landing'
OLD = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4.6"/></svg></span><h3>Recognize good conversations'
NEW = ('<svg class="lp-coin" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/>'
       '<circle cx="12" cy="12" r="6.4" stroke-width="1.1" stroke-dasharray="1.2 1.6"/>'
       '<path d="M12 8.2V12l2.8 1.7"/></svg></span><h3>Recognize good conversations')
import re
FULL = re.compile(r'<svg class="lp-coin" viewBox="0 0 40 40".*?</svg></span><h3>Recognize good conversations', re.S)
# Gold tile for the coin step (same tint family as its icon, like the others); the last step moves to teal so two gold tiles don't sit side by side.
CSS = ('<style id="lp-coin-css">ol.lp-steps li:nth-child(3) .ic{background:var(--tint-g);color:#E2AC3C}'
       'ol.lp-steps li:nth-child(4) .ic{background:var(--tint-t);color:var(--tea)}</style>')
for f in ['body.html', 'timecapsule-landing.html', 'timecapsule-landing-artifact.html']:
    p = L / f; s = p.read_text(encoding='utf-8'); o = s
    s = s.replace(OLD, NEW); s = FULL.sub(NEW, s)
    s = re.sub(r'<style id="lp-coin-css">.*?</style>', CSS, s)
    if 'id="lp-coin-css"' not in s and 'class="lp-coin"' in s:
        i = s.find('</head>')
        s = s[:i] + CSS + s[i:] if i >= 0 else CSS + s
    if s != o: p.write_text(s, encoding='utf-8'); print('patched', f)
