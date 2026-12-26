#!/usr/bin/env python3
"""Terms and Privacy after "no buying" (Gabriele 2026-12-24): TimeCoins are not sold.
- Terms, TimeCoins: the line "In the future you may be able to buy TimeCoins..." becomes "TimeCoins can't be bought with money."
- Privacy, what we collect: the line about payments for bought TimeCoins is removed.
EN/IT/ES; the new line has its translations in its own small script (tc-noBuy-dict). Greek is paused.
Idempotent. Run after the other legal patches, before lang-dormant/ and fouc/."""
import os, re, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = "In the future you may be able to buy TimeCoins to pay for extra services. Coins you buy never count toward your reputation."
NEW = ("TimeCoins can't be bought with money.", "I TimeCoins non si comprano con il denaro.", "Los TimeCoins no se compran con dinero.")
PAY = "Payments, if you buy TimeCoins in the future: what you bought and when. Card details stay with the payment provider."
# source
p = os.path.join(ROOT, 'legal/content.txt'); s = o = open(p, encoding='utf8').read()
s = re.sub(r'^B\|' + re.escape(OLD) + r'\|.*$', 'B|' + '|'.join(NEW), s, flags=re.M)
s = re.sub(r'^B\|' + re.escape(PAY) + r'\|.*\n', '', s, flags=re.M)
if s != o: open(p, 'w', encoding='utf8').write(s); print('terms:', 'legal/content.txt')
# built page
p = os.path.join(ROOT, 'legal/timecapsule-legal.html'); s = o = open(p, encoding='utf8').read()
s = s.replace('<li>' + OLD + '</li>', '<li>' + NEW[0] + '</li>')
s = re.sub(r'<li>' + re.escape(PAY) + r'</li>\n?', '', s)
if 'id="tc-nobuy-dict"' not in s:
    m = re.search(r'<script id="tc-i18n">.*?</script>', s, flags=re.S)
    tag = ('<script id="tc-nobuy-dict">(function(D,N){if(D)for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,'
           + json.dumps({NEW[0]: [NEW[1], NEW[2], NEW[0]]}, ensure_ascii=False) + ');</script>')
    s = s[:m.end()] + tag + s[m.end():]
if s != o: open(p, 'w', encoding='utf8').write(s); print('terms:', 'legal/timecapsule-legal.html')
