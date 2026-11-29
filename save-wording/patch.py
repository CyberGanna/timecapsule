#!/usr/bin/env python3
"""After the table, guest view (Gabriele 2026-11-29): "Gregory will save “…” as a Conversation.
Choose how you appear in it." instead of "… to the conversations on the profile. …".
Idempotent. Rewrites the sentence and its IT/ES/EL translations in the library source, its dicts,
the built page and the shared dicts. Usage: python3 save-wording/patch.py"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = [("to the conversations on the profile. Choose how you appear in it.", "as a Conversation. Choose how you appear in it."),
     ("tra le conversazioni del profilo. Scegli come ci appari.", "come Conversazione. Scegli come ci appari."),
     ("en las conversaciones del perfil. Elige cómo apareces.", "como Conversación. Elige cómo apareces."),
     ("στις συζητήσεις του προφίλ. Διάλεξε πώς εμφανίζεσαι.", "ως Συζήτηση. Διάλεξε πώς εμφανίζεσαι.")]
FILES = ["library/body.html", "library/dict-library.txt", "library/dict-library-el.txt", "library/timecapsule-library.html",
         "i18n/dict-el.txt", "profile/timecapsule-profile.html", "profile/timecapsule-profile-v2.html"]
for rel in FILES:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read(); o = s
    for a, b in R: s = s.replace(a, b)
    if s != o: open(p, 'w', encoding='utf8').write(s); print('patched', rel)
    else: print('unchanged', rel)
