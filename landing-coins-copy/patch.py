#!/usr/bin/env python3
"""Landing How it works, "Recognize good conversations" body (Gabriele 2026-12-01).
Run after landing-copy-v2/v3 patches. Idempotent."""
import os, re, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NEW = "Use TimeCoins to appreciate valuable contributions and recognize the people behind them."
TR = ["Usa i TimeCoins per apprezzare i contributi di valore e riconoscere le persone che ci sono dietro.",
      "Usa los TimeCoins para valorar las aportaciones valiosas y reconocer a las personas que hay detrás.",
      "Χρησιμοποίησε τα TimeCoins για να εκτιμήσεις τις πολύτιμες συνεισφορές και να αναγνωρίσεις τους ανθρώπους πίσω από αυτές."]
RX = re.compile(r'(<h3>Recognize good conversations</h3>\s*<p>)[^<]*(</p>)')
for rel in ['landing/timecapsule-landing.html', 'landing/timecapsule-landing-artifact.html', 'landing/body.html']:
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p): continue
    s = open(p, encoding='utf-8').read()
    t = RX.sub(lambda m: m.group(1) + NEW + m.group(2), s)
    k = json.dumps(NEW, ensure_ascii=False) + ':'
    if 'window.TCI18N_DICT={' in t and k not in t:
        t = t.replace('window.TCI18N_DICT={', 'window.TCI18N_DICT={' + k + json.dumps(TR, ensure_ascii=False) + ',', 1)
    if t != s:
        open(p, 'w', encoding='utf-8').write(t); print('patched', rel)
for rel, line in [('landing/dict-landing.txt', NEW + '|' + TR[0] + '|' + TR[1]), ('i18n/dict-el.txt', NEW + '|' + TR[2])]:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf-8').read()
    if line not in s:
        open(p, 'a', encoding='utf-8').write(('' if s.endswith('\n') else '\n') + line + '\n'); print('added', rel)
