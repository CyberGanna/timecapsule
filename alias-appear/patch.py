"""Gabriele 2026-11-30: after a table you sat at under an alias, the appear choice reads
"As my alias" (alias on your words, never in the video) instead of "As myself".
Library page, prototype switch "Sat as: Alias" or #save&as=guest&alias=1. Idempotent, marker "tc-alias-appear".
Run after appear/patch.py. Usage: python3 alias-appear/patch.py"""
import os, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, 'library/timecapsule-library.html')
A1 = """if(sm)sm.innerHTML=S.alias?'<span>Your alias</span><span data-noi18n>, '+ALN+', </span><span>is on your words, and you\\'re in the video.</span>'"""
B1 = """/*tc-alias-appear*/var lb=sm&&sm.parentNode.querySelector(".tcal");if(sm&&!lb){lb=document.createElement("span");lb.className="tcal";for(var n=sm.parentNode.firstChild;n&&n!==sm;n=n.nextSibling)if(n.nodeType===3&&n.textContent.trim()){lb.textContent=n.textContent;sm.parentNode.replaceChild(lb,n);break}}if(lb)lb.textContent=S.alias?"As my alias":"As myself";
  if(sm)sm.innerHTML=S.alias?'<span data-noi18n>'+ALN+'</span> <span>is on your words. You\\'re not in the video.</span>'"""
A2 = """'<span>You appear as</span><span data-noi18n> '+ALN+'</span><span>, in the transcript and the video.</span>'"""
B2 = """'<span>You appear as</span><span data-noi18n> '+ALN+'</span><span>, in the transcript. You\\'re not in the video.</span>'"""
# v2 (Gabriele 2026-11-30): under an alias, Anonymous reads "without your alias"
A3 = """/*tc-alias-appear*/"""
B3 = """/*tc-alias-appear*//*tc-alias-anon*/var an=document.querySelector('#gForm input[name=me][value=anon]');an=an&&an.parentNode.querySelector("small");if(an){if(!an.dataset.orig)an.dataset.orig=an.innerHTML;an.innerHTML=S.alias?'<span>Your words stay in the transcript, with no name at all.</span>':an.dataset.orig}"""
DICT = {"Your words stay in the transcript, with no name at all.": ["Le tue parole restano nella trascrizione, senza alcun nome.", "Tus palabras se quedan en la transcripción, sin ningún nombre.", "Τα λόγια σου μένουν στην απομαγνητοφώνηση, χωρίς κανένα όνομα."],
        "As my alias": ["Con il mio alias", "Con mi alias", "Με το ψευδώνυμό μου"],
        "is on your words. You're not in the video.": ["è sulle tue parole. Non sei nel video.", "aparece con tus palabras. No sales en el vídeo.", "είναι στα λόγια σου. Δεν εμφανίζεσαι στο βίντεο."],
        ", in the transcript. You're not in the video.": [", nella trascrizione. Non sei nel video.", ", en la transcripción. No sales en el vídeo.", ", στην απομαγνητοφώνηση. Δεν εμφανίζεσαι στο βίντεο."]}
s = open(F, encoding='utf8').read()
# v3 (Gabriele 2026-11-30): "with no name at all" (was "without your alias")
if 'without your alias.' in s:
    s = s.replace("'<span>Your words stay in the transcript, without your alias.</span>'", "'<span>%s</span>'" % list(DICT)[0])
    s = s.replace(json.dumps("Your words stay in the transcript, without your alias.") + ':', json.dumps(list(DICT)[0]) + ':', 1)
    i = s.index(json.dumps(list(DICT)[0]) + ':['); j = s.index(']', i)
    s = s[:i] + json.dumps(list(DICT)[0]) + ':' + json.dumps(DICT[list(DICT)[0]], ensure_ascii=False) + s[j+1:]
    open(F, 'w', encoding='utf8').write(s); print('v3 library')
if 'tc-alias-anon' not in s and A3 in s:
    s = s.replace(A3, B3, 1)
    add = ''.join(json.dumps(k, ensure_ascii=False) + ':' + json.dumps(v, ensure_ascii=False) + ','
                  for k, v in DICT.items() if json.dumps(k, ensure_ascii=False) + ':[' not in s)
    s = s.replace('window.TCI18N_DICT={', 'window.TCI18N_DICT={' + add, 1)
    open(F, 'w', encoding='utf8').write(s); print('v2 library')
elif 'tc-alias-appear' in s: print('unchanged')
else:
    add = ''.join(json.dumps(k, ensure_ascii=False) + ':' + json.dumps(v, ensure_ascii=False) + ','
                  for k, v in DICT.items() if json.dumps(k, ensure_ascii=False) + ':[' not in s)
    s = s.replace('window.TCI18N_DICT={', 'window.TCI18N_DICT={' + add, 1)
    assert s.count(A1) == 1 and s.count(A2) == 1
    s = s.replace(A1, B1).replace(A2, B2).replace(A3, B3, 1)
    open(F, 'w', encoding='utf8').write(s); print('patched library')
d = os.path.join(ROOT, 'i18n/dict-el.txt'); t = open(d, encoding='utf8').read()
for k, v in DICT.items():
    if '\n' + k + '|' not in '\n' + t: open(d, 'a', encoding='utf8').write(k + '|' + v[2] + '\n')
