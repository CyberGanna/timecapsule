#!/usr/bin/env python3
"""Profile UNIVERSE ? card text (Gabriele 2026-11-30) + translations. Idempotent."""
import json, re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
OLD = "Every book and film that moved you finds its orbit here, by topic. Together they map how you think, and help you meet people on your wavelength."
NEW = "Every book and film that moved you finds a place in your universe. Together, they map how you think and help you meet people on your wavelength."
D = {NEW: ["Ogni libro e film che ti ha emozionato trova un posto nel tuo universo. Insieme, mostrano come pensi e ti aiutano a incontrare persone sulla tua lunghezza d'onda.",
           "Cada libro y película que te conmovió encuentra un lugar en tu universo. Juntos, muestran cómo piensas y te ayudan a conocer gente en tu misma onda.",
           "Κάθε βιβλίο και ταινία που σε συγκίνησε βρίσκει μια θέση στο σύμπαν σου. Μαζί, δείχνουν πώς σκέφτεσαι και σε βοηθούν να γνωρίσεις ανθρώπους στο ίδιο μήκος κύματος."],
     "Books, Films": ["Libri, Film", "Libros, Películas", "Βιβλία, Ταινίες"]}
for f in ['profile/timecapsule-profile-v2.html', 'profile-options/option-a9.html', 'profile-options/a9.js']:
    p = R / f; s = p.read_text(encoding='utf-8'); o = s
    s = s.replace(OLD, NEW)
    m = re.search(r'window\.TCI18N_DICT=(\{.*?\});\n', s, re.S)
    if m:
        d = json.loads(m.group(1).replace('<\\/', '</'))
        if any(k not in d for k in D):
            d.update(D)
            s = s[:m.start(1)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + s[m.end(1):]
    if s != o: p.write_text(s, encoding='utf-8'); print('patched', f)
p = R / 'i18n/dict-el.txt'; s = p.read_text(encoding='utf-8')
add = ''.join(f'{k}|{v[2]}\n' for k, v in D.items() if '\n' + k + '|' not in s)
if add: p.write_text(s.rstrip('\n') + '\n' + add, encoding='utf-8'); print('dict-el +')
