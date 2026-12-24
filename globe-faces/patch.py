#!/usr/bin/env python3
"""Globe (World + landing hero): real portraits and "Host <name>" (Gabriele, 2026-12-14).

- Every sample person on the globe gets a real portrait (Unsplash, hotlinked),
  the same one as on the Tables and Conversations pages where the person exists
  there. The portrait is drawn inside the avatar's own svg, over the drawn
  face, so sizes and shapes stay; if it does not load the drawn face shows.
- The listening headline and the details card say "Host Yuki", not "with Yuki".

Idempotent, marker "tc-globe-faces". Run after globe-direct/, before fouc/.
"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["world/timecapsule-world.html", "landing/world-base.html",
         "landing/timecapsule-landing.html", "landing/timecapsule-landing-artifact.html"]
FACES = {
 # same portraits as tables-faces/ and conv-faces/
 "Gregory": "1545167622-3a6ac756afa4", "Gabriele": "1500648767791-00dcc994a43e", "You": "1500648767791-00dcc994a43e",
 "Lena": "1508214751196-bcfd4ca60f91", "Tom": "1506277886164-e25aa3f4ef7f", "Ana": "1531123897727-8f129e1688ce",
 "Sofia": "1580489944761-15a19d654956", "Marco": "1547425260-76bcadfb4f2c", "Nikos": "1568602471122-7832951cc4c5",
 "Lea": "1544005313-94ddf0286df2", "Ines": "1607746882042-944635dfe10e", "Jonas": "1463453091185-61582044d556",
 "Maya": "1548142813-c348350df52b", "Yuki": "1534528741775-53994a69daeb", "Kofi": "1566492031773-4f4e44671857",
 "Mia": "1520813792240-56fc4a3765a7", "Elif": "1531746020798-e6953c6e8e04", "David": "1542909168-82c3e7fdca5c",
 "Amara": "1614174756993-80e8a9ca854b", "Omar": "1758874574397-e56dfcfc116d", "Priya": "1767607740661-05e668190cdc",
 "Elena": "1758686254563-5c5ab338c8b9",
 # people who only appear on the globe
 "Amina": "1573497019940-1c28c88b4f3e", "Arjun": "1595152772835-219674b2a8a6", "Aroha": "1544725176-7c40e5a71c5e",
 "Ava": "1494790108377-be9c29b29330", "Camila": "1567532939604-b6b5b0db2604", "Chidi": "1531384441138-2736e62e0919",
 "Chloé": "1499952127939-9bbf5af6c51c", "Diego": "1507003211169-0a1dd7228f2d", "Erik": "1570295999919-56ceb5ecca61",
 "Freja": "1546961329-78bef0414d7c", "Grace": "1438761681033-6461ffad8d80", "Hafiz": "1557862921-37829c790f19",
 "Hannah": "1525134479668-1bee5c7c6845", "Jordan": "1507591064344-4c6ce005b128", "João": "1527980965255-d3b416303d12",
 "Layla": "1488426862026-3ee34a7d66df", "Liam": "1535713875002-d1d0cf377fde", "Linh": "1601412436009-d964bd02edbc",
 "Lucía": "1529626455594-4ff0802cfb7e", "Marcus": "1531427186611-ecfd6d936c79", "Mateo": "1541647376583-8934aaf3448a",
 "Mei": "1573496359142-b8d87734a5a2", "Minji": "1628157588553-5eeea00af15c", "Noah": "1633332755192-727a05c4013d",
 "Rafaela": "1487412720507-e7ab37603c6f", "Ramon": "1492562080023-ab3db95bfbce", "Siobhan": "1489424731084-a5d8b219a5bb",
 "Siti": "1542206395-9feb3edaa68d", "Thabo": "1521119989659-a83eee488004", "Valentina": "1618835962148-cf177563c6c0",
 "Wei": "1596075780750-81249df16d19", "Youssef": "1506794778202-cad84cf45f1d",
}
# The globe also makes up tables from a list of first names (NAMES in the page).
# Those people get a portrait from a pool, by gender, in list order, so a
# made-up table rarely shows the same picture twice.
WOMEN = set("Aiko Aisha Alba Amara Anouk Aya Bea Carmen Clara Dara Ebru Elena Emma Esra Fatima Fiona Hana Ines Ingrid Leila Lin Mara Maya Mira Nadia Nia Noor Pia Rania Rosa Ruth Sana Sara Seo-yeon Shira Simone Tess Valeria Vera Wanjiru Xin Yara Zainab Zara Zeynep Ama Dina Gia Ilse Juno Ola Priyanka Tala Uma Wen Zola".split())
NAMES = "Aiko Aisha Alba Alejandro Ali Amara Anders Andrei Anouk Arash Aya Bea Bilal Bruno Carmen Chen Clara Dara Dmitri Ebru Eitan Elena Emeka Emma Enzo Esra Fatima Felix Fiona Hana Hassan Ines Ingrid Isaac Ivan Jae Jamal Javier Jin Joon Kai Kemal Kenji Kiran Lars Leila Leo Lin Lucas Luis Malik Mara Mateus Maya Mehmet Mira Nadia Nia Nikolai Noor Olu Oscar Pablo Paolo Pia Rafael Rania Ravi Rosa Ruth Sami Sana Sara Seo-yeon Shira Simone Sipho Sven Tariq Tess Tomás Valeria Vera Wanjiru Xin Yara Yusuf Zainab Zara Zeynep Ama Bo Cyrus Dina Eli Femi Gia Ilse Juno Kofi Lior Milan Nils Ola Priyanka Quinn Reza Soren Tala Uma Vik Wen Yohannes Zola".split()
POOL_W = ["1485893086445-ed75865251e0", "1500917293891-ef795e70e1f6", "1509967419530-da38b4704bc6", "1517841905240-472988babdf9",
          "1524504388940-b1c1722653e1", "1542596768-5d1d21f1cf98", "1554151228-14d9def656e4", "1586297135537-94bc9ba060aa",
          "1614283233556-f35b0c801ef1", "1502685104226-ee32379fefbe", "1589156280159-27698a70f29e"]
POOL_M = ["1472099645785-5658abf4ff4e", "1504257432389-52343af06ae3", "1519085360753-af0119f7cbe7", "1519345182560-3f2917c472ef",
          "1522075469751-3a6694fb2f61", "1528892952291-009c663ce843", "1530268729831-4b0b9e170218", "1539571696357-5a69c17a67c6",
          "1543610892-0b1f7e6d8ac1", "1545996124-0501ebae84d0", "1548372290-8d01b6c8e78c", "1552058544-f2b08422138a",
          "1558203728-00f45181dd84", "1560250097-0b93528c311a", "1564564321837-a57b7070ac4f", "1599566150163-29194dcaad36",
          "1607990281513-2c110a25bd8c"]
_W = set("Lena Ana Sofia Lea Ines Maya Yuki Mia Elif Amara Priya Elena Amina Aroha Ava Camila Chloé Freja Grace Hannah Layla Linh Lucía Mei Minji Rafaela Siobhan Siti Valentina".split())
for _n, _f in list(FACES.items()):
    if _n in ("You",): continue
    (POOL_W if _n in _W else POOL_M).append(_f)
_i = {True: 0, False: 0}
for _n in NAMES:
    if _n in FACES: continue
    _w = _n in WOMEN; _p = POOL_W if _w else POOL_M
    FACES[_n] = _p[_i[_w] % len(_p)]; _i[_w] += 1
A = "function face(n){if(P[n])return av(n);"
B = ("/*tc-globe-faces*/const GFACE=%s;"
     "function face(n){const f=GFACE[n],s=faceDrawn(n);return f?s.replace('</svg>','<image href=\"https://images.unsplash.com/photo-'+f+'?w=128&h=128&fit=crop&crop=faces&q=80&auto=format\" width=\"64\" height=\"64\" preserveAspectRatio=\"xMidYMid slice\"/></svg>'):s}"
     "function faceDrawn(n){if(P[n])return av(n);") % json.dumps(FACES, ensure_ascii=False, separators=(",", ":"))
WITH = [
 ("<span> · </span><span>with</span> <b data-noi18n>${T.p[0][0]}</b>", "<span> · </span><span>Host</span> <b data-noi18n>${T.p[0][0]}</b>"),
 ('<div class="m">with <b>${T.p[0][0]}</b>', '<div class="m"><span>Host</span> <b>${T.p[0][0]}</b>'),
]
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if "tc-globe-faces" in s:
        print("already", rel); continue
    assert s.count(A) == 1, (rel, "face")
    s = s.replace(A, B)
    for a, b in WITH:
        assert s.count(a) == 1, (rel, a)
        s = s.replace(a, b)
    open(p, "w", encoding="utf8").write(s)
    print("patched", rel)
