#!/usr/bin/env python3
"""Old tags that are not table topics are folded into the 16 topics (Gabriele 2026-12-28: "yes, fix all"):
  Climate -> Science & Tech, Technology -> Science & Tech, Design -> Art & Design, Memoir -> Books & Films.
Conversations (topic row, counts, subtopics, cover pictures), Profile, the table page and sign-up.
Run after topic-rename/patch.py. Idempotent. The home page's own "Find a table" chips are not touched here."""
import os, re, json, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOLD = {"Climate": "Science & Tech", "Technology": "Science & Tech", "Design": "Art & Design", "Memoir": "Books & Films"}

def key(k): return k if re.fullmatch(r"[A-Za-z_]\w*", k) else json.dumps(k)

def merge_obj(s, name, how):
    """NAME={a:1,"b c":[..]} written as a JS object of numbers or string lists: fold the old keys into the new ones."""
    m = re.search(r'\b%s=\{([^{}]*)\}' % name, s)
    if not m: return s
    items = re.findall(r'(?:"([^"]+)"|([A-Za-z_]\w*)):(\[[^\]]*\]|\d+)', m.group(1))
    d = {}
    for q, u, v in items: d[q or u] = json.loads(v)
    if not any(k in d for k in FOLD): return s
    for old, new in FOLD.items():
        if old not in d: continue
        v = d.pop(old)
        d[new] = how(d.get(new), v)
    out = ",".join("%s:%s" % (key(k), json.dumps(v, ensure_ascii=False, separators=(",", ":"))) for k, v in d.items())
    return s[:m.start(1)] + out + s[m.end(1):]

def tags(m):
    """A list of plain words that holds an old tag: swap it, and say each topic once. Dictionary entries ("key":[...]) are left alone."""
    if m.group(1): return m.group(0)
    try: a = json.loads(m.group(2))
    except Exception: return m.group(0)
    if not all(isinstance(x, str) for x in a) or not any(x in FOLD for x in a): return m.group(0)
    b = list(dict.fromkeys(FOLD.get(x, x) for x in a))
    sep = ", " if '", "' in m.group(2) else ","
    return "[" + sep.join(json.dumps(x, ensure_ascii=False) for x in b) + "]"

def patch(s):
    s = merge_obj(s, "SIZE", lambda a, b: (a or 0) + b)
    s = merge_obj(s, "SUBS", lambda a, b: (a or []) + [x for x in b if x not in (a or [])])
    for old, new in FOLD.items():
        s = s.replace('"%s/' % old, '"%s/' % new)                                             # cover keys "Climate/Cities"
        s = re.sub(r'((?:"topic"|\btopic|\btheme):\s*)"%s"' % old, r'\1"%s"' % new, s)            # a conversation's or table's topic
        s = re.sub(r'data-(th|q|t|topic)="%s"' % old, lambda m: m.group(0).replace(old, new), s)
    s = s.replace('Design:"Craft"', 'Design:"Art & Design"')                                   # sign-up: where a book's tag leads
    s = re.sub(r'("\s*:\s*)?(\["[^\[\]{}]{0,400}"\])', tags, s)
    return s

if __name__ == "__main__":
    files = subprocess.run(['grep', '-rlE', 'Climate|Memoir|"Design"|Design:|Technology', '--include=*.html', '--include=*.js', '--exclude-dir=node_modules',
                            '--exclude-dir=.wrangler', '--exclude-dir=.git', '.'], cwd=ROOT, capture_output=True, text=True).stdout.split()
    for rel in sorted(files):
        rel = rel[2:]
        if rel.startswith(("profile-options/", "topics-more/", "topic-sport/", "topic-rename/", "landing/", "host-steps/", "emails/", "presentations/")): continue
        p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read(); n = patch(s)
        if n != s: open(p, 'w', encoding='utf8').write(n); print(rel)
