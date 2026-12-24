#!/usr/bin/env python3
# Phone Tables page: the rest of the week is listed OPEN, no "Tomorrow and this week · N tables" fold
# (Gabriele 2026-12-13: "now that we don't have many tables let's leave it open").
# Idempotent. Re-run after rebuilding help/live-pages/agenda.html (after tables-phone-v2/, before fouc/).
import pathlib
OLD="var open={live:false,soon:false,fold:false}"
NEW="var open={live:false,soon:false,fold:true/*tc-weekopen*/}"
root=pathlib.Path(__file__).resolve().parent.parent
for rel in ("help/live-pages/agenda.html","tables-phone-v2/tp2.js"):
    p=root/rel; s=p.read_text()
    if "tc-weekopen" in s: print(rel,"already patched"); continue
    assert s.count(OLD)==1, rel
    p.write_text(s.replace(OLD,NEW)); print(rel,"patched")
