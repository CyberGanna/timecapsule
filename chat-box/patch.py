"""Live Table Chat tab: a writing box of two lines, and wider messages (Gabriele 2026-12-27 8:12 PM ET:
"allow at least two lines when I type the message. In the chat box make sure you maximize the width a bit more").
- The one-line box (#txt) becomes a box two lines tall; a long message wraps and the box scrolls.
  Enter sends as before; Shift+Enter starts a new line.
- Messages use almost the whole width of the tab (max 96%, it was 88%), with a little less room at the sides.
- 8:23 PM ET "maybe decrease the radius of the bubble so it's not so bubbly": corners 8px (they were 14); then "in between": 11px.
Idempotent, marker "tc-chatbox". Both live-table/*.html, after chat-font/, send-quiet/ and host-on-screen/,
before lang-dormant/ and fouc/.
  python3 chat-box/patch.py
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = '<input id="txt" placeholder="Write a message…" autocomplete="off">'
NEW = '<textarea id="txt" rows="2" placeholder="Write a message…" autocomplete="off"></textarea>'
BLOCK = ('<style id="tc-chatbox">/* chat-box: two-line writing box, wider messages */\n'
         '.inrow textarea{flex:1;min-width:0;box-sizing:border-box;height:auto;min-height:calc(2 * 1.4em + 20px);max-height:132px;resize:none;'
         'border-radius:12px;border:1px solid var(--line);background:var(--raise);color:var(--fg);font:inherit;line-height:1.4;padding:9px 12px;overflow-y:auto}\n'
         '.inrow textarea:focus{outline:none;border-color:var(--lamp)}\n'
         '.compose.tc-oson .inrow textarea{border-color:#2CC5C9!important;box-shadow:0 0 0 1px #2CC5C9}\n'
         '@media (max-width:640px){html .panel .inrow textarea{font-size:16px}}\n'
         'html .panel #p-msg .bub{max-width:96%;border-radius:11px 11px 4px 11px}\n'
         'html .panel #p-msg .bub.in{border-radius:11px 11px 11px 4px}\n'
         'html .panel #p-msg .bub.qasked{border-radius:11px}\n'
         '</style>\n'
         '<script id="tc-chatbox-js">(function(){try{var x=document.getElementById("txt");if(!x||x.tagName!=="TEXTAREA")return;'
         'x.addEventListener("keydown",function(e){if(e.key!=="Enter"||e.shiftKey||e.isComposing)return;e.preventDefault();'
         'var f=x.form;if(!f)return;if(f.requestSubmit)f.requestSubmit();else f.dispatchEvent(new Event("submit",{bubbles:true,cancelable:true}))});'
         '}catch(e){}})();</script>')
RX = re.compile(r'<style id="tc-chatbox">.*?</script>', re.S)
for name in ("timecapsule-live-table.html", "timecapsule-live-table-real.html"):
    p = os.path.join(ROOT, "live-table", name); t = open(p, encoding="utf8").read(); o = t
    if OLD in t: t = t.replace(OLD, NEW, 1)
    assert NEW in t, name
    if RX.search(t): t = RX.sub(lambda m: BLOCK, t, 1)
    else: i = t.rfind("</body>"); assert i > 0; t = t[:i] + BLOCK + "\n" + t[i:]
    if t != o: open(p, "w", encoding="utf8").write(t); print(name, "patched")
    else: print(name, "already patched")
