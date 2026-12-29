#!/usr/bin/env python3
"""One way to invite a member (Gabriele 2026-12-29): by name, everyone else by link.
"Send in a chat" / "In a chat" leaves the table invites (the invite button inside a chat stays),
the Invite page's table rows get the same name box as the table page, and the line after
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
           "#tbls .ft-who .iporl{margin:16px 0 0!important}</style>")
    s = rep(s, "</title>", "</title>" + wording(snippet()) + css)
    s = wording(s)
    s = rep(s, "l.querySelector('.fx-sh').hidden=!on;",
            "l.querySelector('.fx-sh').hidden=!on;\n"
            "   var w=l.querySelector('.ft-who');if(w)w.remove();\n"
            "   if(on&&window.tcIPK){w=document.createElement('div');w.className='ft-who';var box=document.createElement('div');w.appendChild(box);\n"
            "    var or=document.createElement('p');or.className='iporl';or.textContent='Or send the link';w.appendChild(or);\n"
            "    l.insertBefore(w,l.querySelector('.fx-sh'));tcIPK(box)}")
    save(f, s)

# source of the picker, so a rebuild keeps the wording
f = "invite-picker/picker.py"
s = load(f)
if OLD in s:
    s = re.sub(r"'%s': \[[^\]]*\]" % re.escape(OLD), lambda m: "'%s': %r" % (NEW, TR), s)
    save(f, s.replace(OLD, NEW))
