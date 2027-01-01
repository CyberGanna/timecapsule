#!/usr/bin/env python3
"""Every page: the two-chairs logo (Gabriele, 2026-12-31: "update logo everywhere on the
platform", after settling it on the signed-out home page).

1. The two-chairs mark replaces the two-bubble mark wherever it stands (header, footer,
   sign-in, sign-up, Live Table, Admin, Invite, Trust meter, the real app pages). It is the
   mark of the brand identity document: two identical chairs, teal and violet mirrored,
   the violet back in front of the teal back, the teal seat in front of the violet one.
   The two dots are real holes, so any background shows through.
2. "society" is two points bigger: half the size of "sitdown" (was .413), its letters a
   little closer (.7251em, was .9678em) so its ink is still exactly as wide as "sitdown".
3. The chairs fit the height of the words: from the top of sitdown's tall letters down to
   the line society stands on, which is 1.2437 x the size of "sitdown" (and 502:420 wide).

The wordmark is 1.2em of the text around it on most pages, so the mark is sized in em
(1.4924em high); the places where the wordmark has its own size get their own line in
STYLE. chairs-logo/check.js measures every logo on every page against rule 3.

It replaces landing-chairs/patch.py (the home page trial). PDFs, slides and old mock-ups
(manifesto/, presentations/, profile-options/, logo/, conv-calm/) keep their logo.

Idempotent. Re-run after rebuilding any page, after sitdown-logo/ and landing-sitdown/,
before lang-dormant/ and fouc/ (then landing-share/build.py for the home page).
  python3 chairs-logo/patch.py            # every page in the repository
  python3 chairs-logo/patch.py <file>...  # given files
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = ("manifesto", "presentations", "profile-options", "logo", "conv-calm",
        "sitdownsociety", "node_modules")
OLD = re.compile(r"<svg([^>]*)viewBox=\"0 -6 110 82\"(?:(?!</svg>).)*</svg>", re.S)
CHAIR = ("M0 141C0 63.1 63.1 0 141 0C218.9 0 282 63.1 282 141L282 222C325.1 222 360 256.9 360 300"
         "L360 420L284 420L284 294L76 294L76 420L0 420Z")
HOLE = "M185 141a44 44 0 1 0-88 0a44 44 0 1 0 88 0Z"
BODY = (
    ' viewBox="0 0 502 420" aria-hidden="true" fill-rule="evenodd">'
    '<path fill="#534BFC" transform="translate(502 0) scale(-1 1)" d="' + CHAIR + HOLE + '"/>'
    '<path fill="#00B0CB" d="' + CHAIR + HOLE + '"/>'
    '<path fill="#534BFC" d="M245.59 222A141 141 0 1 1 476.41 222ZM405 141a44 44 0 1 0-88 0a44 44 0 1 0 88 0Z"/>'
    "</svg>"
)
WORDMARK = 'class="sds"'
MARK = "tc-chairs"
# H = mark height over the size of "sitdown", W = its width; G = gap over the same size
H, W, G = 1.2437, 1.4865, .5353


def px(size):
    return "width:%.2fpx!important;height:%.2fpx!important" % (W * size, H * size)


STYLE = (
    '<style id="' + MARK + '">'
    "html body span.sds i{font-size:.5em!important;letter-spacing:.7251em!important;"
    "margin:-.1907em -.7251em 0 .0163em!important}"
    # default: the wordmark is 1.2em of the logo's text
    "html body svg.sdc{width:%.4fem!important;height:%.4fem!important;flex:none}" % (W * 1.2, H * 1.2)
    + "html body #tch .tch-logo svg.sdc{" + px(23) + "}"
    "html body #tch .tch-logo{gap:12.3px}"
    "html body .tcf-logo{gap:9.6px}"
    # Live Table bar (wordmark 21px), the call picture on home page A (21.6px), the real app (23px, 24px)
    + "html body .tc-logo svg.sdc{" + px(21) + "}"
    + "html body .lch svg.sdc{" + px(21.6) + "}"
    + "html body .app .logo svg.sdc{" + px(24) + "}"
    + "html body .app .top .logo svg.sdc{" + px(23) + "}"
    "</style>"
)


def swap(m):
    cls = re.search(r'class="([^"]*)"', m.group(1))
    names = (cls.group(1) + " sdc") if cls else "sdc"
    return '<svg class="' + names + '"' + BODY


def patch(rel):
    p = os.path.join(ROOT, rel)
    with open(p, encoding="utf8") as f:
        s = o = f.read()
    if WORDMARK not in s:
        return
    s = OLD.sub(swap, s)
    s = re.sub(r'<style id="' + MARK + r'">.*?</style>', "", s, flags=re.S)
    m = re.search(r"<head(\s[^>]*)?>", s)
    if m and m.start() < s.find(WORDMARK):
        # first thing in the head: some pages close their head late, after the header
        at = m.end()
    else:  # a fragment, or a page whose only <head> is inside a template: just before the first logo
        first = s.find(WORDMARK)
        at = max(s.rfind("<a ", 0, first), s.rfind("<div", 0, first))
        if at < 0:
            at = first
    s = s[:at] + STYLE + s[at:]
    if s != o:
        with open(p, "w", encoding="utf8") as f:
            f.write(s)
    print(rel, "changed" if s != o else "already done", s.count('sdc"'), "mark(s)")


if __name__ == "__main__":
    files = sys.argv[1:]
    if not files:
        os.chdir(ROOT)
        files = sorted(f for f in glob.glob("**/*.html", recursive=True)
                       if f.split(os.sep)[0] not in SKIP)
    for rel in files:
        patch(rel)
