"""Pages without a literal <head> tag (bug review 2026-12-14, item 16).
functions/_middleware.js adds the artifact base style ([hidden]{display:none!important}) inside <head>.
Pages that start straight with <style>/<script> (Tables, Conversations, My conversations, Host a table ...)
have no <head> tag, so they never got it: a pop-up closed with the hidden attribute but with its own
display rule could show open. This puts the one needed rule at the top of those files.
(A doctype is NOT added: these pages were tuned in the browser's old layout mode and a doctype moves
things by a few pixels on 8 of 11 pages. Measured 2026-12-14.)
Idempotent, marker "tc-hidden-base". Re-run after rebuilding any of these pages; order does not matter.
  python3 bug-review/patch_hidden.py
"""
import os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
RULE = '<style id="tc-hidden-base">[hidden]:not([hidden=until-found i]){display:none!important}</style>'
n = 0
# served pages only (build fragments such as */body.html have no <head> on purpose)
PAGES = ['aliases/timecapsule-aliases.html', 'onboarding/timecapsule-onboarding.html', 'table-ideas/proposal.html'] + \
        ['help/live-pages/%s.html' % x for x in ('agenda', 'create', 'discussions', 'hosttables', 'myconversations', 'myuniverse')]
for f in PAGES:
    p = os.path.join(ROOT, f); t = open(p, encoding='utf-8').read()
    if re.search(r'<head[\s>]', t, re.I) or 'tc-hidden-base' in t: continue
    m = re.match(r'\s*<!doctype[^>]*>', t, re.I)
    k = m.end() if m else 0
    open(p, 'w', encoding='utf-8').write(t[:k] + RULE + t[k:]); n += 1; print('  ', f)
print('hidden rule added to', n, 'pages')
