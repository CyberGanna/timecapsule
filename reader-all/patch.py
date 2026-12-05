#!/usr/bin/env python3
"""Every saved conversation of Gregory's opens in the new reader: fuller transcripts
with chapters, a short preview and "Read the whole transcript" (like Is free will an illusion?).
Usage: python3 reader-all/patch.py library/timecapsule-library.html
Re-run after rebuilding the library page (after the tc-reader patch, before fouc/)."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
F = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'library', 'timecapsule-library.html')
s = open(F, encoding='utf-8').read()
if '/*tc-reader-all*/' in s:
    print('already patched'); sys.exit(0)
T = {}
for m in ('transcripts_a', 'transcripts_b', 'transcripts_c'):
    T.update(__import__(m).T)

i = s.find('var D={"byId"') + 6
D, end = json.JSONDecoder().raw_decode(s[i:])

def stamp(sec):
    return '%d:%02d' % (sec // 60, sec % 60)

CH = {}
for key, (mins, rows) in T.items():
    rid, ri = key.split('/'); ri = int(ri)
    old = D['byId'][rid]['rounds'][ri]['tx']
    texts = [r[1] for r in rows if r[0] != '#']
    for l in old:
        if l[1] and l[2] not in texts:
            raise SystemExit('missing original line in %s: %s' % (key, l[2]))
    lines, chapters = [], []
    for r in rows:
        if r[0] == '#':
            chapters.append([len(lines), r[1]])
        else:
            lines.append(r)
    durs = [4 + len(t.split()) / 2.5 if who else 120 for who, t in lines]
    total = sum(d for (who, _), d in zip(lines[:-1], durs[:-1]) if who)
    fixed = sum(d for (who, _), d in zip(lines, durs) if not who)
    scale = (mins * 60 - 30 - fixed) / total
    t, tx = 3.0, []
    for (who, text), d in zip(lines, durs):
        tx.append([stamp(int(t)), who, text])
        t += d * (scale if who else 1)
    old_json = json.dumps(old)
    assert s.count(old_json) == 1, key
    s = s.replace(old_json, json.dumps(tx), 1)
    CH[key] = chapters

anchor = 'var CH={"free-will/2":'
assert anchor in s
s = s.replace(anchor, '/*tc-reader-all*/var CH=Object.assign(%s,{"free-will/2":' % json.dumps(CH, ensure_ascii=False), 1)
# close the Object.assign: the original literal ends with ']]};' right after the free-will/2 list
k = s.find('/*tc-reader-all*/var CH=')
e = s.find(']]};', k)
s = s[:e] + ']]});' + s[e + 4:]
open(F, 'w', encoding='utf-8').write(s)
print('patched', F, len(T), 'rounds')
