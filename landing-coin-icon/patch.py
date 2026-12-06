#!/usr/bin/env python3
"""Landing How it works step "Recognize good conversations": icon = the product's gold TimeCoin
(same drawing as the #coin symbol on the TimeCoins page). Gabriele 2026-12-06. Run after landing-ideas-alive (before fouc/). Idempotent."""
import pathlib
R = pathlib.Path(__file__).resolve().parent.parent
L = R / 'landing'
OLD = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4.6"/></svg></span><h3>Recognize good conversations'
NEW = ('<svg class="lp-coin" viewBox="0 0 40 40" aria-hidden="true"><defs><linearGradient id="lpcg" x1="0" y1="0" x2="1" y2="1">'
       '<stop offset="0" stop-color="#F9DA74"/><stop offset="1" stop-color="#F0C858"/></linearGradient></defs>'
       '<circle cx="20" cy="20" r="19.2" fill="#E2AC3C" stroke="#B07A1C" stroke-width="1.4"/>'
       '<circle cx="20" cy="20" r="17.6" fill="none" stroke="#FFE38A" stroke-width="1.6" stroke-dasharray="1 1.4"/>'
       '<circle cx="20" cy="20" r="15.2" fill="url(#lpcg)" stroke="#B07A1C" stroke-width="1.1"/>'
       '<circle cx="20" cy="20" r="12.4" fill="none" stroke="#C98F22" stroke-opacity=".6" stroke-width=".9"/>'
       '<path d="M20 12V20L25.5 23.2" fill="none" stroke="#9A6614" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
       '<circle cx="20" cy="20" r="1.8" fill="#9A6614"/></svg></span><h3>Recognize good conversations')
CSS = '<style id="lp-coin-css">.lp-steps .ic svg.lp-coin{width:30px;height:30px;stroke:none}</style>'
for f in ['body.html', 'timecapsule-landing.html', 'timecapsule-landing-artifact.html']:
    p = L / f; s = p.read_text(encoding='utf-8'); o = s
    s = s.replace(OLD, NEW)
    if 'id="lp-coin-css"' not in s and 'class="lp-coin"' in s:
        i = s.find('</head>')
        s = s[:i] + CSS + s[i:] if i >= 0 else CSS + s
    if s != o: p.write_text(s, encoding='utf-8'); print('patched', f)
