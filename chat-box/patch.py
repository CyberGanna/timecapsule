"""Live Table Chat tab: a writing box of two lines, and wider messages (Gabriele 2026-12-27 8:12 PM ET:
"allow at least two lines when I type the message. In the chat box make sure you maximize the width a bit more").
- The one-line box (#txt) becomes a box two lines tall; a long message wraps and the box scrolls.
  Enter sends as before; Shift+Enter starts a new line.
- Messages use almost the whole width of the tab (max 96%, it was 88%), with a little less room at the sides.
- 8:23 PM ET "maybe decrease the radius of the bubble so it's not so bubbly": corners 8px (they were 14); then "in between": 11px.
- 8:35 PM ET, his rules for the box: starts 42 to 48px high (44), grows as people type up to about 150px, then
  scrolls inside; send button stays bottom right; Enter sends, Shift+Enter new line (8:38 PM ET: Option+Enter too, the one he uses); the box grows UPWARD and the
  chat history keeps its own scrolling area and does not jump.
Idempotent, marker "tc-chatbox". Both live-table/*.html, after chat-font/, send-quiet/ and host-on-screen/,
before lang-dormant/ and fouc/.
  python3 chat-box/patch.py
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = '<input id="txt" placeholder="Write a message…" autocomplete="off">'
NEW = '<textarea id="txt" rows="1" placeholder="Write a message…" autocomplete="off"></textarea>'
OLD2 = '<textarea id="txt" rows="2" placeholder="Write a message…" autocomplete="off"></textarea>'
BLOCK = ('<style id="tc-chatbox">/* chat-box: writing box that grows upward, wider messages */\n'
         '.inrow{align-items:flex-end}\n'
         '.inrow textarea{flex:1;min-width:0;box-sizing:border-box;height:44px;min-height:44px;max-height:150px;resize:none;'
         'border-radius:12px;border:1px solid var(--line);background:var(--raise);color:var(--fg);font:inherit;line-height:1.4;padding:10px 12px;overflow-y:auto}\n'
         '.inrow textarea:focus{outline:none;border-color:var(--lamp)}\n'
         '.compose.tc-oson .inrow textarea{border-color:#2CC5C9!important;box-shadow:0 0 0 1px #2CC5C9}\n'
         '.compose{flex:none}\n'
         '@media (max-width:640px){html .panel .inrow textarea{font-size:16px}}\n'
         'html .panel #p-msg .bub{max-width:96%;border-radius:11px 11px 4px 11px}\n'
         'html .panel #p-msg .bub.in{border-radius:11px 11px 11px 4px}\n'
         'html .panel #p-msg .bub.qasked{border-radius:11px}\n'
         '</style>\n'
         '<script id="tc-chatbox-js">(function(){try{var x=document.getElementById("txt");if(!x||x.tagName!=="TEXTAREA")return;var MAX=150,MIN=44;'
         '/* the box grows upward: the pane is a fixed column, so the history keeps its own scroll and its place */'
         'var sc=document.getElementById("msgs");while(sc&&!/auto|scroll/.test(getComputedStyle(sc).overflowY))sc=sc.parentElement;'
         'function fit(){var st=sc?sc.scrollTop:0;x.style.height=MIN+"px";var h=Math.min(MAX,Math.max(MIN,x.scrollHeight+2));x.style.height=h+"px";x.style.overflowY=x.scrollHeight+2>MAX?"auto":"hidden";if(sc&&sc.scrollTop!==st)sc.scrollTop=st}'
         'x.addEventListener("input",fit);'
         'x.addEventListener("keydown",function(e){if(e.key!=="Enter"||e.shiftKey||e.isComposing)return;e.preventDefault();'
         '/* Option (Alt) + Enter is a new line too */'
         'if(e.altKey){x.setRangeText("\\n",x.selectionStart,x.selectionEnd,"end");fit();x.scrollTop=x.scrollHeight;return}'
         'var f=x.form;if(!f)return;if(f.requestSubmit)f.requestSubmit();else f.dispatchEvent(new Event("submit",{bubbles:true,cancelable:true}));setTimeout(fit,0)});'
         'if(x.form)x.form.addEventListener("submit",function(){setTimeout(fit,0)});'
         'document.getElementById("to")&&document.getElementById("to").addEventListener("change",function(){setTimeout(fit,0)});fit();'
         '}catch(e){}})();</script>')
RX = re.compile(r'<style id="tc-chatbox">.*?</script>', re.S)
for name in ("timecapsule-live-table.html", "timecapsule-live-table-real.html"):
    p = os.path.join(ROOT, "live-table", name); t = open(p, encoding="utf8").read(); o = t
    if OLD in t: t = t.replace(OLD, NEW, 1)
    if OLD2 in t: t = t.replace(OLD2, NEW, 1)
    assert NEW in t, name
    if RX.search(t): t = RX.sub(lambda m: BLOCK, t, 1)
    else: i = t.rfind("</body>"); assert i > 0; t = t[:i] + BLOCK + "\n" + t[i:]
    if t != o: open(p, "w", encoding="utf8").write(t); print(name, "patched")
    else: print(name, "already patched")
