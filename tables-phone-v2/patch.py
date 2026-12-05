# Tables page on phones (<=640px): calmer and more compact (Gabriele 2026-12-05, approved from mock-ups).
# - Hero: big Literata title, brighter 17px copy, and the calls to action as links inside the copy:
#   "Host your table today, or suggest a table." (same paragraph, right after the copy) (Host = the page's Host a table action; suggest = the
#   "Suggest a topic" step in "Tables people are asking for").
# - One filter row: when pills, then topic and language selects, sideways scrolling with edge fade.
# - Compact list rows: time/LIVE | question + Topic · Host | one button with "N chairs left" under it.
#   Phones open in the list view once (localStorage tc-tp2-list); the view toggle still works.
# - All tables show (no "See all" limit, Gabriele 2026-12-05). With "All", days after today
#   fold into one "Tomorrow and this week · N tables" line. Bottom "Host a table" box hidden on phones.
# - Swipe a live row left: it plays (floating listen bar, listen-bar/), panel shows "Listening /
#   Swipe right to stop"; swipe right stops. One table at a time. The floating bar shows only while the
#   playing row is off screen. Full tables keep the visible Listen in button. Tip "Swipe a live table
#   left to hear it" on the first 3 visits or until the first swipe; first visit the row peeks once.
# "suggest a table" scrolls to "Tables people are asking for" (Gabriele 2026-12-05).
# - Swiped (playing) row: small "Video" button in the panel opens a sideways strip of the speakers' faces under
#   the row ("Hide" closes it). Suggest form opens full screen on phones (× or Esc closes; page zoom reset on close). Host a table (#cpage) also full screen on phone: no header/footer/bottom bar, title + × top right, 16px fields.
# Strings carry their own IT/ES/EL (data-noi18n), so no dict-el.txt lines are needed.
# Re-run after rebuilding help/live-pages/agenda.html, after listen-row/, listen-bar/, pills-scroll/,
# chairs-free/, list-noav/, topic-legibility/ (it overrides their phone rules). Idempotent.
import pathlib, re, sys
here = pathlib.Path(__file__).resolve().parent
root = here.parent
f = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "help/live-pages/agenda.html"
s = f.read_text()
s = re.sub(r'<style id="tc-tp2">.*?</style><script id="tc-tp2-js">.*?</script>', '', s, flags=re.S)
block = '<style id="tc-tp2">' + (here / "tp2.css").read_text() + '</style><script id="tc-tp2-js">' + (here / "tp2.js").read_text() + '</script>'
i = s.rindex('</body>')
s = s[:i] + block + s[i:]
f.write_text(s)
print("tables-phone-v2 patched", f)
