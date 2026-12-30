#!/usr/bin/env python3
"""One way to invite a member (Gabriele 2026-12-29): by name, everyone else by link.
"Send in a chat" / "In a chat" leaves the table invites (the invite button inside a chat stays),
the Invite page's table rows get the same name box as the table page (send arrow inside the box, "or",
"Send a link" beside it opens a plain short list: WhatsApp, Text, Email, Copy link; no row of big buttons), and the line after
sending reads "They have been notified."
Safe to run twice. Run after invite-nochat/, invite-scroll/ and invite-picker/, before lang-dormant/ and fouc/."""
import os, re, sys, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "invite-picker"))
from picker import snippet, add_strings

OLD = "They get it in their notifications."
NEW = "They have been notified."
TR = ["Hanno ricevuto la notifica.", "Ya se les ha notificado.", "Έχουν ειδοποιηθεί."]

def load(f): return open(os.path.join(ROOT, f), encoding="utf8").read()
def save(f, s): open(os.path.join(ROOT, f), "w", encoding="utf8").write(s); print("patched", f)

def wording(s):
    s = re.sub(r'("%s":)\[[^\]]*\]' % re.escape(OLD), lambda m: '"%s":%s' % (NEW, json.dumps(TR, ensure_ascii=False)), s)
    return s.replace(OLD, NEW)

def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)

# table page and the sheet after hosting: no "Send in a chat", new line
for f, rx in [("table-detail/timecapsule-table.html", r'[ \t]*<a href="\$\{URL_CHATS\}#compose&q=.*?<span>Send in a chat</span></a>\n'),
              ("help/live-pages/create.html", r'<a href="chats\.html#compose&q=(?:(?!</a>).)*?>Send in a chat</a>'),
              ("help/live-pages/agenda.html", r'<a href="chats\.html#compose&q=(?:(?!</a>).)*?>Send in a chat</a>')]:
    s = load(f); t = wording(re.sub(rx, "", s))
    assert ">Send in a chat</" not in t, f
    if t != s: save(f, t)

# Invite page table rows: name box, then "Or send the link"
f = "invite/timecapsule-invite.html"
s = load(f)
if "tc-byname" not in s:
    s = rep(s, "['wa','sms','mail','chat'].map(", "['wa','sms','mail'].map(")
    s = add_strings(s)
    css = ("<style>/* tc-byname */#tbls .ft-who{flex:1 0 100%;min-width:0;margin:4px 0 0}#tbls .ft-who[hidden]{display:none}"
           "#tbls li>.fx-sh{margin-top:12px}</style>")
    s = rep(s, "</title>", "</title>" + wording(snippet()) + css)
    s = wording(s)
    s = rep(s, "menu.querySelectorAll('li').forEach(function(l){var on=l===li,", "menu.querySelectorAll('#tbls>li').forEach(function(l){var on=l===li,")
    s = rep(s, "l.querySelector('.fx-sh').hidden=!on;",
            "l.querySelector('.fx-sh').hidden=!on;\n"
            "   var w=l.querySelector('.ft-who');if(w)w.remove();\n"
            "   if(on&&window.tcIPK){w=document.createElement('div');w.className='ft-who';\n"
            "    l.insertBefore(w,l.querySelector('.fx-sh'));tcIPK(w,{compact:true})}")
    save(f, s)

# source of the picker, so a rebuild keeps the wording
f = "invite-picker/picker.py"
s = load(f)
if OLD in s:
    s = re.sub(r"'%s': \[[^\]]*\]" % re.escape(OLD), lambda m: "'%s': %r" % (NEW, TR), s)
    save(f, s.replace(OLD, NEW))

# name box two thirds, Send invite one third, on one line (Gabriele 2026-12-29): refresh the picker block on every page
import importlib, picker
importlib.reload(picker)
BLOCK = re.compile(r'<style id="tc-ipk-css">.*?<script id="tc-ipk">.*?</script>', re.S)
for f in ["table-detail/timecapsule-table.html", "help/live-pages/create.html", "help/live-pages/agenda.html", "invite/timecapsule-invite.html"]:
    s = load(f); new = picker.snippet()
    assert len(BLOCK.findall(s)) == 1, f
    t = BLOCK.sub(lambda m: new, s)
    if t != s: save(f, t)

# WhatsApp joins Email and More under "Or send the link" (Gabriele 2026-12-29)
WA = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" aria-hidden="true">'
      '<path d="M4 20l1.3-4A8 8 0 1 1 8 18.7z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1-1.5-2-1-1 .8a4 4 0 0 1-1.8-1.8l.8-1-1-2z" stroke-width="1.3"/></svg>')
f = "table-detail/timecapsule-table.html"; s = load(f)
if "data-tc-wa" not in s:
    a = '      <a href="mailto:?subject=${encodeURIComponent(t.title)}&body=${encodeURIComponent("Pull up a chair with me: "+shareURL())}" target="_top">${I.mail}<span>Email</span></a>'
    save(f, rep(s, a, '      <a data-tc-wa href="https://wa.me/?text=${encodeURIComponent("Pull up a chair with me: "+shareURL())}" target="_blank" rel="noopener">' + WA + '<span>WhatsApp</span></a>\n' + a))
for f in ["help/live-pages/create.html", "help/live-pages/agenda.html"]:
    s = load(f)
    if "data-tc-wa" not in s:
        a = '<a href="mailto:?subject=${encodeURIComponent(t.title)}&body=${encodeURIComponent("Pull up a chair with me: https://"+link)}" target="_top">Email</a>'
        save(f, rep(s, a, '<a data-tc-wa href="https://wa.me/?text=${encodeURIComponent("Pull up a chair with me: https://"+link)}" target="_blank" rel="noopener">WhatsApp</a>' + a))
