#!/usr/bin/env python3
"""video-summary (2027-01-02): the saved Conversation page is video + summary + chapters, with no
transcript to read. The transcript stays in the page, hidden, and feeds chapters, search and captions.
Patches library/timecapsule-library.html in place; safe to run again. Re-run after the library page
is rebuilt, after every other library patch."""
import os, re
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
path = os.path.join(root, "library", "timecapsule-library.html")
src = open(path, encoding="utf-8").read()
src = re.sub(r'<style id="tc-video-summary">.*?</script>\n', "", src, flags=re.S)
css = open(os.path.join(here, "vs.css"), encoding="utf-8").read()
js = open(os.path.join(here, "vs.js"), encoding="utf-8").read()
block = '<style id="tc-video-summary">\n' + css + '</style>\n<script id="tc-video-summary-js">\n' + js + '</script>\n'
# Anonymous = voice, no face (chosen 2027-01-01): wording of the appear choice, outside the dictionary
NEW = "Your voice stays in the video, without your name. Your face is left out."
WORDS = [
 ("Your words stay in the transcript, without your name. Your face and voice are left out of the video.", NEW),
 ("Your words stay without your name. Your face and voice are left out of the video.", NEW),
 ("Your words stay, without your name. Your face and voice are left out of the video.", NEW),
 ("You appear anonymously. You\\'re not in the video.", "You appear anonymously. Your voice stays, your face is left out."),
 ("You appear anonymously. You're not in the video.", "You appear anonymously. Your voice stays, your face is left out."),
 ("You appear as yourself, in the transcript and the video.", "You appear as yourself, in the video."),
 ("Your words stay, without your name.", "Your voice stays, without your name."),
]
DICT = {
 NEW: ["La tua voce resta nel video, senza il tuo nome. Il tuo volto non compare.", "Tu voz sigue en el vídeo, sin tu nombre. Tu rostro no aparece."],
 "You appear anonymously. Your voice stays, your face is left out.": ["Appari in forma anonima. La tua voce resta, il tuo volto non compare.", "Apareces de forma anónima. Tu voz sigue, tu rostro no aparece."],
 "You appear as yourself, in the video.": ["Appari con il tuo nome, nel video.", "Apareces con tu nombre, en el vídeo."],
 "Your voice stays, without your name.": ["La tua voce resta, senza il tuo nome.", "Tu voz sigue, sin tu nombre."],
}
import json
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
i = src.rfind("</body>")
assert i > 0
open(path, "w", encoding="utf-8").write(src[:i] + block + src[i:])
print("patched", path)
