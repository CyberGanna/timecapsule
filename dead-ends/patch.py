# Dead-ends pass (2026-11-29): fixes found while walking the whole site.
# Safe to re-run (each fix checks whether it is already applied).
# Re-run after rebuilding: Profile v2 (or profile-options/build.py), Tables I hosted
# (library/build_hosttables.py), People, Search (search/build.js), Onboarding, World, landing.
#   python3 dead-ends/patch.py
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def edit(rel, pairs):
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p):
        print('skip (missing)', rel); return
    s = open(p, encoding='utf-8').read(); o = s
    for old, new, done in pairs:
        if done in s:
            continue
        n = s.count(old)
        if n == 0:
            print('  !! not found in', rel, ':', old[:70]); continue
        s = s.replace(old, new)
    if s != o:
        open(p, 'w', encoding='utf-8').write(s); print('patched', rel)
    else:
        print('ok', rel)

# 1. Profile v2 froze in Italian, Spanish and Greek: two observers forced English text
#    ("Feedbacks", the "?" labels) back after the translator changed it, forever.
#    Now they compare with the translated text, so translator and fix agree.
T = "(window.TCI18N&&TCI18N.t?TCI18N.t('%s'):'%s')"
prof_pairs = [
    ("if(t.textContent.trim()!=='Feedbacks'){mo.disconnect();t.textContent='Feedbacks';",
     "if(t.textContent.trim()!==" + T % ('Feedbacks', 'Feedbacks') + "){mo.disconnect();t.textContent=" + T % ('Feedbacks', 'Feedbacks') + ";",
     "TCI18N.t('Feedbacks')"),
    ("new MutationObserver(function(){if(kq.getAttribute('aria-label')!='What is in the universe?')kq.setAttribute('aria-label','What is in the universe?');if(kb.getAttribute('aria-label')!='About the universe')kb.setAttribute('aria-label','About the universe')})",
     "new MutationObserver(function(){var a=" + T % ('What is in the universe?', 'What is in the universe?') + ",b=" + T % ('About the universe', 'About the universe') + ";if(kq.getAttribute('aria-label')!=a&&kq.getAttribute('aria-label')!='What is in the universe?')kq.setAttribute('aria-label',a);if(kb.getAttribute('aria-label')!=b&&kb.getAttribute('aria-label')!='About the universe')kb.setAttribute('aria-label',b)})",
     "TCI18N.t('What is in the universe?')"),
]
prof_pairs.append(("var mo=new MutationObserver(fix);mo.observe(t,{childList:true,subtree:true,characterData:true});fix()})();",
    "var mo=new MutationObserver(fix);mo.observe(t,{childList:true,subtree:true,characterData:true});fix();window.addEventListener('tc-lang',fix)})();",
    "fix();window.addEventListener('tc-lang',fix)"))
edit('profile/timecapsule-profile-v2.html', prof_pairs)
edit('profile-options/a.js', prof_pairs)

# 1b. Profile v2: the line under the name dropped "Host ·" only in English; IT/ES/EL still
#     showed "Anfitrión · Thessaloniki …". Match the translated word too.
HOSTRE_OLD = "var f=function(){if(/^\\s*Host\\s·\\s/.test(m.textContent)){mo.disconnect();m.textContent=m.textContent.replace(/^\\s*Host\\s·\\s/,'');"
HOSTRE_NEW = "var f=function(){var h=window.TCI18N&&TCI18N.t?TCI18N.t('Host'):'Host',rx=new RegExp('^\\\\s*(?:Host|'+h.replace(/[.*+?^${}()|[\\]\\\\]/g,'\\\\$&')+')\\\\s·\\\\s');if(rx.test(m.textContent)){mo.disconnect();m.textContent=m.textContent.replace(rx,'');"
for f in ('profile/timecapsule-profile-v2.html', 'profile-options/a.js'):
    edit(f, [(HOSTRE_OLD, HOSTRE_NEW, "TCI18N.t('Host'):'Host',rx=")])

# 2. Tables I hosted: Join / Save a chair / live and upcoming rows opened an old copy of
#    the Table page (help/live-pages/table.html). Point them at the real Table page.
ht_pairs = [
    ('const href=kind==="past"?(r.saved?lib(r):""):"table.html";',
     'const href=kind==="past"?(r.saved?lib(r):""):(kind==="live"?"../../table-detail/timecapsule-table.html#live":"../../table-detail/timecapsule-table.html");',
     'kind==="live"?"../../table-detail/timecapsule-table.html#live"'),
    ('<a class="btn go" href="table.html" target="_top">Join</a>',
     '<a class="btn go" href="../../table-detail/timecapsule-table.html#live" target="_top">Join</a>',
     'href="../../table-detail/timecapsule-table.html#live" target="_top">Join</a>'),
    ('<a class="btn go" href="table.html" target="_top">Save a chair</a>',
     '<a class="btn go" href="../../table-detail/timecapsule-table.html" target="_top">Save a chair</a>',
     'href="../../table-detail/timecapsule-table.html" target="_top">Save a chair</a>'),
]
edit('library/hosttables-body.html', ht_pairs)
edit('help/live-pages/hosttables.html', ht_pairs)

# 3. People: "Join" on someone who is live went to the Tables page, not to their table.
edit('help/live-pages/people.html', [
    ('const j=e.target.closest("[data-join]");if(j){top.location.href=TCI18N.u("agenda.html");return}',
     'const j=e.target.closest("[data-join]");if(j){top.location.href=TCI18N.u("../../table-detail/timecapsule-table.html#live");return}',
     'TCI18N.u("../../table-detail/timecapsule-table.html#live")'),
])

# 4. Search: "Join" on a live table dropped you straight into the live table, skipping
#    the Table page's "Ready to join?" step (name or alias, mic, camera). Same path as the Tables page now.
sp = [('`<a class="jbtn" href="${LIVE_TABLE}" target="_top">Join</a>`',
       '`<a class="jbtn" href="../table-detail/timecapsule-table.html#live" target="_top">Join</a>`',
       'href="../table-detail/timecapsule-table.html#live" target="_top">Join</a>')]
edit('search/timecapsule-search.html', sp)
edit('search/body.html', sp)

# 5. Onboarding: "Already have an account? Sign in" did nothing.
edit('onboarding/timecapsule-onboarding.html', [
    ('Already have an account? <a href="#" style="color:var(--teal)">Sign in</a>',
     'Already have an account? <a href="../auth/timecapsule-signin.html" target="_top" style="color:var(--teal)">Sign in</a>',
     'Already have an account? <a href="../auth/timecapsule-signin.html"'),
])

# 6. World and landing globe: the first frames threw "LIS is not defined" (listen-in state
#    not created yet). Use the safe getter that already exists.
for g in ('world/timecapsule-world.html', 'landing/timecapsule-landing.html'):
    edit(g, [('const FOCT=LIS.T;', 'const FOCT=typeof LIS!=="undefined"?LIS.T:null;', 'const FOCT=typeof LIS!=="undefined"')])
