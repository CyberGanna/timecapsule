#!/usr/bin/env python3
"""Tables page cards: better pictures and real people (Gabriele, 2026-12-12).

- Every sample table gets its own Unsplash picture chosen for its subject
  (TBLPIC, by table id), hotlinked at card size; list rows show the same
  picture small. A table the visitor creates
  in the session keeps the picture they picked.
- Every sample person gets the same real portrait as on Conversations. The
  portrait is drawn inside the avatar's own svg, over the drawn face, so every
  place that shows a face keeps its size and shape; if the portrait does not
  load the drawn face shows.

Idempotent, marker "tc-tblfaces". Run after card-v2/, table-card-shadow/,
picture-edge/ and the other Tables page patches, before fouc/.
"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["help/live-pages/agenda.html", "invite/pages/agenda.html"]
# table id -> Unsplash photo id
TBLPIC = {
 1: "1545987796-200677ee1011",  # web of threads
 2: "1532601224476-15c79f2f7a51",  # turbines on rolling green
 3: "1497435334941-8c899ee9e8e9",  # solar field from above
 16: "1554907984-15263bfd63bd",  # red gallery wall
 17: "1470770841072-f978cf4d019e",  # cabin on a mountain lake
 18: "1462331940025-496dfbfc7564",  # nebula
 19: "1452860606245-08befc0ff44b",  # tools on a teal bench
 20: "1465146344425-f00d5f5c8f07",  # poppies in tall grass
 21: "1446776811953-b23d57bd21aa",  # Earth and clouds from orbit
 22: "1524661135-423995f22d0b",  # old wall map
 14: "1469854523086-cc02fe5d8800",  # yellow van, red rock
 15: "1438032005730-c779502df39b",  # stained glass at night
 4: "1545671913-b89ac1b4ac10",  # octopus
 5: "1519791883288-dc8bd696e667",  # book full of lights
 6: "1474487548417-781cb71495f3",  # freight train in a bend
 7: "1530124566582-a618bc2615dc",  # worn pliers on a rack
 8: "1505664194779-8beaceb93744",  # marble busts in a library
 9: "1519710164239-da123dc03ef4",  # white table, one plant
 10: "1461360370896-922624d12aa1",  # boxes of old portraits
 11: "1473580044384-7ba9967e16a0",  # dunes under a white sun
 12: "1473341304170-971dccb5ac1e",  # pylons at dusk
 13: "1513364776144-60967b0f800f",  # brushes and paint
 30: "1505142468610-359e7d316be0",  # wave meeting sand, from above
 31: "1508672019048-805c876b67e2",  # sitting at the end of a dock
 32: "1524995997946-a1c2e315a42f",  # curved library
 33: "1507413245164-6160d8298b31",  # plasma filaments
 34: "1455390582262-044cdead277a",  # fountain pen on a letter
 35: "1579783902614-a3fb3927b6a5",  # Dutch flower painting
 36: "1511379938547-c1f69419868d",  # room with guitars
}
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
JS = ("/*tc-tblfaces*/const TBLPIC=%s,RFACE=%s,UNS='https://images.unsplash.com/photo-';"
      "function tblU(t,sm){return (t&&!t._new&&TBLPIC[t.id])?UNS+TBLPIC[t.id]+(sm?'?w=160&h=160':'?w=760&h=320')+'&fit=crop&q=70&auto=format':null}"
      "function tblPic(t){return tblU(t)||(t.img!=null?IMGS[t.img]:CCPOOL[(CCIMG[t.id]??t.id)%%CCPOOL.length])}"
      "const avDrawn=av;av=function(n){const f=RFACE[n],s=avDrawn(n);return f?s.replace('</svg>','<image href=\"'+UNS+f+'?w=128&h=128&fit=crop&crop=faces&q=80&auto=format\" width=\"64\" height=\"64\" preserveAspectRatio=\"xMidYMid slice\"/></svg>'):s};\n")
ANCHOR = "function av(name){"
MUST = [("(t.img!=null?IMGS[t.img]:CCPOOL[(CCIMG[t.id]??t.id)%CCPOOL.length])", "tblPic(t)")]
MAY = [
 ("const src=t.img!=null?IMGS[t.img]:P?P[k%P.length]:null;", "const src=tblU(t)||(t.img!=null?IMGS[t.img]:P?P[k%P.length]:null);"),
 ("var src=t.src||null;try{", "var src=t.src||(typeof tblU===\"function\"?tblU(t):null);try{"),
]
THUMB_A = '${t.img!=null?`<img src="${IMGS[t.img]}" alt="">`:TICON[t.theme]?'
THUMB_B = '${tblU(t,1)?`<img src="${tblU(t,1)}" alt="">`:t.img!=null?`<img src="${IMGS[t.img]}" alt="">`:TICON[t.theme]?'
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if "tc-tblfaces" in s:
        continue
    assert s.count(ANCHOR) == 1, (rel, "av")
    # small square pictures (list rows, seats picture): same picture as the card
    s = s.replace(THUMB_A, THUMB_B)
    # the invite copy of the page has cards without a picture: faces only there
    for a, b in MUST + MAY:
        if s.count(a) == 1:
            s = s.replace(a, b)
        else:
            print("  skipped", rel, a[:30])
    s = s.replace(ANCHOR, JS % (json.dumps(TBLPIC), json.dumps(FACES)) + ANCHOR)
    open(p, "w", encoding="utf8").write(s)
    print("patched", rel)
