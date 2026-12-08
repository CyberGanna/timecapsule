#!/usr/bin/env python3
"""Table page: every table is filmed (Karim 2026-12-08: no Video recording switch), and the transcript
line says it is made only if the table preserves the conversation.
Usage: python3 preserve-vote/patch_table.py table-detail/timecapsule-table.html (before fouc/). Idempotent."""
import sys, json
P = (sys.argv[1:] or ["table-detail/timecapsule-table.html"])[0]
s = open(P, encoding="utf-8").read()
OLD_TR = '<dd>${t.transcript?"Kept":"Not kept"}<span>${t.transcript?"Afterwards, everyone chooses to appear as themselves or anonymously.":"Nothing is recorded or written down."}</span></dd>'
NEW_TR = '<dd>Only if the table preserves it<span>When it ends, the people who sat decide whether the conversation is preserved.</span></dd>'
OLD_V = '${t.video?`<div>${I.cam}<div><dt>Video recording</dt><dd>This table is recorded<span>If you choose Anonymous, you\'re not in the video.</span></dd></div></div>`:""}'
NEW_V = '<div>${I.cam}<div><dt>Video recording</dt><dd>Every table is filmed<span>If you choose Anonymous, you\'re not in the video.</span></dd></div></div>'
if NEW_V not in s:
    assert s.count(OLD_TR) == 1 and s.count(OLD_V) == 1
    s = s.replace(OLD_TR, NEW_TR).replace(OLD_V, NEW_V)
D = {"Only if the table preserves it": ["Solo se il tavolo la preserva", "Solo si la mesa la preserva"],
     "When it ends, the people who sat decide whether the conversation is preserved.": ["Alla fine, chi si è seduto decide se preservare la conversazione.", "Al terminar, quienes se sentaron deciden si se preserva la conversación."],
     "Every table is filmed": ["Ogni tavolo viene filmato", "Todas las mesas se graban en vídeo"]}
k = "window.TCI18N_DICT={"
for en, v in D.items():
    key = json.dumps(en, ensure_ascii=False) + ":"
    if key not in s:
        s = s.replace(k, k + key + json.dumps(v, ensure_ascii=False) + ",", 1)
open(P, "w", encoding="utf-8").write(s)
print("preserve-vote table: patched", P)
