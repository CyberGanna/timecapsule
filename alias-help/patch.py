"""Explain aliases in Help (Gabriele 2026-11-30): FAQ entry "How do aliases work?" under
Privacy and safety, and one line in the "Your first table" guide (Save a chair step).
EN/IT/ES/EL. Idempotent; re-run after rebuilding Guides or FAQ."""
import json
FAQ='help/timecapsule-faq.html'; GUI='help/timecapsule-guides.html'
Q="How do aliases work?"
A=("An alias is a separate name you can take a chair under. Nobody can link it to you, it has no photo or city, "
   "and its tables never show on your profile. You can keep up to 3, and rename or retire them in Settings, under Aliases. "
   "Using the same alias again links those tables to each other, so pick a new one when you want a clean start.")
G=("An alias is a separate name: nobody can link it to you, and its tables never show on your profile. "
   "You manage your aliases in Settings.")
D={Q:["Come funzionano gli alias?","¿Cómo funcionan los alias?","Πώς λειτουργούν τα ψευδώνυμα;"],
 A:["Un alias è un nome separato con cui puoi sederti a un tavolo. Nessuno può collegarlo a te, non ha foto né città e i suoi tavoli non compaiono mai sul tuo profilo. Puoi tenerne fino a 3, e rinominarli o ritirarli in Impostazioni, alla voce Alias. Usare di nuovo lo stesso alias collega quei tavoli tra loro, quindi scegline uno nuovo quando vuoi ripartire da zero.",
    "Un alias es un nombre aparte con el que puedes sentarte a una mesa. Nadie puede relacionarlo contigo, no tiene foto ni ciudad y sus mesas nunca aparecen en tu perfil. Puedes guardar hasta 3, y cambiarles el nombre o retirarlos en Ajustes, en Alias. Usar el mismo alias otra vez relaciona esas mesas entre sí, así que elige uno nuevo cuando quieras empezar de cero.",
    "Το ψευδώνυμο είναι ένα ξεχωριστό όνομα με το οποίο μπορείς να πάρεις καρέκλα. Κανείς δεν μπορεί να το συνδέσει με σένα, δεν έχει φωτογραφία ούτε πόλη και τα τραπέζια του δεν εμφανίζονται ποτέ στο προφίλ σου. Μπορείς να κρατήσεις έως 3 και να τα μετονομάσεις ή να τα αποσύρεις στις Ρυθμίσεις, στην ενότητα Ψευδώνυμα. Αν χρησιμοποιήσεις ξανά το ίδιο ψευδώνυμο, αυτά τα τραπέζια συνδέονται μεταξύ τους, οπότε διάλεξε καινούργιο όταν θέλεις να ξεκινήσεις από την αρχή."],
 G:["Un alias è un nome separato: nessuno può collegarlo a te e i suoi tavoli non compaiono mai sul tuo profilo. Gestisci i tuoi alias in Impostazioni.",
    "Un alias es un nombre aparte: nadie puede relacionarlo contigo y sus mesas nunca aparecen en tu perfil. Gestionas tus alias en Ajustes.",
    "Το ψευδώνυμο είναι ένα ξεχωριστό όνομα: κανείς δεν μπορεί να το συνδέσει με σένα και τα τραπέζια του δεν εμφανίζονται ποτέ στο προφίλ σου. Διαχειρίζεσαι τα ψευδώνυμά σου στις Ρυθμίσεις."]}
def dict_add(s,keys):
    add=''.join(json.dumps(k,ensure_ascii=False)+':'+json.dumps(D[k],ensure_ascii=False)+',' for k in keys if json.dumps(k,ensure_ascii=False)+':[' not in s)
    return s.replace('window.TCI18N_DICT={','window.TCI18N_DICT={'+add,1) if add else s
s=open(FAQ).read();o=s
if '<!--tc-alias-faq-->' not in s:
    anchor='<section class="grp" id="privacy"><h2>Privacy and safety</h2>\n'
    i=s.find('</details>',s.find(anchor))+len('</details>')
    s=s[:i]+'\n <details><!--tc-alias-faq--><summary><span>'+Q+'</span><svg><use href="#i-plus"/></svg></summary><p>'+A+'</p></details>'+s[i:]
s=dict_add(s,[Q,A])
if s!=o: open(FAQ,'w').write(s);print('patched',FAQ)
s=open(GUI).read();o=s
if '<!--tc-alias-help-->' not in s:
    k='<p><!--tc-climit-help-->'
    i=s.find('</p>',s.find(k))+4
    s=s[:i]+'<p><!--tc-alias-help-->'+G+'</p>'+s[i:]
s=dict_add(s,[G])
if s!=o: open(GUI,'w').write(s);print('patched',GUI)
d='i18n/dict-el.txt';t=open(d).read()
new=''.join(f'{k}|{D[k][2]}\n' for k in (Q,A,G) if f'\n{k}|' not in '\n'+t)
if new: open(d,'a').write(new);print('dict-el +',new.count('\n'))
