"""One rule for toggles, filters and menus (Gabriele 2026-12-26: "We have a few versions of toggles and buttons
and drop down menu. We need to find a unified rule", then "Ok. Merge" on the proposal).

THE RULE
- Buttons (white box when chosen) choose what the page shows: Upcoming | Past, Books | Films, Everyone | Live now.
- Round pills are topics, nowhere else (his rule since November).
- A quiet menu, a word with a small arrow and no box, is every other filter or sort.
- Underlined words are sections inside a page (Profile). The Tables page on phones keeps its plain words:
  the one exception, his calm choice of 2026-12-24.
- Never more than two rows of controls above the content on a phone. Settings keep their switches.

WHAT THIS PATCH CHANGES (all widths)
- My conversations: the All | Hosted | Joined bar becomes a menu on the count line.
- Conversations: the Recent | Most rounds bar becomes a menu on the count line.
- TimeCoins: the All | Received | Used bar becomes a menu on the heading line.
- My tables: the role menu of mytables-week/ now also on desktop.
- People, Search, Tables (desktop): boxed dropdowns become quiet menus.
- Chats: the round filters become buttons.
The old bars stay in the page, hidden, and still do the filtering; the menu presses them.

ORDER: after every other patch of the page (My tables: after mytables-week/), before lang-dormant/ and fouc/.
Idempotent, marker tc-rule. No new strings.
  python3 controls-rule/patch.py
"""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
A, B = "<!--tc-rule-->", "<!--/tc-rule-->"
PAGES = ["myconversations", "discussions", "coins", "mytables", "people", "search", "agenda", "chats"]
css = (HERE / "rule.css").read_text(encoding="utf8"); js = (HERE / "rule.js").read_text(encoding="utf8")
for name in PAGES:
    f = HERE.parent / "help/live-pages" / (name + ".html"); s = f.read_text(encoding="utf8")
    while A in s:
        e = s.index(B) + len(B)
        if s[e:e+1] == "\n": e += 1
        s = s[:s.index(A)] + s[e:]
    i = s.rindex("</body>")
    s = s[:i] + A + '<style id="tc-rule">' + css + "</style><script>" + js.replace("__PAGE__", name) + "</script>" + B + "\n" + s[i:]
    f.write_text(s, encoding="utf8"); print("patched", name)
