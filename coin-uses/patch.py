#!/usr/bin/env python3
"""Three ways to use TimeCoins (Gabriele 2026-12-27: "Let's remove all those except the back tables.
So we keep extra chairs, extra minutes and back a table").
Kept:    One more chair, Thirty more minutes, Back a table idea.
Removed: Live translated captions, Library edition, Table recap, Notes digest, Translate a transcript, Cover a school table.
What this does:
- TimeCoins page: the list under "Use your coins" is one short list of the three (no "For you" / "Pass it on" groups),
  the note under "Always free", the sample History lines, the rule view ("What coins can buy", "Paid with coins",
  "Open questions") no longer name anything that is gone.
- "Always free" (list and rule view) no longer lists the live transcript or Keep and Ask notes: neither exists any more.
- Fourth card "Something else?" (Gabriele 2026-12-28: "in the 4th empty space we could ask for suggestions? So we know
  what user would want"): Suggest turns the card into a field with Send, in place, no pop-up; then a thank-you line.
  The site has no backend: nothing is stored yet. The FAQ answer and the Guides sentence mention it too.
- Guides: "Coins you can use" names the three uses instead of "a recap of a past table".
- FAQ (Gabriele: "Update faq etc"): new question "What can I use TimeCoins for?" before "Can I buy TimeCoins?",
  with IT/ES in its own small script (tc-coin-uses-dict).
Each changed sentence is swapped everywhere in the file, so the EN key and the IT/ES lines of the dictionary follow it.
Greek is paused and left as it is. Idempotent. Run after rewards/ and coins-by-size/, before lang-dormant/ and fouc/."""
import os, re, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---------- sentences: (old, new) in EN, IT, ES ----------
TEXT = [
 # note under "Always free"
 ("Coins only pay for extras that cost us something to run, like longer video, translation or AI help.",
  "Coins only pay for extra chairs, extra minutes and backing a table idea."),
 ("Le monete pagano solo gli extra che a noi costano qualcosa, come video più lunghi, traduzione o aiuto dell'IA.",
  "Le monete pagano solo posti in più, minuti in più e il sostegno a un'idea di tavolo."),
 ("Las monedas solo pagan extras que nos cuestan algo, como vídeo más largo, traducción o ayuda de IA.",
  "Las monedas solo pagan sillas extra, minutos extra y el apoyo a una idea de mesa."),
 # rule view: paid with coins
 ("what costs us something to run, such as more chairs, longer video, live translation, AI recaps and polished library editions.",
  "extra chairs and extra minutes at a table you host, and backing a table idea."),
 ("ciò che a noi costa qualcosa, come più posti, video più lunghi, traduzione dal vivo, riassunti con l'IA ed edizioni curate per la biblioteca.",
  "posti in più e minuti in più a un tavolo che ospiti, e il sostegno a un'idea di tavolo."),
 ("lo que nos cuesta algo, como más sillas, vídeo más largo, traducción en directo, resúmenes con IA y ediciones cuidadas para la biblioteca.",
  "sillas extra y minutos extra en una mesa que organizas, y el apoyo a una idea de mesa."),
 # rule view: what coins can buy
 ("A guest receives about 4 coins per table and a host about 30, so guest extras cost about one table and host extras cost less than one hosted table.",
  "A host receives about 30 coins per table, so one more chair or thirty more minutes cost less than one hosted table."),
 ("Un ospite riceve circa 4 monete per tavolo e chi ospita circa 30, quindi gli extra per gli ospiti costano circa un tavolo e quelli per chi ospita meno di un tavolo ospitato.",
  "Chi ospita riceve circa 30 monete per tavolo, quindi un posto in più o trenta minuti in più costano meno di un tavolo ospitato."),
 ("Un invitado recibe unas 4 monedas por mesa y quien organiza unas 30, así que los extras de invitado cuestan más o menos una mesa y los de quien organiza menos de una mesa organizada.",
  "Quien organiza recibe unas 30 monedas por mesa, así que una silla más o treinta minutos más cuestan menos que una mesa organizada."),
 # rule view: open question on prices
 ("Are 5 coins for one more chair and 20 for live captions right for the pilot?",
  "Are 5 coins for one more chair and 8 for thirty more minutes right for the pilot?"),
 ("5 monete per un posto in più e 20 per i sottotitoli dal vivo vanno bene per il pilota?",
  "5 monete per un posto in più e 8 per trenta minuti in più vanno bene per il pilota?"),
 ("¿Son adecuadas 5 monedas por una silla más y 20 por subtítulos en directo para el piloto?",
  "¿Son adecuadas 5 monedas por una silla más y 8 por treinta minutos más para el piloto?"),
 # rule view: what stays free (no live transcript, no Keep and Ask notes any more)
 ("hosting with up to 8 chairs, the live transcript and your copy of it, private notes with Keep and Ask, rating", "hosting with up to 8 chairs, rating"),
 ("la trascrizione dal vivo e la tua copia, le note private con Tieni e Chiedi, ", ""),
 ("la transcripción en directo y tu copia, las notas privadas con Guardar y Preguntar, ", ""),
 # Guides: coins you can use
 ("a balance you can spend on extras, such as extra chairs at a table you host (5 TimeCoins each, up to 12 chairs) or a recap of a past table.",
  "a balance you can use for extra chairs at a table you host (5 TimeCoins each, up to 12 chairs), for extra minutes, or to back a table idea."),
 ("un saldo che puoi spendere in extra, come posti in più a un tavolo che ospiti (5 TimeCoins ciascuno, fino a 12 posti) o il riassunto di un tavolo passato.",
  "un saldo che puoi usare per posti in più a un tavolo che ospiti (5 TimeCoins ciascuno, fino a 12 posti), per minuti in più, o per sostenere un'idea di tavolo."),
 ("un saldo que puedes gastar en extras, como sitios extra en una mesa que organizas (5 TimeCoins cada uno, hasta 12 sitios) o el resumen de una mesa pasada.",
  "un saldo que puedes usar para sitios extra en una mesa que organizas (5 TimeCoins cada uno, hasta 12 sitios), para minutos extra, o para apoyar una idea de mesa."), # Guides: the suggestion card (2026-12-28). Safe to run again: once added, the old join no longer exists.
 ("or to back a table idea. Spending never", "or to back a table idea. You can also suggest another use on the TimeCoins page. Spending never"),
 ("o per sostenere un'idea di tavolo. Spendere non", "o per sostenere un'idea di tavolo. Puoi anche suggerire un altro uso nella pagina TimeCoins. Spendere non"),
 ("o para apoyar una idea de mesa. Gastar nunca", "o para apoyar una idea de mesa. También puedes sugerir otro uso en la página de TimeCoins. Gastar nunca"),
]

FAQ_Q = "What can I use TimeCoins for?"
FAQ_A = ("Three things. One more chair at a table you host: 5 TimeCoins each, up to 12 chairs. Thirty more minutes at a table you host: "
         "8 TimeCoins, once per table. Backing a table idea: 5, 10 or 20 TimeCoins behind a table you would love to see. Everything else is free. "
         "Have another idea? Suggest it on the TimeCoins page.")
W = {
 FAQ_Q: ("Per cosa posso usare i TimeCoins?", "¿Para qué puedo usar los TimeCoins?"),
 FAQ_A: ("Tre cose. Un posto in più a un tavolo che ospiti: 5 TimeCoins ciascuno, fino a 12 posti. Trenta minuti in più a un tavolo che ospiti: "
         "8 TimeCoins, una volta per tavolo. Sostenere un'idea di tavolo: 5, 10 o 20 TimeCoins per un tavolo che ti piacerebbe vedere. Tutto il resto è gratis. "
         "Hai un'altra idea? Suggeriscila nella pagina TimeCoins.",
         "Tres cosas. Una silla más en una mesa que organizas: 5 TimeCoins cada una, hasta 12 sillas. Treinta minutos más en una mesa que organizas: "
         "8 TimeCoins, una vez por mesa. Apoyar una idea de mesa: 5, 10 o 20 TimeCoins para una mesa que te gustaría ver. Todo lo demás es gratis. "
         "¿Tienes otra idea? Sugiérela en la página de TimeCoins."),
}
MARK = '<!--tc-coin-uses-->'
SG_T, SG_D, SG_PH, SG_B, SG_S, SG_OK = ("Something else?", "Tell us what else you would use TimeCoins for.", "Your idea", "Suggest", "Send",
                                        "Thank you. We read every suggestion.")
W.update({
 SG_T: ("Qualcos'altro?", "¿Algo más?"),
 SG_D: ("Dicci per cos'altro useresti i TimeCoins.", "Cuéntanos para qué más usarías los TimeCoins."),
 SG_PH: ("La tua idea", "Tu idea"), SG_B: ("Suggerisci", "Sugerir"), SG_S: ("Invia", "Enviar"),
 SG_OK: ("Grazie. Leggiamo ogni suggerimento.", "Gracias. Leemos todas las sugerencias."),
})
SUGG = ('<style id="tc-coin-sugg-css">.tcsg .tcsg-f{display:none;margin-top:10px;width:100%%;height:42px;background:var(--bg);border:1px solid var(--line);'
        'border-radius:10px;padding:0 12px;color:var(--fg);font:inherit;font-size:16px;outline:none}.tcsg .tcsg-f:focus{border-color:var(--teal,#17C3C8)}'
        '.tcsg.on .tcsg-f{display:block}.tcsg.done .go{display:none}</style>'
        '<script id="tc-coin-sugg">(function(){var st=0,val="";var T=function(s){return(window.TCI18N&&TCI18N.t)?TCI18N.t(s):s};'
        'var ic=\'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M4 5h16v11H9l-5 4z"/><path d="M12 8v5M9.5 10.5h5"/></svg>\';'
        'window.tcSugg=function(){return \'<li class="it tcsg\'+(st==1?" on":st==2?" done":"")+\'"><span class="ic">\'+ic+\'</span><div class="tx"><b>\'+T(%s)+\'</b>'
        '<span>\'+T(st==2?%s:%s)+\'</span><input class="tcsg-f" type="text" maxlength="200" autocomplete="off" value="\'+val.replace(/&/g,"&amp;").replace(/"/g,"&quot;").replace(/</g,"&lt;")+\'" placeholder="\'+T(%s)+\'" aria-label="\'+T(%s)+\'"></div>'
        '<div class="go"><span class="price"><span>&nbsp;</span></span><button class="btn \'+(st==1?"teal":"ghost")+\'" type="button" data-sugg\'+(st==1&&!val.trim()?" disabled":"")+\'>\'+T(st==1?%s:%s)+\'</button></div></li>\'};'
        'function draw(focus){var li=document.querySelector(".tcsg");if(!li)return;var t=document.createElement("ul");t.innerHTML=tcSugg();var n=t.firstChild;li.replaceWith(n);'
        'var f=n.querySelector(".tcsg-f");f.value=val;if(focus)f.focus()}'
        'function send(){if(!val.trim())return;st=2;val="";draw()}'
        'document.addEventListener("click",function(e){if(!e.target.closest("[data-sugg]"))return;if(st==0){st=1;draw(1)}else if(st==1)send()});'
        'document.addEventListener("input",function(e){if(!e.target.classList||!e.target.classList.contains("tcsg-f"))return;val=e.target.value;'
        'var b=document.querySelector("[data-sugg]");if(b)b.disabled=!val.trim()});'
        'document.addEventListener("keydown",function(e){if(e.key=="Enter"&&e.target.classList&&e.target.classList.contains("tcsg-f"))send()});'
        '})();</script>') % tuple(json.dumps(x, ensure_ascii=False) for x in (SG_T, SG_OK, SG_D, SG_PH, SG_PH, SG_S, SG_B))

def add_dict(h):
    h = re.sub(r'<script id="tc-coin-uses-dict">.*?</script>', '', h, flags=re.S)
    m = re.search(r'<script id="tc-i18n">.*?</script>', h, flags=re.S)
    if not m: return h
    d = {k: [v[0], v[1], k] for k, v in W.items()}
    tag = ('<script id="tc-coin-uses-dict">(function(D,N){if(D)for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,'
           + json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + ');</script>')
    return h[:m.end()] + tag + h[m.end():]

def help_page(h):
    h = text(h)
    a = '<details><summary><span>Can I buy TimeCoins?</span>'
    if a in h and FAQ_Q not in h:
        h = h.replace(a, '<details>%s<summary><span>%s</span><svg><use href="#i-plus"/></svg></summary><p>%s</p></details>\n ' % (MARK, FAQ_Q, FAQ_A) + a, 1)
    h = h.replace('Everything else is free.</p>', 'Everything else is free. Have another idea? Suggest it on the TimeCoins page.</p>')
    if '<span>%s</span>' % FAQ_Q in h: h = add_dict(h)
    return h

GONE = ['cap', 'book', 'recap', 'notes', 'lang', 'school']

def text(h):
    for a, b in TEXT:
        h = h.replace(a, b)
    return h

def coins_page(h):
    h = text(h)
    # the six uses that are gone: their line in the list, and their icon
    for i in GONE:
        h = re.sub(r"\n \{id:'%s',g:'[a-z]+',n:'[^\n]*\},?" % i, '', h)
    h = re.sub(r"(\{id:'idea',[^\n]*\}),(\n\];)", r'\1\2', h)
    # one short list, no groups
    h = re.sub(r'<div class="grp"><h3>For the tables you host</h3><ul class="items" data-g="host"></ul></div>\s*'
               r'<div class="grp"><h3>For you</h3><ul class="items" data-g="you"></ul></div>\s*'
               r'<div class="grp"><h3>Pass it on</h3><ul class="items" data-g="give"></ul></div>',
               '<div class="grp"><ul class="items" data-g="all"></ul></div>', h)
    h = h.replace("['host','you','give'].forEach(g=>{$(`[data-g=\"${g}\"]`).innerHTML=X.filter(x=>x.g===g).map(",
                  "['all'].forEach(g=>{$(`[data-g=\"${g}\"]`).innerHTML=X.map(")
    # fourth card: "Something else?" asks for suggestions, in place
    h = re.sub(r'<style id="tc-coin-sugg-css">.*?</style><script id="tc-coin-sugg">.*?</script>', '', h, flags=re.S)
    a = '<script>\n(function(){\nconst $=s=>document.querySelector(s)'
    if a in h:
        h = h.replace(a, SUGG + a, 1)
        h = h.replace("""data-use="${x.id}"${dis?' disabled':''}>Use</button></div></li>`}).join('')});""",
                      """data-use="${x.id}"${dis?' disabled':''}>Use</button></div></li>`}).join('')+(window.tcSugg?tcSugg():'')});""")
        h = add_dict(h)
    # sample History: only uses that still exist
    h = h.replace("['out','Mon 2 Nov','Library edition','“Can a city be kind?”',15]",
                  "['out','Mon 2 Nov','Thirty more minutes','“Can a city be kind?”',8]")
    h = h.replace("['out','Thu 29 Oct','Table recap','“Where is home?”',3]",
                  "['out','Thu 29 Oct','Back a table idea','“Where is home?”',5]")
    # "Always free": the live transcript and Keep and Ask notes no longer exist
    h = h.replace('"The live transcript and your copy of it","Private notes, Keep and Ask",', '')
    # the sheet's small notes for captions and the library edition
    h = h.replace(":cur.id==='cap'?T('Captions use the transcript, so they only run if the table keeps one.')"
                  ":cur.id==='book'?T('Every guest is asked first. If anyone says no, nothing is charged.'):'';", ":'';")
    # rule view: no school tables question, no "anyone who sat there" extras
    h = re.sub(r'\s*<li><b>School tables\.</b>[^\n]*</li>', '', h)
    h = h.replace("x.g==='host'?'Host':x.g==='you'?'Anyone who sat there':'Anyone'", "x.g==='host'?'Host':'Anyone'")
    return h

JOBS = [
 (coins_page, ['timecoins/body.html', 'timecoins/timecapsule-timecoins.html', 'help/live-pages/coins.html']),
 (help_page, ['help/faq-body.html', 'help/guides-body.html', 'help/timecapsule-guides.html', 'help/timecapsule-faq.html']),
 (text, ['legal/guides-live.html', 'legal/timecapsule-legal.html', 'help/dict-help.txt', 'timecoins/dict-coins.txt']),
]
if __name__ == '__main__':
    for fn, files in JOBS:
        for f in files:
            p = os.path.join(ROOT, f)
            if not os.path.exists(p): continue
            h = o = open(p, encoding='utf8').read()
            h = fn(h)
            if h != o:
                open(p, 'w', encoding='utf8').write(h); print('coin-uses:', f)
