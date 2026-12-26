#!/usr/bin/env python3
"""Confirm the account with a link in an email (Gabriele 2026-12-24).

1. Sign-up: "Continue with email" asks for the address in place, the link is sent and sign-up goes straight on
   (onboarding-2step/signup.js). Apple and Google need nothing: those addresses are already confirmed.
2. Joining, saving a chair, accepting an invite and hosting ask for it the first time: one line under the button,
   "Open the link we sent to ...", "Send it again", "Wrong address?" (gate.js, gate.css). Looking around,
   listening in and the waitlist stay open.
3. The link opens "Your email is confirmed" (sign-in page, #verified). #mail shows the email itself: a
   prototype sends nothing.

Idempotent. Run after onboarding-2step/, join-signup/ and every patch that rebuilds these pages; before
lang-dormant/ and fouc/."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
rd = lambda n: open(os.path.join(HERE, n), encoding="utf8").read().strip()
BLOCK = '<style id="tc-mail-css">' + rd("gate.css") + '</style><script id="tc-mail">' + rd("gate.js") + "</script>\n"
L = "help/live-pages/"; I = "invite/pages/"
PAGES = ["onboarding/timecapsule-onboarding.html", "table-detail/timecapsule-table.html", "live-table/timecapsule-live-table.html",
  "world/timecapsule-world.html", "search/timecapsule-search.html", "notifications/notifications.html",
  "profile/timecapsule-profile-v2.html", "library/timecapsule-library.html"] + \
  [L + p for p in ("agenda.html", "create.html", "chats.html", "mytables.html", "people.html", "search.html", "world.html", "notifications.html")] + \
  [I + p for p in ("agenda.html", "create.html", "chats.html", "search.html", "world.html")]
def load(p): return open(os.path.join(ROOT, p), encoding="utf8", errors="surrogateescape", newline="").read()
def put(p, s, o):
    if s != o: open(os.path.join(ROOT, p), "w", encoding="utf8", errors="surrogateescape", newline="").write(s); print("patched", p)
for p in PAGES:
    o = load(p); s = re.sub(r'<style id="tc-mail-css">.*?</style><script id="tc-mail">.*?</script>\n', "", o, flags=re.S)
    i = s.find('<style id="tc-2step-css">')          # sign-up uses it while it loads
    if i < 0:
        i = s.rfind("</body>"); t = s.rfind("<template")
        if i < 0 or (t >= 0 and s.find("</template>", t) > i): i = len(s)
    put(p, s[:i] + BLOCK + s[i:], o)

# ---- sign-in page: the email, and what its link does
P = "auth/timecapsule-signin.html"; o = load(P); s = re.sub(r'<script id="tc-mail-open">.*?</script>\n', "", o, flags=re.S)
JS = '''<script id="tc-mail-open">
/* email-link/: #mail = the email as it arrives; its button confirms the address kept in "tc-mail" */
(function(){var K="tc-mail";function get(){try{return JSON.parse(localStorage.getItem(K))}catch(e){return null}}
 V.mail=function(){return '<section class="step">'+mailPreview("verify")+'</section>'};
 var v0=V.verified,m=get();
 V.verified=function(){var m=get();if(m&&!m.ok){m.ok=1;try{localStorage.setItem(K,JSON.stringify(m))}catch(e){}}
  var member=0;try{member=localStorage.getItem("tc-new")}catch(e){}
  if(m)S.newUser=!member;return m&&!member?v0().replace(ONBOARD+'"',ONBOARD+'#name"'):v0()};
 var h=location.hash.replace(/^#/,"").split("&")[0];
 if(h==="mail"||h==="verified"){S.v=h;if(m)S.email=m.a;render(false)}})();
</script>
'''
i = s.rfind("</body>"); i = len(s) if i < 0 else i
put(P, s[:i] + JS + s[i:], o)
