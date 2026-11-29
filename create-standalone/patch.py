"""Create a table page: never show the old built-in Tables listing (Gabriele 2026-11-29: "delete that page").
Going Back past the form, or anything that would close the form, goes to the real Tables page (agenda.html).
Idempotent (marker tc-nolist).
"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, 'help/live-pages/create.html')
h = open(F, encoding='utf8').read()
if 'tc-nolist' in h: print('already applied'); sys.exit()
old = 'function showPage(on,push=true){\n'
if h.count(old) != 1: sys.exit('anchor')
h = h.replace(old, old + '  /*tc-nolist*/if(!on){top.location.replace((window.TCI18N?TCI18N.u:(x=>x))("agenda.html"));return}\n')
open(F, 'w', encoding='utf8').write(h); print('done')
