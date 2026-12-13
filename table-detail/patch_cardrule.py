#!/usr/bin/env python3
"""Table page: the table card follows the card rule (Gabriele 2026-12-12: "the table card
has a border, the rest of the cards don't").

- Card: no outline, the one soft shadow, 12px corners, solid #20264A, like the
  Tables and Conversations cards.
- Picture: the sample table shows the same picture as its card on the Tables page.
- Faces: the same real portraits as on the Tables page, drawn inside the avatar
  svg over the drawn face (the drawn face shows if a portrait does not load).

Idempotent, marker "tc-tdrule". Run on the three copies of the Table page after
patch_cardlook.py and the other Table page patches, before fouc/.
"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["table-detail/timecapsule-table.html", "help/live-pages/table.html", "invite/pages/table.html"]
OPEN_PIC = "1545987796-200677ee1011"   # web of threads = "Is free will an illusion?" card (tables-faces/ id 1)
FACES = {
 "Gregory": "1545167622-3a6ac756afa4", "Gabriele": "1500648767791-00dcc994a43e", "You": "1500648767791-00dcc994a43e",
 "Lena": "1508214751196-bcfd4ca60f91", "Tom": "1570295999919-56ceb5ecca61", "Ana": "1494790108377-be9c29b29330",
 "Sofia": "1580489944761-15a19d654956", "Marco": "1506794778202-cad84cf45f1d", "Nikos": "1568602471122-7832951cc4c5",
 "Lea": "1544005313-94ddf0286df2", "Ines": "1607746882042-944635dfe10e", "Jonas": "1599566150163-29194dcaad36",
 "Maya": "1488426862026-3ee34a7d66df", "Yuki": "1534528741775-53994a69daeb", "Kofi": "1566492031773-4f4e44671857",
 "Mia": "1520813792240-56fc4a3765a7", "Elif": "1531746020798-e6953c6e8e04", "David": "1535713875002-d1d0cf377fde",
 "Amara": "1614174756993-80e8a9ca854b", "Omar": "1758874574397-e56dfcfc116d", "Priya": "1767607740661-05e668190cdc",
 "Elena": "1758686254563-5c5ab338c8b9",
}
CSS = ('<style id="tc-tdrule">.tdc{border-radius:12px!important;background:#20264A!important;'
       'box-shadow:0 14px 28px rgba(4,6,20,.5)!important}.tdc::after{border:0!important}</style>')
WRAP = ("/*tc-tdrule*/const RFACE%(k)s=%(f)s,avDrawn%(k)s=av;av=function(n){const f=RFACE%(k)s[n],s=avDrawn%(k)s(n);"
        "return f?s.replace('</svg>','<image href=\"https://images.unsplash.com/photo-'+f+'?w=128&h=128&fit=crop&crop=faces&q=80&auto=format\" "
        "width=\"64\" height=\"64\" preserveAspectRatio=\"xMidYMid slice\"/></svg>'):s};\n")
PIC = re.compile(r'const TD_IMG=\{open:"data:[^"]+"')
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if "tc-tdrule" in s:
        continue
    assert len(PIC.findall(s)) == 1, (rel, "TD_IMG")
    s = PIC.sub('const TD_IMG={open:"https://images.unsplash.com/photo-' + OPEN_PIC + '?w=1120&h=380&fit=crop&q=70&auto=format"', s)
    for k, anchor in (("1", "function av(name){"), ("2", "function av(n){")):
        if s.count(anchor) == 1:
            s = s.replace(anchor, WRAP % {"k": k, "f": json.dumps(FACES)} + anchor)
        else:
            print("  no", anchor, "in", rel)
    k = s.rfind("</body>")
    s = s[:k] + CSS + s[k:] if k >= 0 else s + CSS
    open(p, "w", encoding="utf8").write(s)
    print("patched", rel)
