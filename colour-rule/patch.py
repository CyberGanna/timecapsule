"""Colour rule (Gabriele 2026-12-05).

VIOLET (#7C5CFF) = only the one main action: hosting a table
  (header "+ Host a table", the phone bar +, and filled buttons that start hosting).
TEAL (#17C3C8) = everything else you tap or should notice: links in copy,
  unread marks, helper and confirm buttons, selected options.
Kept on purpose: logo and avatar gradients, topic colour dots, the "Pleasant"
rating colour, green LIVE, gold TimeCoins, background glows, emails, admin.

Injects one <style id="tc-colour-rule"> before </body> (idempotent).
Re-run after rebuilding any listed page, before fouc/.
Usage: python3 colour-rule/patch.py   (from the repo root)
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T, TD, V = '#17C3C8', '#0E1430', '#7C5CFF'
TEAL_BTN = f'background:{T}!important;border-color:{T}!important;color:{TD}!important;box-shadow:none!important'
VIO_BTN = f'background:{V}!important;border-color:{V}!important;color:#fff!important'

# shared header (signed out) and the person pop-up
COMMON = f'''
#tch .tch-auth a.j{{{TEAL_BTN}}}
.tcp .tcpa a.ic svg{{color:{T}!important}}
.tcp .tcpa a.ic:hover{{border-color:{T}!important;background:rgba(23,195,200,.14)!important}}
.toast button{{color:{T}!important}}
'''
RATE = f'''
.cta:not(.ghost),.reopen,.ctr button.plus{{{TEAL_BTN}}}
.opt.sel{{border-color:{T}!important;background:rgba(23,195,200,.14)!important}}
.opt.sel .dot{{border-color:{T}!important}}
'''
PAGES = {
  'auth/timecapsule-signin.html': f'.primary{{{TEAL_BTN}}}',
  'onboarding/timecapsule-onboarding.html': f'.primary{{{TEAL_BTN}}}',
  'landing/timecapsule-landing.html': f'.lp-more,.lp-more *,.lf-more,.lf-more *{{color:{T}!important}}',
  'rate-tip/timecapsule-rate-tip.html': RATE,
  'help/live-pages/mytables.html': RATE,
  'profile/timecapsule-profile.html': f'.saveb{{{TEAL_BTN}}} .lbmsg svg{{color:{T}!important}} .lbmsg:hover{{border-color:{T}!important;background:rgba(23,195,200,.14)!important}}',
  'live-table/timecapsule-live-table.html': f'.fl.keep.on{{background:rgba(23,195,200,.16)!important;border-color:rgba(23,195,200,.6)!important;color:#7FF0F2!important}} .tab b#ppn{{background:rgba(255,255,255,.1)!important;color:#C9CFF0!important}}',
  'help/live-pages/agenda.html': f'#create2.jbtn{{{VIO_BTN}}}',
  'help/live-pages/create.html': f'#create2.jbtn,#create.cta.go{{{VIO_BTN}}}',
  'library/timecapsule-library.html': f'.again a.btn[href*="create.html"]{{{VIO_BTN}}}',
  'notifications/notifications.html': f'.acts a.btn.pri[href*="create.html"]{{{VIO_BTN}}}',
}
PAGES['profile/timecapsule-profile-v2.html'] = PAGES['profile/timecapsule-profile.html']
PAGES['live-table/timecapsule-live-table-real.html'] = PAGES['live-table/timecapsule-live-table.html']
# every product page with the shared header gets COMMON
SKIP = ('admin/', 'emails/', 'aliases/', 'video-test/', 'journey/', 'table-ideas/', 'legal/')

def pages():
    idx = open(os.path.join(ROOT, 'index.html'), encoding='utf8').read()
    found = set(re.findall(r'href="([^"#]+\.html)', idx)) | set(PAGES) | {'world/timecapsule-world.html'}
    return sorted(p for p in found if not p.startswith(SKIP) and os.path.exists(os.path.join(ROOT, p)))

def run():
    n = 0
    for p in pages():
        f = os.path.join(ROOT, p)
        s = open(f, encoding='utf8').read()
        css = (COMMON + PAGES.get(p, '')).strip()
        block = f'<style id="tc-colour-rule">{css}</style>'
        s2 = re.sub(r'<style id="tc-colour-rule">.*?</style>', '', s, flags=re.S)
        i = s2.rfind('</body>')
        s2 = s2[:i] + block + s2[i:] if i >= 0 else s2 + block
        if s2 != s:
            open(f, 'w', encoding='utf8').write(s2); n += 1
    print('colour-rule: patched', n, 'pages')

if __name__ == '__main__':
    run()
