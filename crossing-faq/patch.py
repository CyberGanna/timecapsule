"""FAQ: "What is Crossing universes?" (Gabriele 2026-11-30), in Getting started, EN/IT/ES/EL.
Idempotent (marker tc-cross-faq); re-run after rebuilding the FAQ."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAQ = os.path.join(ROOT, 'help/timecapsule-faq.html')
Q = "What is Crossing universes?"
A = ("Your universe is the books and films you've added to your profile. On the People page, Crossing universes shows "
     "the people whose universe crosses yours: they've read the same books or watched the same films. Those you share "
     "the most with come first, and each card shows what you have in common. It's an easy way to find someone to sit with "
     "who already shares a story with you.")
D = {Q: ["Cos'è Universi che si incrociano?", "¿Qué es Universos que se cruzan?", "Τι είναι τα Σύμπαντα που συναντιούνται;"],
     A: ["Il tuo universo sono i libri e i film che hai aggiunto al tuo profilo. Nella pagina Persone, Universi che si incrociano mostra le persone il cui universo incrocia il tuo: hanno letto gli stessi libri o visto gli stessi film. Prima compaiono quelle con cui hai più in comune, e ogni scheda mostra cosa condividete. È un modo semplice per trovare qualcuno con cui sederti che condivide già una storia con te.",
         "Tu universo son los libros y las películas que has añadido a tu perfil. En la página Personas, Universos que se cruzan muestra a las personas cuyo universo se cruza con el tuyo: han leído los mismos libros o visto las mismas películas. Primero aparecen aquellas con las que más compartes, y cada tarjeta muestra lo que tenéis en común. Es una forma sencilla de encontrar a alguien con quien sentarte que ya comparte una historia contigo.",
         "Το σύμπαν σου είναι τα βιβλία και οι ταινίες που έχεις προσθέσει στο προφίλ σου. Στη σελίδα Άνθρωποι, τα Σύμπαντα που συναντιούνται δείχνουν τους ανθρώπους που το σύμπαν τους συναντά το δικό σου: έχουν διαβάσει τα ίδια βιβλία ή δει τις ίδιες ταινίες. Πρώτα εμφανίζονται όσοι έχετε τα περισσότερα κοινά, και κάθε κάρτα δείχνει τι μοιράζεστε. Είναι ένας εύκολος τρόπος να βρεις κάποιον να κάτσετε μαζί, που ήδη μοιράζεται μια ιστορία μαζί σου."]}
s = open(FAQ, encoding='utf8').read(); o = s
if '<!--tc-cross-faq-->' not in s:
    sec = s.find('<section class="grp" id="start">'); end = s.find('</section>', sec)
    i = s.rfind('</details>', sec, end) + len('</details>')
    s = s[:i] + '\n <details><!--tc-cross-faq--><summary><span>' + Q + '</span><svg><use href="#i-plus"/></svg></summary><p>' + A + '</p></details>' + s[i:]
add = ''.join(json.dumps(k, ensure_ascii=False) + ':' + json.dumps(v, ensure_ascii=False) + ',' for k, v in D.items() if json.dumps(k, ensure_ascii=False) + ':[' not in s)
if add: s = s.replace('window.TCI18N_DICT={', 'window.TCI18N_DICT={' + add, 1)
if s != o: open(FAQ, 'w', encoding='utf8').write(s); print('patched FAQ')
d = os.path.join(ROOT, 'i18n/dict-el.txt'); t = open(d, encoding='utf8').read()
new = ''.join(f'{k}|{v[2]}\n' for k, v in D.items() if f'\n{k}|' not in '\n' + t)
if new: open(d, 'a', encoding='utf8').write(new); print('dict-el +', new.count('\n'))
