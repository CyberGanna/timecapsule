"""Suggestions on Create a table never make a backed (pledge) table.
The "Asked for" group stays in the page but hidden, so only the
create.html#asked=<title> entry (Host it / bell) picks and locks it."""
import sys
OLD_A = "return '<div class=\"sgg\">Asked for</div>'+TCI_ASKED.map("
NEW_A = "return '<div hidden data-tci-askedgrp><div class=\"sgg\">Asked for</div>'+TCI_ASKED.map("
OLD_B = ".join(\"\")+'<div class=\"sgg\">Suggestions</div>';"
NEW_B = ".join(\"\")+'<div class=\"sgg\">Suggestions</div></div>';"
for f in sys.argv[1:]:
    s = open(f).read()
    if "data-tci-askedgrp" in s:
        print(f, "already"); continue
    if OLD_A not in s:
        print(f, "no asked menu"); continue
    assert s.count(OLD_A) == 1 and s.count(OLD_B) == 1, f
    s = s.replace(OLD_A, NEW_A).replace(OLD_B, NEW_B)
    open(f, "w").write(s); print(f, "patched")
