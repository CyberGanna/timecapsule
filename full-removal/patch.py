#!/usr/bin/env python3
"""full-removal (2027-01-02): someone whose words are left out is not in the video at all: no tile,
no voice, and the video jumps over those moments (the jump is in video-summary/vs.js). Also adds
the redesigned "how you appear" section from appear-calm/ (three choices, and a message that asks
the person to stay before all their words go). Patches library/timecapsule-library.html
in place; safe to run again. Run after video-summary/patch.py and shorts/patch.py, before
lang-dormant/ and fouc/."""
import os, re, json
here = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(os.path.dirname(here), "library", "timecapsule-library.html")
src = open(path, encoding="utf-8").read()
src = re.sub(r'<style id="tc-full-removal">.*?</script>\n', "", src, flags=re.S)
CODE = [
 # the viewer who removed all their words has no tile
 ('P.Gabriele=[S.mine=="in"&&!RMONE.x?"face":"out",1];return P}',
  'P.Gabriele=[S.mine=="out"?"gone":S.mine=="in"&&!RMONE.x?"face":"out",1];return P}'),
 ('if(S.role=="visitor"&&!wide&&m!="out")m="hid";',
  'if(m=="gone")return;if(S.role=="visitor"&&!wide&&m!="out")m="hid";'),
 # people who left themselves out have no tile either
 ('for(var i=0;i<extra;i++)h+=\'<div class="vtile out">', 'for(var i=0;i<0*extra;i++)h+=\'<div class="vtile out">'),
]
for old, new in CODE:
    if new in src: continue
    assert src.count(old) == 1, old
    src = src.replace(old, new)
OLDP = "A Conversation relies on every voice in it, so please keep this for what really matters. Others will see “A participant's words are left out”, and the host can add a short line so the exchange still reads."
NEWP = "A Conversation relies on every voice in it, so please keep this for what really matters. The video skips what you remove."
WORDS = [(OLDP, NEWP), (OLDP.replace("'", "\\'"), NEWP),
 ("Your words are left out of the transcript.", "Your words are left out. You are not in the video.")]
DICT = {
 NEWP: ["Una Conversazione si regge su ogni voce, quindi usalo solo per ciò che conta davvero. Il video salta ciò che togli.", "Una Conversación se apoya en cada voz, así que úsalo solo para lo que de verdad importa. El vídeo salta lo que quitas."],
 "Your words are left out. You are not in the video.": ["Le tue parole sono escluse. Non sei nel video.", "Tus palabras quedan fuera. No sales en el vídeo."],
}
a = src.find('<script id="tc-i18n">'); b = src.find("</script>", a)
head, dic, rest = src[:a], src[a:b], src[b:]
n = 0
for old, new in WORDS:
    n += head.count(old) + rest.count(old)
    head = head.replace(old, new); rest = rest.replace(old, new)
for k, v in DICT.items():
    key = json.dumps(k, ensure_ascii=False) + ":"
    if key not in dic:
        dic = dic.replace("window.TCI18N_DICT={", "window.TCI18N_DICT={" + key + json.dumps(v + [k], ensure_ascii=False) + ",", 1)
src = head + dic + rest
print("wording replaced", n)
css = open(os.path.join(here, "fr.css"), encoding="utf-8").read()
cal = os.path.join(os.path.dirname(here), "appear-calm")
css += open(os.path.join(cal, "ap.css"), encoding="utf-8").read()
js = open(os.path.join(cal, "ap.js"), encoding="utf-8").read()
block = '<style id="tc-full-removal">\n' + css + '</style>\n<script id="tc-full-removal-js">\n' + js + '</script>\n'
i = src.rfind("</body>")
open(path, "w", encoding="utf-8").write(src[:i] + block + src[i:])
print("patched", path)
