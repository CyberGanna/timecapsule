"""Gentle nudge toward sitting as yourself (Gabriele 2026-11-30, draft A).
One quiet line in the alias panel of the take-a-chair sheet (Tables page, Table page,
Create), under the FAQ answer on aliases, and under the Settings > Aliases lead. EN/IT/ES/EL.
Idempotent; re-run after rebuilding those pages."""
import json,subprocess
N=("Your name carries your ideas. What you say as yourself builds your profile, your TimeCoins and the "
   "Conversations you'll come back to. Under an alias, it stays at the table, but it doesn't come back to you.")
TR=["Il tuo nome porta con sé le tue idee. Quello che dici come te stesso costruisce il tuo profilo, i tuoi TimeCoins e le Conversazioni a cui tornerai. Con un alias resta al tavolo, ma non torna a te.",
    "Tu nombre lleva tus ideas. Lo que dices como tú mismo construye tu perfil, tus TimeCoins y las Conversaciones a las que volverás. Con un alias se queda en la mesa, pero no vuelve a ti.",
    "Το όνομά σου κουβαλά τις ιδέες σου. Ό,τι λες ως ο εαυτός σου χτίζει το προφίλ σου, τα TimeCoins σου και τις Συζητήσεις στις οποίες θα επιστρέφεις. Με ψευδώνυμο μένει στο τραπέζι, αλλά δεν επιστρέφει σε σένα."]
CSS='<style id="tc-alias-nudge">.alias .anudge{margin:0 0 12px;padding:10px 12px;border-left:2px solid var(--teal,#17C3C8);font-size:13px;line-height:1.5;color:var(--soft,#C9CFF0)}</style>'
def dict_add(s):
    k=json.dumps(N,ensure_ascii=False)
    return s if k+':[' in s else s.replace('window.TCI18N_DICT={','window.TCI18N_DICT={'+k+':'+json.dumps(TR,ensure_ascii=False)+',',1)
def save(f,s,o):
    if s!=o: open(f,'w').write(s);print('patched',f)
sheets=[f for f in subprocess.run(['git','grep','-l','<p class="anote">','--','*.html'],capture_output=True,text=True).stdout.split()
        if not any(x in f for x in ('/src/','body.html','profile-options'))]
for f in sheets:
    s=open(f).read();o=s
    if 'class="anudge"' not in s:
        s=s.replace('<div class="prev"><span id="apv">','<p class="anudge">'+N+'</p>\n        <div class="prev"><span id="apv">')
    if 'id="tc-alias-nudge"' not in s: s=s.replace('</body>',CSS+'</body>',1) if '</body>' in s else s+CSS
    save(f,dict_add(s),o)
f='help/timecapsule-faq.html';s=open(f).read();o=s
if 'tc-alias-nudge-faq' not in s:
    i=s.find('</p></details>',s.find('<!--tc-alias-faq-->'))+4
    s=s[:i]+'<p><!--tc-alias-nudge-faq-->'+N+'</p>'+s[i:]
save(f,dict_add(s),o)
for f in ['help/live-pages/settings.html','invite/pages/settings.html']:
    s=open(f).read();o=s
    if 'tc-alias-nudge-set' not in s:
        a=s.find('<div class="ppl" id="al"></div>')
        s=s[:a]+'<p class="lead"><!--tc-alias-nudge-set-->'+N+'</p>\n        '+s[a:]
    save(f,dict_add(s),o)
d='i18n/dict-el.txt';t=open(d).read()
if f'\n{N}|' not in '\n'+t: open(d,'a').write(f'{N}|{TR[2]}\n');print('dict-el +1')
