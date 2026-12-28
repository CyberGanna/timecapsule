#!/usr/bin/env python3
"""Three table topics renamed (Gabriele 2026-12-28: "update with these"):
  Art -> Art & Design, Science -> Science & Tech, Work & Tech -> Work & Money.
Rewrites the names wherever the topic list, a table, a tag or a dictionary entry carries them (pages, scripts,
the real sign-up, tables and service). Colours, icons and picture folders stay as they are. Idempotent.
Run it LAST of the topic patches (after topics-more/ and topic-sport/), whenever a page is rebuilt.
Greek is paused: the Greek slot keeps the old word."""
import os, re, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NEW = {"Art": "Art & Design", "Science": "Science & Tech"}
IT_ES = {"Art & Design": ("Arte e design", "Arte y diseño"), "Science & Tech": ("Scienza e tecnologia", "Ciencia y tecnología"),
         "Work & Money": ("Lavoro e denaro", "Trabajo y dinero")}

OLD_IT_ES = {"Art & Design": ("Arte", "Arte"), "Science & Tech": ("Scienza", "Ciencia"), "Work & Money": ("Lavoro e tecnologia", "Trabajo y tecnología")}

def patch(s):
    s = s.replace("Work & Tech", "Work & Money").replace("Work &amp; Tech", "Work &amp; Money").replace("Work%20%26%20Tech", "Work%20%26%20Money")
    for a, b in NEW.items():
        s = re.sub(r'(?<![\w"\'$.&-])%s:(?=\s*["\'`\[\d{])' % a, '"%s":' % b, s)          # object keys: Art:"#FF6F91"
        s = s.replace('"%s"' % a, '"%s"' % b).replace("'%s'" % a, "'%s'" % b)        # strings and attributes
        s = s.replace("'%s:#" % a, "'%s:#" % b).replace("</span>%s</div>" % a, "</span>%s</div>" % b.replace("&", "&amp;"))  # host-steps/mock.html
        s = s.replace('"%s/' % a, '"%s/' % b)                                         # "Science/Space": conversation cover keys
        s = re.sub(r'>%s<(?=/(?:option|button|span|b|i|a|li|td|em|strong|label)>)' % a, '>%s<' % b.replace("&", "&amp;"), s)
    for k, (it, es) in IT_ES.items():                                                 # dictionary entries only: the array must start with the old words
        o = OLD_IT_ES[k]
        s = s.replace('"%s":["%s","%s"' % (k, o[0], o[1]), '"%s":["%s","%s"' % (k, it, es)).replace('"%s": ["%s", "%s"' % (k, o[0], o[1]), '"%s": ["%s", "%s"' % (k, it, es))
    return s

if __name__ == "__main__":
    files = subprocess.run(['grep', '-rlE', 'Languages|Work & Tech|Work &amp; Tech|Science|\\bArt\\b', '--include=*.html', '--include=*.js', '--exclude-dir=node_modules',
                            '--exclude-dir=.wrangler', '--exclude-dir=.git', '.'], cwd=ROOT, capture_output=True, text=True).stdout.split()
    for rel in sorted(files):
        rel = rel[2:]
        if rel.startswith(("profile-options/", "topics-more/", "topic-sport/", "topic-rename/")): continue
        p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read(); n = patch(s)
        if n != s: open(p, 'w', encoding='utf8').write(n); print(rel)
    for rel in ["i18n/dict1.txt", "help/dict-help.txt"]:
        p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read(); add = ""
        for k, (it, es) in IT_ES.items():
            if not re.search(r'^%s\|' % re.escape(k), s, re.M) and rel == "i18n/dict1.txt": add += "%s|%s|%s\n" % (k, it, es)
        if add: open(p, 'a', encoding='utf8').write(("" if s.endswith("\n") else "\n") + add); print(rel)
