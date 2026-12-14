#!/usr/bin/env python3
"""Sign-up: the small grey notes (class "fine", e.g. "Your favourites help you
meet people on your wavelength...") are easier to read on phones
(Gabriele, 2026-12-14): 15px regular instead of 13px light, at 640px and below.

Idempotent, marker "tc-fine-phone". Run after the other onboarding patches, before fouc/.
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "onboarding/timecapsule-onboarding.html")
A = ".fine{margin:0;font-size:13px;font-weight:300;color:var(--mute);line-height:1.5}"
s = open(P, encoding="utf8").read()
if "tc-fine-phone" in s:
    print("already")
else:
    assert s.count(A) == 1
    s = s.replace(A, A + "\n/*tc-fine-phone*/@media(max-width:640px){.fine{font-size:15px;font-weight:400;line-height:1.55}}")
    open(P, "w", encoding="utf8").write(s)
    print("patched")
