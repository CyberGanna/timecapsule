#!/usr/bin/env python3
"""Landing "How it works" picture (the Live Table mock): the side panel shows the CHAT, not the
transcript, and the EN IT ES EL toggle is gone (Gabriele 2026-12-13: "picture still shows the
transcript. Come up with an inspiring chat instead" / "get rid of the languages toggle too").
Tabs keep their order, Chat is the selected one. Sample chat is English only (data-noi18n).
Run after landing-video (before fouc/). Idempotent."""
import re, pathlib
L = pathlib.Path(__file__).resolve().parent.parent / 'landing'
CHAT = [
 ("Priya", "41:00", "Mateo, “I can’t choose the wood, but I choose the cut.” I’m writing that down."),
 ("Omar", "41:02", "I came in sure of my answer. Now I’m not, and I like it."),
 ("Elena", "41:04", "The book I mentioned is The Human Condition, by Hannah Arendt. She writes about beginning something new."),
 ("Mateo", "41:08", "Four countries at this table, and it feels like one long thought."),
 ("Amara", "41:12", "Same table next week? I want to hear where this goes."),
]
TOG = '<span class="llg" data-noi18n><i>EN</i>IT ES EL</span>'
for f in ['body.html', 'timecapsule-landing.html', 'timecapsule-landing-artifact.html']:
    p = L / f; s = p.read_text(encoding='utf-8'); o = s
    s = s.replace(TOG, '')
    a = s.find('<div class="side"><div class="tabs">')
    if a >= 0 and 'data-tc-chatpic' not in s[a:a+200]:
        b = s.find('</div>\n        </div>', a)
        assert b > a, f
        seg = s[a:b]
        seg = seg.replace('<div class="side"><div class="tabs"><span class="on">Transcript</span><span>Chat</span>',
                          '<div class="side" data-tc-chatpic><div class="tabs"><span>Transcript</span><span class="on">Chat</span>')
        seg = re.sub(r'\s*<p class="lvt">.*?</p>', '', seg, flags=re.S)
        seg = seg.replace('<div class="ln cur">', '<div class="ln">')
        for name, tm, txt in CHAT:
            pat = re.compile(r'(<b data-noi18n>' + name + r'</b>(?:<span class="tchip">.*?</svg></span>)?<span data-noi18n>)[^<]*(</span></div><p data-noi18n>)[^<]*(</p>)', re.S)
            seg, n = pat.subn(lambda m: m.group(1) + tm + m.group(2) + txt + m.group(3), seg)
            assert n == 1, (f, name, n)
        s = s[:a] + seg + s[b:]
    if s != o: p.write_text(s, encoding='utf-8'); print('patched', f)
    else: print('unchanged', f)
