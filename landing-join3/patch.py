#!/usr/bin/env python3
"""Landing: three Join buttons, same look and same label (Gabriele 2026-11-30).
Hero (small, understated), after How it works, and the final "Pull up a chair." No sticky button.
Run after globe-join/patch.py and the landing-copy patches. Idempotent."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ONB = '../onboarding/timecapsule-onboarding.html'
BTN = '<a class="lp-join" href="%s" target="_top">Join <span aria-hidden="true">→</span></a>'
CSS = ('<style id="tc-join3">'
       '.lp-join,.hud .cta{display:inline-flex;align-items:center;gap:8px;height:40px;padding:0 18px;border-radius:11px;'
       'background:#17C3C8;color:#0E1430;font-weight:600;font-size:14px;text-decoration:none;box-shadow:none;pointer-events:auto}'
       '.lp-join:hover,.hud .cta:hover{filter:brightness(1.08)}'
       '.lp-steps li.lp-morejoin{display:flex!important;flex-wrap:wrap;align-items:center;gap:14px 28px}'
       '.lp-joinrow{display:flex;justify-content:center;margin-top:44px}'
       '@media (min-width:760px){.lp-end .sub{max-width:none}}'
       '.lp-end .acts a.lp-join,.lp-end .acts a.s{height:40px;padding:0 18px;font-size:14px;box-shadow:none}'
       '</style>')
for rel in ['landing/timecapsule-landing.html', 'landing/timecapsule-landing-artifact.html']:
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p): continue
    s = open(p, encoding='utf-8').read(); t = s
    # bottom: same label and look
    i = t.find('<section class="lp-end"')
    if i > 0:
        j = t.find('</section>', i)
        seg = t[i:j]
        k = seg.find('<a class="p" ')
        if k >= 0:
            e = seg.find('</a>', k) + 4
            href = seg[k:e].split('href="')[1].split('"')[0]
            seg = seg[:k] + BTN % href + seg[e:]
        # Gabriele 2026-12-01: "See today's tables" first, Join second
        a = seg.find('<a class="lp-join" '); b = seg.find('<a class="s" ')
        if b > a >= 0:
            ae = seg.find('</a>', a) + 4; be = seg.find('</a>', b) + 4
            seg = seg[:a] + seg[b:be] + seg[a:ae] + seg[be:]
        t = t[:i] + seg + t[j:]
    # middle: in How it works, on one row with "More on how to use TimeCapsule" (Gabriele 2026-12-01)
    href = ONB
    k = t.find('class="cta" href="')
    if k > 0: href = t[k+18:t.find('"', k+18)]
    t = t.replace('<div class="lp-w lp-joinrow">' + BTN % href + '</div>\n', '')
    i = t.find('<section class="lp-how" id="how"')
    if i > 0 and 'lp-morejoin' not in t:
        j = t.find('</section>', i)
        m = t.find('<li class="more">', i)
        if 0 < m < j:
            e = m + len('<li class="more">')
            t = t[:m] + '<li class="more lp-morejoin">' + BTN % href + t[e:]
    import re as _re
    t = _re.sub(r'<style id="tc-join3">.*?</style>', '', t, flags=_re.S)
    i = t.rfind('</body>'); t = t[:i] + CSS + t[i:]
    if t != s:
        open(p, 'w', encoding='utf-8').write(t); print('patched', rel)
