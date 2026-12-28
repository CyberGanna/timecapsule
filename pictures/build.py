#!/usr/bin/env python3
"""Writes pictures/list.js from the picture folders (one folder per table topic).
The pictures are from Unsplash (credits.csv in each folder) and served by us.
Run it after adding, removing or replacing a picture."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent
TOPICS = {"Philosophy": "philosophy", "Religion": "religion", "Home": "home", "Craft": "craft", "Energy": "energy",
          "Travel": "travel", "Science & Tech": "science", "History": "history", "Society": "society", "Wellbeing": "wellbeing",
          "Books & Films": "books", "Work & Money": "work", "Languages": "languages", "Art & Design": "art", "Music": "music", "Sport": "sport"}
# Never picked automatically: the Olympic rings are protected by law, whatever the photo licence says
# (waiting for the owner's decision).
SKIP = {"1712112810390-a3c3977a6e2d", "1664748055808-63ce8bfbc59f", "1568569262750-70c6fc9af773", "1755019859320-eaf4199fb370"}
files = {topic: [p.stem for p in sorted((ROOT / d).glob("*.webp")) if p.stem not in SKIP] for topic, d in TOPICS.items()}
js = """/* Table pictures, one set per topic. Built by pictures/build.py: do not edit by hand.
 * SDSPics.url(topic, key) gives the same picture every time for the same table. */
window.SDSPics = (function () {
  var DIR = %s, FILES = %s;
  var at = function (topic, i) { return "/pictures/" + DIR[topic] + "/" + FILES[topic][i] + ".webp"; };
  return { all: function (topic) { return (FILES[topic] || []).map(function (x, i) { return at(topic, i); }); }, random: function (topic, not) {   /* "Change picture": another one of the topic's, at random */
    var f = FILES[topic]; if (!f || !f.length) return null;
    var i = Math.floor(Math.random() * f.length);
    return at(topic, i) === not ? at(topic, (i + 1) %% f.length) : at(topic, i);
  }, url: function (topic, key) {
    var f = FILES[topic]; if (!f || !f.length) return null;
    var h = 2166136261, s = String(key);
    for (var i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619) >>> 0;
    return at(topic, h %% f.length);
  } };
})();
""" % (json.dumps(TOPICS), json.dumps(files, separators=(",", ":")))
(ROOT / "list.js").write_text(js, encoding="utf-8")
print("list.js", len(js), "bytes;", sum(map(len, files.values())), "pictures")
