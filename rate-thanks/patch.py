#!/usr/bin/env python3
"""Rate & tip "Thanks for your feedback" step: calmer spacing, gold coin glow, softer summary (Karim 2026-12-08:
"fix spacing and make it a bit better looking. Not busy though"). CSS only, no new copy.
Usage: python3 rate-thanks/patch.py [files]. Default: rate-tip page + My tables (both copies). Idempotent; run before fouc/."""
import re, sys
CSS = """<style id="tc-rate-thanks">
.step.thanks{padding-top:28px!important;padding-bottom:12px;gap:0!important;display:grid!important;justify-items:center;text-align:center}
.step.thanks .badge{width:76px;height:76px;background:radial-gradient(closest-side,rgba(242,193,78,.22),rgba(242,193,78,0) 100%)!important;border:0!important;margin:0 0 26px!important}
.step.thanks .badge svg{width:60px;height:60px;filter:drop-shadow(0 6px 18px rgba(242,193,78,.28))}
.step.thanks h2{font-size:24px!important;line-height:1.2;margin:0 0 8px!important;letter-spacing:-.005em}
.step.thanks #thanksline{font-size:15px;color:var(--mute,#A9B0D6);margin:0 0 28px!important}
.step.thanks .summary{max-width:440px;padding:6px 20px!important;border-radius:16px;background:rgba(255,255,255,.03)!important}
.step.thanks .summary div{padding-block:16px!important;font-size:15px;align-items:baseline}
.step.thanks .summary div:last-child{border-bottom:0!important}
.step.thanks .summary span{color:var(--mute,#A9B0D6)}
.step.thanks .summary b{font-weight:600;text-align:right}
.step.thanks .summary div:last-child b{color:#F2C14E}
</style>"""
FILES = sys.argv[1:] or ["rate-tip/timecapsule-rate-tip.html","help/live-pages/mytables.html","invite/pages/mytables.html"]
for F in FILES:
    s = open(F, encoding="utf-8").read()
    s = re.sub(r'<style id="tc-rate-thanks">.*?</style>', "", s, flags=re.S)
    i = s.rfind("</body>"); s = s[:i] + CSS + s[i:]
    open(F, "w", encoding="utf-8").write(s); print("rate-thanks:", F)
