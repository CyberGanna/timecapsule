#!/usr/bin/env python3
# Gabriele 2026-12-13: the globe listening player's button says "Join on video" (was "Pull up a
# chair"): it tells the listener what changes when they press it. The landing's closing heading
# "Pull up a chair." is NOT touched. IT "Entra in video", ES "Únete por vídeo"; Greek paused, so
# the Greek entry keeps the old text. Re-run after rebuilding World or the landing. Idempotent.
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['world/timecapsule-world.html', 'landing/world-base.html', 'landing/timecapsule-landing.html',
         'landing/timecapsule-landing-artifact.html']
OLD = '<a class="lb-chair" href="#" target="_top">Pull up a chair</a>'
NEW = '<a class="lb-chair" href="#" target="_top">Join on video</a>'
ENT = '"Join on video":["Entra in video","Únete por vídeo","Πάρε μια καρέκλα"],'
for rel in FILES:
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p): continue
    s = open(p, encoding='utf-8').read(); o = s
    s = s.replace(OLD, NEW)
    if '"Join on video"' not in s:
        s = re.sub(r'("Pull up a chair":\s*\[)', lambda m: ENT + m.group(1), s)
    if s != o: open(p, 'w', encoding='utf-8').write(s); print('patched', rel)
    else: print('unchanged', rel)
