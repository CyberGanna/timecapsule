#!/usr/bin/env python3
"""Conversations page: inspiring pictures and real faces (Gabriele, 2026-12-12).

- Covers: every sample conversation gets its own Unsplash picture, chosen for
  its subject (COVERS); the generated ones draw from a few per subtopic
  (SUBS, else TOPICS). Pictures are hotlinked from images.unsplash.com at the size the
  card needs, so the page no longer carries the nine embedded sample pictures.
- Faces: each sample person gets a real Unsplash portrait (FACES), laid over
  the drawn face. If a portrait fails to load it removes itself and the drawn
  face shows. Names without a portrait keep the drawn face.
- Phones still show no cover pictures (conv-cover/ rule); faces are real there too.

Idempotent, marker "tc-realfaces". Run after conv-cover/, card-feedback/ and
card-quote/, before fouc/.
"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["help/live-pages/discussions.html"]
# conversation id -> Unsplash photo id
COVERS = {
 "phenomenology": "1444703686981-a3abbc4d4fe3",  # one person under the Milky Way
 "repair-ethics": "1530124566582-a618bc2615dc",  # worn pliers on a rack
 "faith": "1438032005730-c779502df39b",          # stained glass at night
 "wind": "1532601224476-15c79f2f7a51",           # turbines on rolling green
 "nuclear": "1507413245164-6160d8298b31",        # plasma filaments
 "road-trips": "1469854523086-cc02fe5d8800",     # yellow van, red rock
 "trains": "1474487548417-781cb71495f3",         # freight train in a bend
 "homes": "1519710164239-da123dc03ef4",          # white table, one plant
 "room-home": "1511379938547-c1f69419868d",      # lived-in room with guitars
 "fix-it": "1452860606245-08befc0ff44b",         # tools on a teal bench
 "listening": "1458560871784-56d23406c091",      # needle on a record
 "octopus": "1545671913-b89ac1b4ac10",           # octopus
 "grandparents": "1461360370896-922624d12aa1",   # boxes of old portraits
 "heat": "1473580044384-7ba9967e16a0",           # dunes under a white sun
 "museums": "1554907984-15263bfd63bd",           # red gallery wall
 "silence": "1558591710-4b4a1ae0f04d",           # white folds
 "chairs": "1506439773649-6e0eb8cfb237",         # one wooden chair on grass
 "stars": "1614728894747-a83421e2b9c9",          # Mars
 "letters": "1455390582262-044cdead277a",        # fountain pen on a letter
 "forest": "1448375240586-882707db888b",         # forest in mist
 "where-home": "1446776877081-d282a0f896e2",     # Earth through the station window
 "happiness-skill": "1465146344425-f00d5f5c8f07",# poppies in tall grass
 "green-nuclear": "1473341304170-971dccb5ac1e",  # pylons at dusk
}
# topic/subtopic -> pictures the generated sample conversations draw from
SUBS = {
 "Philosophy/Free will": [
  "1500530855697-b586d89ba3ee",
  "1519817914152-22d216bb9170",
  "1490730141103-6cac27aaab94"
 ],
 "Philosophy/Ethics": [
  "1542601906990-b4d3fb778b09",
  "1505664194779-8beaceb93744"
 ],
 "Philosophy/Phenomenology": [
  "1444703686981-a3abbc4d4fe3",
  "1507413245164-6160d8298b31"
 ],
 "Philosophy/Mind": [
  "1545987796-200677ee1011",
  "1519791883288-dc8bd696e667"
 ],
 "Philosophy/Meaning": [
  "1465146344425-f00d5f5c8f07",
  "1508672019048-805c876b67e2"
 ],
 "Philosophy/Time": [
  "1461360370896-922624d12aa1",
  "1473580044384-7ba9967e16a0"
 ],
 "Philosophy/Stoicism": [
  "1505664194779-8beaceb93744",
  "1454496522488-7a8e488e8606"
 ],
 "Philosophy/Humour": [
  "1550684848-fac1c5b4e853",
  "1547826039-bfc35e0f1ea8"
 ],
 "Philosophy/Happiness": [
  "1465146344425-f00d5f5c8f07",
  "1490730141103-6cac27aaab94"
 ],
 "Science/Minds": [
  "1545671913-b89ac1b4ac10",
  "1544552866-d3ed42536cfd"
 ],
 "Science/Space": [
  "1462331940025-496dfbfc7564",
  "1541873676-a18131494184",
  "1614728894747-a83421e2b9c9",
  "1446776811953-b23d57bd21aa"
 ],
 "Science/Brain": [
  "1507413245164-6160d8298b31",
  "1545987796-200677ee1011"
 ],
 "Science/Evolution": [
  "1544552866-d3ed42536cfd",
  "1545671913-b89ac1b4ac10",
  "1448375240586-882707db888b"
 ],
 "Science/Physics": [
  "1532094349884-543bc11b234d",
  "1504333638930-c8787321eee0",
  "1531366936337-7c912a4589a7"
 ],
 "Science/Sleep": [
  "1519681393784-d120267933ba",
  "1419242902214-272b3f66ee7a"
 ],
 "History/Memory": [
  "1461360370896-922624d12aa1",
  "1447069387593-a5de0862481e"
 ],
 "History/Letters": [
  "1455390582262-044cdead277a",
  "1447069387593-a5de0862481e"
 ],
 "History/Family": [
  "1461360370896-922624d12aa1",
  "1519791883288-dc8bd696e667"
 ],
 "History/Empires": [
  "1566127444979-b3d2b654e3d7",
  "1554907984-15263bfd63bd",
  "1505664194779-8beaceb93744"
 ],
 "History/Cities": [
  "1449824913935-59a10b8d2000",
  "1480714378408-67cf0d13bc1b"
 ],
 "History/Maps": [
  "1524661135-423995f22d0b",
  "1526778548025-fa2f459cd5c1",
  "1488646953014-85cb44e25828"
 ],
 "Music/Listening": [
  "1458560871784-56d23406c091",
  "1511379938547-c1f69419868d"
 ],
 "Music/Silence": [
  "1558591710-4b4a1ae0f04d",
  "1518837695005-2083093ee35b"
 ],
 "Music/Songwriting": [
  "1510915361894-db8b60106cb1",
  "1507838153414-b4b713384a76"
 ],
 "Music/Rhythm": [
  "1514320291840-2e0a9bf2a9ae",
  "1504609813442-a8924e83f76e"
 ],
 "Music/Jazz": [
  "1485579149621-3123dd979885",
  "1520523839897-bd0b52f945a0",
  "1511671782779-c97d3d27a1d4"
 ],
 "Music/Lullabies": [
  "1520523839897-bd0b52f945a0",
  "1519681393784-d120267933ba"
 ],
 "Climate/Cities": [
  "1473580044384-7ba9967e16a0",
  "1477959858617-67f85cf4f1df"
 ],
 "Climate/Forests": [
  "1448375240586-882707db888b",
  "1418065460487-3e41a6c84dc5",
  "1441974231531-c6227db76b6e"
 ],
 "Climate/Oceans": [
  "1505142468610-359e7d316be0",
  "1559827260-dc66d52bef19",
  "1439405326854-014607f694d7"
 ],
 "Climate/Food": [
  "1416879595882-3373a0480b5b",
  "1500382017468-9049fed747ef"
 ],
 "Climate/Policy": [
  "1542601906990-b4d3fb778b09",
  "1470071459604-3b5ec3a7fe05"
 ],
 "Energy/Wind": [
  "1532601224476-15c79f2f7a51",
  "1466611653911-95081537e5b7"
 ],
 "Energy/Nuclear": [
  "1507413245164-6160d8298b31",
  "1473341304170-971dccb5ac1e"
 ],
 "Energy/Solar": [
  "1497435334941-8c899ee9e8e9",
  "1508514177221-188b1cf16e9d",
  "1509391366360-2e959784a276"
 ],
 "Energy/Grid": [
  "1473341304170-971dccb5ac1e",
  "1451187580459-43490279c0fa"
 ],
 "Travel/Road trips": [
  "1469854523086-cc02fe5d8800",
  "1500530855697-b586d89ba3ee",
  "1509316785289-025f5b846b35"
 ],
 "Travel/Slow travel": [
  "1474487548417-781cb71495f3",
  "1476514525535-07fb3b4ae5f1"
 ],
 "Travel/Walking": [
  "1503220317375-aaad61436b1b",
  "1447752875215-b2761acb3c5d",
  "1441974231531-c6227db76b6e"
 ],
 "Travel/Cities": [
  "1449824913935-59a10b8d2000",
  "1566127444979-b3d2b654e3d7"
 ],
 "Art/Museums": [
  "1554907984-15263bfd63bd",
  "1518998053901-5348d3961a04"
 ],
 "Art/Painting": [
  "1579783902614-a3fb3927b6a5",
  "1541961017774-22349e4a1262",
  "1513364776144-60967b0f800f"
 ],
 "Art/Photography": [
  "1488646953014-85cb44e25828",
  "1490730141103-6cac27aaab94"
 ],
 "Art/Street art": [
  "1547826039-bfc35e0f1ea8",
  "1557672172-298e090bd0f1",
  "1518640467707-6811f4a6ab73"
 ],
 "Home/Belonging": [
  "1519710164239-da123dc03ef4",
  "1511379938547-c1f69419868d",
  "1470770841072-f978cf4d019e"
 ],
 "Home/Neighbours": [
  "1502672260266-1c1ef2d93688",
  "1506439773649-6e0eb8cfb237"
 ],
 "Home/Rooms": [
  "1493809842364-78817add7ffb",
  "1586023492125-27b2c045efd7",
  "1513694203232-719a280e022f"
 ],
 "Design/Objects": [
  "1503602642458-232111445657",
  "1506439773649-6e0eb8cfb237",
  "1586023492125-27b2c045efd7"
 ],
 "Design/Typography": [
  "1455390582262-044cdead277a",
  "1516979187457-637abb4f9353"
 ],
 "Design/Spaces": [
  "1518998053901-5348d3961a04",
  "1555041469-a586c61ea9bc",
  "1519710164239-da123dc03ef4"
 ],
 "Religion/Faith": [
  "1438032005730-c779502df39b",
  "1508672019048-805c876b67e2"
 ],
 "Religion/Ritual": [
  "1519791883288-dc8bd696e667",
  "1493225457124-a3eb161ffa5f"
 ],
 "Religion/Sacred texts": [
  "1519791883288-dc8bd696e667",
  "1481627834876-b7833e8f5570"
 ],
 "Craft/Repair": [
  "1530124566582-a618bc2615dc",
  "1452860606245-08befc0ff44b",
  "1504148455328-c376907d081c"
 ],
 "Craft/Woodwork": [
  "1506439773649-6e0eb8cfb237",
  "1504148455328-c376907d081c"
 ],
 "Craft/Sewing": [
  "1452860606245-08befc0ff44b",
  "1513364776144-60967b0f800f"
 ]
}
TOPICS = {
 "Philosophy": [
  "1444703686981-a3abbc4d4fe3",
  "1454496522488-7a8e488e8606",
  "1461360370896-922624d12aa1",
  "1465146344425-f00d5f5c8f07",
  "1473580044384-7ba9967e16a0",
  "1490730141103-6cac27aaab94",
  "1500530855697-b586d89ba3ee",
  "1504609813442-a8924e83f76e",
  "1505664194779-8beaceb93744",
  "1507413245164-6160d8298b31",
  "1508672019048-805c876b67e2",
  "1519791883288-dc8bd696e667",
  "1542601906990-b4d3fb778b09",
  "1545987796-200677ee1011",
  "1547826039-bfc35e0f1ea8",
  "1550684848-fac1c5b4e853"
 ],
 "Science": [
  "1419242902214-272b3f66ee7a",
  "1446776811953-b23d57bd21aa",
  "1448375240586-882707db888b",
  "1462331940025-496dfbfc7564",
  "1504333638930-c8787321eee0",
  "1507413245164-6160d8298b31",
  "1519681393784-d120267933ba",
  "1531366936337-7c912a4589a7",
  "1532094349884-543bc11b234d",
  "1541873676-a18131494184",
  "1544552866-d3ed42536cfd",
  "1545671913-b89ac1b4ac10",
  "1545987796-200677ee1011",
  "1614728894747-a83421e2b9c9"
 ],
 "History": [
  "1447069387593-a5de0862481e",
  "1449824913935-59a10b8d2000",
  "1455390582262-044cdead277a",
  "1461360370896-922624d12aa1",
  "1480714378408-67cf0d13bc1b",
  "1488646953014-85cb44e25828",
  "1505664194779-8beaceb93744",
  "1519791883288-dc8bd696e667",
  "1524661135-423995f22d0b",
  "1526778548025-fa2f459cd5c1",
  "1554907984-15263bfd63bd",
  "1566127444979-b3d2b654e3d7"
 ],
 "Music": [
  "1458560871784-56d23406c091",
  "1485579149621-3123dd979885",
  "1504609813442-a8924e83f76e",
  "1507838153414-b4b713384a76",
  "1510915361894-db8b60106cb1",
  "1511379938547-c1f69419868d",
  "1511671782779-c97d3d27a1d4",
  "1514320291840-2e0a9bf2a9ae",
  "1518837695005-2083093ee35b",
  "1519681393784-d120267933ba",
  "1520523839897-bd0b52f945a0",
  "1558591710-4b4a1ae0f04d"
 ],
 "Climate": [
  "1416879595882-3373a0480b5b",
  "1418065460487-3e41a6c84dc5",
  "1439405326854-014607f694d7",
  "1441974231531-c6227db76b6e",
  "1448375240586-882707db888b",
  "1470071459604-3b5ec3a7fe05",
  "1473580044384-7ba9967e16a0",
  "1477959858617-67f85cf4f1df",
  "1500382017468-9049fed747ef",
  "1505142468610-359e7d316be0",
  "1542601906990-b4d3fb778b09",
  "1559827260-dc66d52bef19"
 ],
 "Energy": [
  "1451187580459-43490279c0fa",
  "1466611653911-95081537e5b7",
  "1473341304170-971dccb5ac1e",
  "1497435334941-8c899ee9e8e9",
  "1507413245164-6160d8298b31",
  "1508514177221-188b1cf16e9d",
  "1509391366360-2e959784a276",
  "1532601224476-15c79f2f7a51"
 ],
 "Travel": [
  "1441974231531-c6227db76b6e",
  "1447752875215-b2761acb3c5d",
  "1449824913935-59a10b8d2000",
  "1469854523086-cc02fe5d8800",
  "1474487548417-781cb71495f3",
  "1476514525535-07fb3b4ae5f1",
  "1500530855697-b586d89ba3ee",
  "1503220317375-aaad61436b1b",
  "1509316785289-025f5b846b35",
  "1566127444979-b3d2b654e3d7"
 ],
 "Art": [
  "1488646953014-85cb44e25828",
  "1490730141103-6cac27aaab94",
  "1513364776144-60967b0f800f",
  "1518640467707-6811f4a6ab73",
  "1518998053901-5348d3961a04",
  "1541961017774-22349e4a1262",
  "1547826039-bfc35e0f1ea8",
  "1554907984-15263bfd63bd",
  "1557672172-298e090bd0f1",
  "1579783902614-a3fb3927b6a5"
 ],
 "Home": [
  "1470770841072-f978cf4d019e",
  "1493809842364-78817add7ffb",
  "1502672260266-1c1ef2d93688",
  "1506439773649-6e0eb8cfb237",
  "1511379938547-c1f69419868d",
  "1513694203232-719a280e022f",
  "1519710164239-da123dc03ef4",
  "1586023492125-27b2c045efd7"
 ],
 "Design": [
  "1455390582262-044cdead277a",
  "1503602642458-232111445657",
  "1506439773649-6e0eb8cfb237",
  "1516979187457-637abb4f9353",
  "1518998053901-5348d3961a04",
  "1519710164239-da123dc03ef4",
  "1555041469-a586c61ea9bc",
  "1586023492125-27b2c045efd7"
 ],
 "Religion": [
  "1438032005730-c779502df39b",
  "1481627834876-b7833e8f5570",
  "1493225457124-a3eb161ffa5f",
  "1508672019048-805c876b67e2",
  "1519791883288-dc8bd696e667"
 ],
 "Craft": [
  "1452860606245-08befc0ff44b",
  "1504148455328-c376907d081c",
  "1506439773649-6e0eb8cfb237",
  "1513364776144-60967b0f800f",
  "1530124566582-a618bc2615dc"
 ]
}
# sample person -> Unsplash portrait (Amara, Omar, Priya, Elena are the landing page's)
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
# Conversations that keep the picture they had before (Gabriele 2026-12-12: "Leave previous
# picture" on the featured box): index into conv-cover/pictures.json, embedded as before.
KEEP = {"free-will": 6}
PICS = json.load(open(os.path.join(ROOT, "conv-cover", "pictures.json")))
COVERS.update({k: PICS[v] for k, v in KEEP.items()})
CSS = """<style id="tc-realfaces">
.fc span,.dp .hhost .hav{position:relative}
img.rf{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
</style>"""
JS = ("/*tc-realfaces*/const CVONE=%s,CVSUB=%s,CVTOP=%s,RFACE=%s,UNS='https://images.unsplash.com/photo-';"
      "function cvPic(d,big){let h=0;for(const ch of String(d.id))h=(h*31+ch.charCodeAt(0))>>>0;const t=CVSUB[d.topic+'/'+d.sub]||CVTOP[d.topic]||CVTOP.Philosophy;if(CVONE[d.id]&&CVONE[d.id].slice(0,5)=='data:')return CVONE[d.id];"
      "return UNS+(CVONE[d.id]||t[h%%t.length])+(big?'?w=1200&h=900':'?w=600&h=520')+'&fit=crop&q=70&auto=format'}"
      "const avDrawn=av;av=function(n){const f=RFACE[n];return avDrawn(n)+(f?'<img class=\"rf\" src=\"'+UNS+f+'?w=128&h=128&fit=crop&crop=faces&q=80&auto=format\" alt=\"\" loading=\"lazy\" referrerpolicy=\"no-referrer\" onerror=\"this.remove()\">':'')};")
OLD = re.compile(r"/\*tc-convcover\*/const CVPIC=\[.*?\];function cvPic\(d\)\{.*?return CVPIC\[h%CVPIC\.length\]\}", re.S)
FEAT_A = "<div class=\"cvbg\"><img src=\"'+cvPic(d)+'\" alt=\"\">"
FEAT_B = "<div class=\"cvbg\"><img src=\"'+cvPic(d,1)+'\" alt=\"\" referrerpolicy=\"no-referrer\">"
CARD_A = "<img src=\"'+cvPic(d)+'\" alt=\"\" loading=\"lazy\">"
CARD_B = "<img src=\"'+cvPic(d)+'\" alt=\"\" loading=\"lazy\" referrerpolicy=\"no-referrer\">"
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if "tc-realfaces" in s:
        continue
    assert len(OLD.findall(s)) == 1, rel
    for a in (FEAT_A, CARD_A):
        assert s.count(a) == 1, (rel, a)
    js = JS % (json.dumps(COVERS), json.dumps(SUBS), json.dumps(TOPICS), json.dumps(FACES))
    s = OLD.sub(lambda m: "/*tc-convcover*/" + js, s)
    s = s.replace(FEAT_A, FEAT_B).replace(CARD_A, CARD_B)
    k = s.index("</head>") if "</head>" in s else s.index("<script")
    s = s[:k] + CSS + s[k:]
    open(p, "w", encoding="utf8").write(s)
    print("patched", rel)
