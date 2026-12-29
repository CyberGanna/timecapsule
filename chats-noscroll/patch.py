#!/usr/bin/env python3
"""Chats page: the list of chats scrolls without a visible scroll bar (2026-12-28).
Run on help/live-pages/chats.html after its other patches, before lang-dormant/ and fouc/. Safe to run twice."""
import re, sys, pathlib
here = pathlib.Path(__file__).parent
for f in ([pathlib.Path(a) for a in sys.argv[1:]] or [here.parent / "help/live-pages/chats.html"]):
    s = f.read_text()
    s = re.sub(r'<style id="tc-chats-noscroll">.*?</style>\n?', '', s, flags=re.S)
    css = '<style id="tc-chats-noscroll">.convs{scrollbar-width:none;-ms-overflow-style:none}.convs::-webkit-scrollbar{display:none;width:0;height:0}</style>\n'
    i = s.index('</head>')
    f.write_text(s[:i] + css + s[i:])
    print("chats-noscroll applied to", f)
