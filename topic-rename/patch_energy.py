#!/usr/bin/env python3
"""Energy is folded into Science & Tech (Gabriele 2026-12-28: "fold it in"). 15 table topics.
Tables, conversations, people's interests, books and films, notifications and the home page move under
Science & Tech; Energy leaves the topic lists, colours and icons. Dictionary entries stay (harmless).
Run after topic-rename/patch.py, patch_fold.py and patch_home.py, then pictures/build.py and app/build.py.
Safe to run twice."""
import os, re, json, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import patch_fold as pf
pf.FOLD = {"Energy": "Science & Tech"}
OLD, NEW, NEWH, COL = "Energy", "Science & Tech", "Science &amp; Tech", "#8BE38B"
SKIP = ("profile-options/", "topics-more/", "topic-sport/", "topic-rename/", "tables-phone-v2/", "tables-apple/", "emails/",
        "presentations/", "node_modules/", "landing/timecapsule-home.html", "pictures/list.js")
LANDING = ("landing/body.html", "landing/sitdown-home.html", "landing/timecapsule-landing.html", "landing/timecapsule-landing-artifact.html")
KEEP_HOME = ["Organic chemistry: how reactions really work", "Green technology versus nuclear: what should power our future?",
             "Are phones making us lonelier?", "Home batteries: are they worth it yet?", "Do we really need to go to Mars?",
             "Cities without cars: dream or plan?"]

def sections(s):
    """My universe lists: {n:"Energy",c:"#..",b:[[..],[..]]} joins the Science & Tech section, or takes its name."""
    for q, sep in (('"', " "), ("", "")):
        k = lambda name: '%sn%s:%s"%s"' % (q, q, sep, name)
        pat = re.compile(r'\{%s,%s%sc%s:%s"(#\w+)",%s%sb%s:%s\[(\[.*?\])\]\},?\s*' % (re.escape(k(OLD)), sep, q, q, sep, sep, q, q, sep), re.S)
        while True:
            m = pat.search(s)
            if not m: break
            # the Science & Tech section of the same list, looking near this one
            a = max(0, m.start() - 6000); b = min(len(s), m.end() + 6000)
            t = re.compile(r'(\{%s,.{0,40}?b%s:%s\[)(\[.*?\])(\]\})' % (re.escape(k(NEW)), q, sep), re.S)
            hit = None
            for h in t.finditer(s, a, b): hit = h; break
            if hit and not (hit.start() < m.end() and m.start() < hit.end()):
                rows = m.group(2); join = "," + sep
                if hit.start() > m.start():
                    s = s[:hit.end(2)] + join + rows + s[hit.end(2):]; s = s[:m.start()] + s[m.end():]
                else:
                    s = s[:m.start()] + s[m.end():]; s = s[:hit.end(2)] + join + rows + s[hit.end(2):]
                s = re.sub(r',(\s*)\]', r'\1]', s) if False else s
            else:
                s = s[:m.start()] + m.group(0).replace(k(OLD), k(NEW)).replace(m.group(1), COL) + s[m.end():]
    return s

def keyed_lists(s):
    """"Energy": [...] beside "Science & Tech": [...] (films by topic, cover pictures): the rows join the Science & Tech list."""
    pat = re.compile(r'"%s":(\s*)\[((?:\[[^\[\]]*\]|"[^"\[\]]*"|[\s,])*)\],?\s*' % OLD)
    out = s; pos = 0
    while True:
        m = pat.search(out, pos)
        if not m: break
        body = m.group(2).strip()
        if re.fullmatch(r'"[^"]*",\s*"[^"]*"(,\s*"[^"]*")?', body) and not re.search(r'\d{10}', body):   # a dictionary entry: keep
            pos = m.end(); continue
        t = re.compile(r'("%s":\s*\[)((?:\[[^\[\]]*\]|"[^"\[\]]*"|[\s,])*)(\])' % re.escape(NEW))
        hit = None
        for h in t.finditer(out, max(0, m.start() - 20000), min(len(out), m.end() + 20000)): hit = h; break
        if not hit:
            out = out[:m.start()] + m.group(0).replace('"%s":' % OLD, '"%s":' % NEW, 1) + out[m.end():]; pos = m.start() + 5; continue
        join = ", " if m.group(1) else ","
        tail = out[m.end():]; head = out[:m.start()]
        if m.group(0).rstrip().endswith("]") and head.rstrip().endswith(","): head = head.rstrip()[:-1]   # last entry: take the comma before it
        if hit.start() > m.start():
            off = len(head) - m.end()
            out = head + tail; e = hit.end(2) + off
        else:
            out = head + tail; e = hit.end(2)
        out = out[:e] + (join if hit.group(2).strip() else "") + body + out[e:]
        pos = 0
    return out

def arrays(m):
    if m.group(1): return m.group(0)
    try: a = json.loads(m.group(2))
    except Exception: return m.group(0)
    if not all(isinstance(x, str) for x in a) or OLD not in a: return m.group(0)
    b = [x for x in a if x != OLD] if NEW in a else [NEW if x == OLD else x for x in a]
    sep = ", " if '", "' in m.group(2) else ","
    return "[" + sep.join(json.dumps(x, ensure_ascii=False) for x in b) + "]"

def home(s):
    """Home page "Find a table": Energy's sample tables move under Science & Tech, which keeps six."""
    a = s.find("\n    %s:[[" % OLD)
    if a < 0: return s
    a += 5; b = s.index("]]", a) + 2
    rows = s[a + len(OLD) + 2:b - 1]
    s = s[:a] + s[b:].lstrip(",").lstrip("\n").lstrip(" ")
    k = '\n    "%s":[[' % NEW; c = s.index(k) + len(k) - 1; d = s.index("]]", c) + 1
    allrows = re.findall(r"\[[^\[\]]*\[[^\[\]]*\][^\[\]]*\]", s[c:d] + "," + rows)
    keep = [r for t in KEEP_HOME for r in allrows if "'" + t + "'" in r]
    assert len(keep) == len(KEEP_HOME), len(keep)
    s = s[:c] + ",\n      ".join(keep) + s[d:]
    s, n = re.subn(r'<button type="button" class="lf-tag" data-q="%s" aria-pressed="false"><i></i><span>%s</span></button>' % (OLD, OLD), "", s)
    assert n == 1
    return re.sub(r'"%s": \[\d+, \d+, \d+\], ' % OLD, "", s)

def patch(s, rel=""):
    if rel in LANDING: s = home(s)
    s = pf.merge_obj(s, "SIZE", lambda a, b: (a or 0) + b)
    for name in ("SUBS", "SUB"):
        s = pf.merge_obj(s, name, lambda a, b: (a or []) + [x for x in b if x not in (a or [])])
    s = sections(s)
    s = keyed_lists(s)
    # out of the topic definitions: colours and icons
    s = re.sub(r'\b%s:\s?"#[0-9A-Fa-f]{6}",\s?' % OLD, "", s)
    s = re.sub(r',\s?%s:\s?"#[0-9A-Fa-f]{6}"(?=\})' % OLD, "", s)
    s = re.sub(r'"%s": "#[0-9A-Fa-f]{6}", ' % OLD, "", s)
    s = re.sub(r"\b%s:'<[^']*',\s*" % OLD, "", s)
    s = s.replace(",'%s:#F5D38F'" % OLD, "")
    s = s.replace('"%s/' % OLD, '"%s/' % NEW)
    # a conversation's own colour follows its topic
    m = re.search(r'"topic": "%s",(?: "sub": "[^"]*",)? "title": "[^"]*", "col": "(#\w+)"' % re.escape(NEW), s)
    if m: s = re.sub(r'("topic": "%s",(?: "sub": "[^"]*",)? "title": "[^"]*", "col": )"#\w+"' % OLD, lambda x: x.group(1) + '"%s"' % m.group(1), s)
    # lists of topic words, then every other place the word stands alone as a value
    s = re.sub(r'("\s*:\s*)?(\["[^\[\]{}]{0,600}"\])', arrays, s)
    s = re.sub(r'"%s"(?!\s*:)' % OLD, '"%s"' % NEW, s)
    s = re.sub(r"'%s'(?!\s*:)" % OLD, "'%s'" % NEW, s)
    # written straight into the page
    s = re.sub(r'style="--c:#[0-9A-Fa-f]{6}">%s</span>' % OLD, 'style="--c:%s">%s</span>' % (COL, NEWH), s)
    s = re.sub(r'<i style="--c:#[0-9A-Fa-f]{6}"></i>%s<span>' % OLD, '<i style="--c:%s"></i>%s<span>' % (COL, NEWH), s)
    for a, b in (("<i>%s</i>", "<i>%s</i>"), ("<span>%s</span>", "<span>%s</span>"), ("<small>%s · ", "<small>%s · ")):
        s = s.replace(a % OLD, b % NEWH)
    s = s.replace("· %s table'" % OLD, "· %s table'" % NEW)
    # tidy: a sample person's interests that were never table topics, and colours of tags that no longer exist
    s = s.replace('<span style="--c:${T.Books}">Books</span><span style="--c:${T.Psychology}">Psychology</span>',
                  '<span style="--c:#FFA8A8">Books &amp; Films</span><span style="--c:#9BE7C4">Wellbeing</span>')
    s = s.replace('<i style="background:${T.Books}"></i>Books</span><span><i style="background:${T.Psychology}"></i>Psychology</span>',
                  '<i style="background:#FFA8A8"></i>Books &amp; Films</span><span><i style="background:#9BE7C4"></i>Wellbeing</span>')
    s = re.sub(r'\b(?:Climate|Design):"#[0-9A-Fa-f]{6}",', "", s)
    s = re.sub(r'"(?:Climate|Design)": "#[0-9A-Fa-f]{6}", ', "", s)
    return s

if __name__ == "__main__":
    files = subprocess.run(['grep', '-rlE', r'\bEnergy\b|Psychology|Climate|Design:', '--include=*.html', '--include=*.js', '--exclude-dir=node_modules',
                            '--exclude-dir=.wrangler', '--exclude-dir=.git', '.'], cwd=ROOT, capture_output=True, text=True).stdout.split()
    for rel in sorted(files):
        rel = rel[2:]
        if rel.startswith(SKIP) or rel.startswith(("server/", "functions/", "app/")): continue
        p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read(); n = patch(s, rel)
        if n != s: open(p, 'w', encoding='utf8').write(n); print(rel)
