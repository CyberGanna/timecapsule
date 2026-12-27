"""Profile, Conversations tab: the owner no longer sees the intro line "Content from your tables, saved
and organized by topic. Every conversation can be revisited and picked up again." (Gabriele
2026-12-26: "Do we need this copy? ... This is a bit confusing."). The list starts right under the tabs.
A visitor still sees their own line ("Transcripts and notes from Gregory's tables, by topic. Ask to
join the next round of any of them."), because it tells them what they can do.
All widths. Idempotent, marker tc-proflean. ORDER after a rebuild of Profile v2: after its other
patches, before lang-dormant/ and fouc/.
  python3 profile-lean/patch.py
"""
import os, re
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'profile', 'timecapsule-profile-v2.html')
CSS = "body:not(.visitor) #p-lb .lbintro{display:none!important}"
s = open(P, encoding='utf-8').read()
s = re.sub(r'<!--tc-proflean-->.*?<!--/tc-proflean-->\n?', '', s, flags=re.S)
i = s.rindex('</body>')
s = s[:i] + '<!--tc-proflean--><style id="tc-proflean">' + CSS + '</style><!--/tc-proflean-->\n' + s[i:]
open(P, 'w', encoding='utf-8').write(s); print('patched profile v2')
