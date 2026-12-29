"""The writing box of the header chat pop-up and of the Chats page follows the rules of the Live Table chat
(Gabriele 2026-12-28 11:12 PM ET, on the pop-up: "Here use same rules as in the conferencing chat").
- Starts at 44px, grows upward as people type up to about 150px, then scrolls inside; send button stays bottom right.
- Enter sends; Shift+Enter and Option+Enter start a new line; new lines show in the sent message.
- The chat history keeps its place while the box grows.
- Message corners 11px; in the pop-up messages use up to 96% of the width.
- No ready-made phrases above the box, as at the Live Table (his "yes", 11:16 PM ET); hidden, code kept.
Same numbers as chat-box/patch.py (Live Table): change both together.
Idempotent, marker "tc-chatbox2". Every page with the header pop-up, and both chats.html, after chat-font/ and
chats-noscroll/, before lang-dormant/ and fouc/. Not touched: old home page A and profile-options/ (kept as they were).
  python3 chat-box/patch_popup.py
"""
import os, re, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = ("profile-options/", "landing/timecapsule-home.html")
POP_OLD = '<input type="text" placeholder="Write a message…" aria-label="Write a message" autocomplete="off">'
POP_NEW = '<textarea rows="1" placeholder="Write a message…" aria-label="Write a message" autocomplete="off"></textarea>'
CH_OLD = '<input id="txt" placeholder="Write a message…" autocomplete="off">'
CH_NEW = '<textarea id="txt" rows="1" placeholder="Write a message…" aria-label="Write a message" autocomplete="off"></textarea>'
CSS_POP = '''#tch .tch-cf{align-items:flex-end;flex:none;margin:0}
#tch .tch-cf textarea{display:block;box-sizing:border-box;height:44px;min-height:44px;max-height:150px;resize:none;line-height:1.4;padding:10px 12px;margin:0;overflow-y:hidden;scrollbar-width:thin}
#tch .tch-cf button{width:44px;height:44px}
#tch .tch-quick{display:none!important}
#tch .tch-b{max-width:96%;border-radius:11px 11px 11px 4px;white-space:pre-wrap}
#tch .tch-b.mine{border-radius:11px 11px 4px 11px}
'''
CSS_CH = '''.composer{flex:none;margin:0}
.composer .field{align-items:flex-end}
.composer textarea{display:block;box-sizing:border-box;height:36px;min-height:36px;max-height:140px;resize:none;font-family:inherit;color:inherit;line-height:1.4;margin:0;overflow-y:hidden;scrollbar-width:thin}
.stream .bub{border-radius:11px 11px 11px 4px;white-space:pre-wrap}
.stream .row.me .bub{border-radius:11px 11px 4px 11px}
'''
JS = '''<script id="tc-chatbox2-js">(function(){function box(x,sc,MIN,MAX){if(!x||x.tagName!=="TEXTAREA")return;
/* the box grows upward; the history keeps its own scroll and its place */
function fit(){var st=sc?sc.scrollTop:0,b=x.offsetHeight-x.clientHeight;x.style.height=MIN+"px";var n=x.scrollHeight+b;x.style.height=Math.min(MAX,Math.max(MIN,n))+"px";x.style.overflowY=n>MAX?"auto":"hidden";if(sc&&sc.scrollTop!==st)sc.scrollTop=st}
function later(){setTimeout(fit,0)}
x.addEventListener("input",fit);x.addEventListener("focus",fit);window.addEventListener("resize",fit);
x.addEventListener("keydown",function(e){if(e.key!=="Enter"||e.shiftKey||e.isComposing)return;e.preventDefault();
/* Option (Alt) + Enter is a new line too */
if(e.altKey){x.setRangeText("\\n",x.selectionStart,x.selectionEnd,"end");x.dispatchEvent(new Event("input",{bubbles:true}));if(x.selectionEnd===x.value.length)x.scrollTop=x.scrollHeight;return}
var f=x.form;if(!f)return;if(f.requestSubmit)f.requestSubmit();else f.dispatchEvent(new Event("submit",{bubbles:true,cancelable:true}))});
x.form&&x.form.addEventListener("submit",later,true);
/* another chat opened, or a draft sent with its own button */
document.addEventListener("click",later);fit()}
try{var t=document.getElementById("tch");if(t)box(t.querySelector(".tch-cf textarea"),t.querySelector(".tch-log"),44,150);
box(document.querySelector("#composer #txt"),document.getElementById("stream"),36,140)}catch(e){}})();</script>'''
RX = re.compile(r'<style id="tc-chatbox2">.*?</script>', re.S)
files = subprocess.run(["git", "grep", "-l", 'class="tch-cf"', "--", "*.html"], cwd=ROOT, capture_output=True, text=True).stdout.split()
n = 0
for name in files:
    if name.startswith(SKIP): continue
    p = os.path.join(ROOT, name); t = o = open(p, encoding="utf8", newline="").read()
    t = t.replace(POP_OLD, POP_NEW).replace("'.tch-cf input'", "'.tch-cf textarea'").replace("#tch .tch-cf input", "#tch .tch-cf textarea")
    t = t.replace("fi=f.querySelector('input')", "fi=f.querySelector('textarea')")
    css = CSS_POP
    if name.endswith("/chats.html"):
        t = t.replace(CH_OLD, CH_NEW); assert CH_NEW in t, name
        t = t.replace(".composer input{", ".composer textarea{")
        css += CSS_CH
    assert POP_NEW in t and ".tch-cf input" not in t, name
    block = '<style id="tc-chatbox2">/* chat-box: same writing box as the Live Table chat */\n' + css + '</style>\n' + JS
    if RX.search(t): t = RX.sub(lambda m: block, t, count=1)
    elif "</body>" in t: i = t.rfind("</body>"); t = t[:i] + block + "\n" + t[i:]
    else: t = t.rstrip("\n") + "\n" + block + "\n"
    if t != o: open(p, "w", encoding="utf8", newline="").write(t); n += 1
print(n, "of", len(files), "pages changed")
