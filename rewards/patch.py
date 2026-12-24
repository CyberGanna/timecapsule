#!/usr/bin/env python3
"""Thank-yous for good tables (Gabriele 2026-12-24: "So no buying. Maybe award the most active users with timecoins", then "build it. Update FAQ guides").
TimeCoins can't be bought. A host gets a few TimeCoins TO USE when a table goes well:
  5  a good table: it ran 30 minutes, at least 3 guests stayed, most of them rated it well
  2  at least 3 guests rate the same table Mind-blowing (one friend's rating is not enough)
  2  a guest comes back to another of your tables  (once for each guest)
  2  a new member's first table is yours
At most 15 a week. They never count as reputation (Received, Trusted). No ranking, no "most active" list: a quiet thank-you only.
What this does:
- TimeCoins page: section "Thank-yous for good tables" above "Use your coins", two sample lines in History, the rule view,
  and every line that said coins may be bought later now says they can't be bought.
- FAQ: "Can I buy TimeCoins?" = No; two new questions. Guides: new step in the TimeCoins guide, one line in Hosting a table.
- Notifications: one sample thank-you.
New strings have IT/ES in their own small script (tc-rewards-dict), so the big dictionary line stays untouched. Greek is paused.
Idempotent. Run after help-review/ and coins-by-size/, before lang-dormant/ and fouc/. The site has no backend: this only shows and explains."""
import os, re, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARK = '<!--tc-rewards-->'

# ---------- words: EN, IT, ES ----------
W = {}
def w(en, it, es):
    W[en] = (it, es); return en

SEC_T = w("Thank-yous for good tables", "Grazie per i buoni tavoli", "Gracias por las buenas mesas")
SEC_WK = w("9 of 15 this week", "9 di 15 questa settimana", "9 de 15 esta semana")
SEC_P = w("When a table you host goes well, you get a few TimeCoins to use. They don't count as reputation, and nobody is ranked.",
          "Quando un tavolo che ospiti va bene, ricevi qualche TimeCoin da usare. Non contano come reputazione, e non c'è nessuna classifica.",
          "Cuando una mesa que organizas va bien, recibes unos TimeCoins para usar. No cuentan como reputación, y no hay ninguna clasificación.")
ROWS = [
 (w("A good table", "Un buon tavolo", "Una buena mesa"),
  w("It ran for 30 minutes, at least 3 guests stayed and most of them rated it well.",
    "È durato 30 minuti, almeno 3 ospiti sono rimasti e la maggior parte l'ha valutato bene.",
    "Duró 30 minutos, al menos 3 invitados se quedaron y la mayoría la valoró bien."), 5),
 (w("Mind-blowing feedback", "Un giudizio Illuminante", "Una valoración Alucinante"),
  w("At least 3 guests rate the same table Mind-blowing.",
    "Almeno 3 ospiti valutano lo stesso tavolo Illuminante.",
    "Al menos 3 invitados valoran la misma mesa como Alucinante."), 2),
 (w("A guest comes back", "Un ospite ritorna", "Un invitado vuelve"),
  w("Someone who sat at one of your tables takes a chair at another one. Counted once for each guest.",
    "Qualcuno che si è seduto a un tuo tavolo prende un posto a un altro. Conta una volta per ogni ospite.",
    "Alguien que se sentó en una de tus mesas toma una silla en otra. Cuenta una vez por cada invitado."), 2),
 (w("Someone's first table", "Il primo tavolo di qualcuno", "La primera mesa de alguien"),
  w("A new member sits at a table for the first time, and it's yours.",
    "Un nuovo membro si siede a un tavolo per la prima volta, ed è il tuo.",
    "Un miembro nuevo se sienta a una mesa por primera vez, y es la tuya."), 2),
]
SEC_CAP = w("At most 15 TimeCoins a week.", "Al massimo 15 TimeCoins a settimana.", "Como máximo 15 TimeCoins por semana.")
NOBUY = w("TimeCoins can't be bought. You earn them at tables.", "I TimeCoins non si comprano. Si guadagnano ai tavoli.", "Los TimeCoins no se compran. Se ganan en las mesas.")
H1 = w("Thank you: “Road trips that changed us” was a good table", "Grazie: “Road trips that changed us” è stato un buon tavolo", "Gracias: “Road trips that changed us” fue una buena mesa")
H2 = w("Thank you: Noor came back to your table", "Grazie: Noor è tornata al tuo tavolo", "Gracias: Noor volvió a tu mesa")
HS = w("To use · Not counted as reputation", "Da usare · Non conta come reputazione", "Para usar · No cuenta como reputación")
RULE_LI = (w("Thank-yous for good tables.", "Grazie per i buoni tavoli.", "Gracias por las buenas mesas."),
           w("5 when a table you host runs for 30 minutes, at least 3 guests stay and most of them rate it well. 2 when at least 3 guests rate it Mind-blowing, 2 when a guest comes back to another of your tables, counted once for each guest, and 2 when a new member's first table is yours. At most 15 a week. To use only, never reputation.",
             "5 quando un tavolo che ospiti dura 30 minuti, almeno 3 ospiti restano e la maggior parte lo valuta bene. 2 quando almeno 3 ospiti lo valutano Illuminante, 2 quando un ospite torna a un altro tuo tavolo, contato una volta per ogni ospite, e 2 quando il primo tavolo di un nuovo membro è il tuo. Al massimo 15 a settimana. Solo da usare, mai reputazione.",
             "5 cuando una mesa que organizas dura 30 minutos, al menos 3 invitados se quedan y la mayoría la valora bien. 2 cuando al menos 3 invitados la valoran como Alucinante, 2 cuando un invitado vuelve a otra de tus mesas, contado una vez por invitado, y 2 cuando la primera mesa de un miembro nuevo es la tuya. Como máximo 15 por semana. Solo para usar, nunca reputación."))
RULE_NOGIFT = w("No daily gifts, no login streaks and no buying. TimeCoins can't be bought with money.",
                "Niente regali giornalieri, niente serie di accessi e niente acquisti. I TimeCoins non si comprano con il denaro.",
                "Sin regalos diarios, sin rachas de acceso y sin compras. Los TimeCoins no se compran con dinero.")
RULE_NEVER = w("They can't be bought with money. Received counts only awards from people at your tables, so reputation can never be bought.",
               "Non si comprano con il denaro. Ricevuti conta solo ciò che ti assegnano le persone ai tuoi tavoli, quindi la reputazione non si può mai comprare.",
               "No se compran con dinero. Recibidos cuenta solo lo que te dan las personas de tus mesas, así que la reputación nunca se puede comprar.")
RULE_RANK = w("No leaderboards, no ranking by coins and no list of the most active people.",
              "Niente classifiche, nessuna graduatoria per monete e nessun elenco delle persone più attive.",
              "Sin tablas de líderes, sin clasificación por monedas y sin lista de las personas más activas.")
# FAQ
FAQ_BUY = w("No. TimeCoins can't be bought. They come from people at your tables, from good tables you host, from inviting friends and from the few you receive when you start.",
            "No. I TimeCoins non si comprano. Arrivano dalle persone ai tuoi tavoli, dai buoni tavoli che ospiti, dagli amici che inviti e dai pochi che ricevi all'inizio.",
            "No. Los TimeCoins no se compran. Vienen de las personas de tus mesas, de las buenas mesas que organizas, de invitar amigos y de los pocos que recibes al empezar.")
FAQ_Q1 = w("Do I get TimeCoins for hosting?", "Ricevo TimeCoins se ospito?", "¿Recibo TimeCoins por organizar?")
FAQ_A1 = w("Yes, when the table goes well. You get 5 TimeCoins when a table you host runs for 30 minutes, at least 3 guests stay and most of them rate it well. You get 2 more when at least 3 guests rate it Mind-blowing, when a guest comes back to another of your tables for the first time, and when a new member's first table is yours. You can get at most 15 a week.",
            "Sì, quando il tavolo va bene. Ricevi 5 TimeCoins quando un tavolo che ospiti dura 30 minuti, almeno 3 ospiti restano e la maggior parte lo valuta bene. Ne ricevi altri 2 quando almeno 3 ospiti lo valutano Illuminante, quando un ospite torna per la prima volta a un altro tuo tavolo e quando il primo tavolo di un nuovo membro è il tuo. Puoi riceverne al massimo 15 a settimana.",
            "Sí, cuando la mesa va bien. Recibes 5 TimeCoins cuando una mesa que organizas dura 30 minutos, al menos 3 invitados se quedan y la mayoría la valora bien. Recibes 2 más cuando al menos 3 invitados la valoran como Alucinante, cuando un invitado vuelve por primera vez a otra de tus mesas y cuando la primera mesa de un miembro nuevo es la tuya. Puedes recibir como máximo 15 por semana.")
FAQ_Q2 = w("Do those TimeCoins count toward Trusted?", "Quei TimeCoins contano per diventare Fidato?", "¿Esos TimeCoins cuentan para ser De confianza?")
FAQ_A2 = w("No. They are for using, for example on one more chair at your next table. Only the TimeCoins people award you count as reputation. There is no ranking of hosts and no list of the most active people.",
            "No. Sono da usare, per esempio per un posto in più al tuo prossimo tavolo. Solo i TimeCoins che le persone ti assegnano contano come reputazione. Non c'è nessuna classifica di chi ospita e nessun elenco delle persone più attive.",
            "No. Son para usar, por ejemplo en una silla más en tu próxima mesa. Solo los TimeCoins que te dan las personas cuentan como reputación. No hay clasificación de anfitriones ni lista de las personas más activas.")
# Guides
G_H = w("A thank-you for good tables", "Un grazie per i buoni tavoli", "Un gracias por las buenas mesas")
G_P = w("When a table you host goes well, you get a few TimeCoins to use: 5 for a table that ran for 30 minutes, kept at least 3 guests and was rated well, and 2 each for a table that at least 3 guests rate Mind-blowing, a guest who comes back and a new member's first table. At most 15 a week. They don't count as reputation, and nobody is ranked.",
        "Quando un tavolo che ospiti va bene, ricevi qualche TimeCoin da usare: 5 per un tavolo durato 30 minuti, con almeno 3 ospiti rimasti e valutato bene, e 2 ciascuno per un tavolo che almeno 3 ospiti valutano Illuminante, un ospite che ritorna e il primo tavolo di un nuovo membro. Al massimo 15 a settimana. Non contano come reputazione, e non c'è nessuna classifica.",
        "Cuando una mesa que organizas va bien, recibes unos TimeCoins para usar: 5 por una mesa que duró 30 minutos, mantuvo al menos 3 invitados y fue bien valorada, y 2 por cada mesa que al menos 3 invitados valoran como Alucinante, invitado que vuelve y primera mesa de un miembro nuevo. Como máximo 15 por semana. No cuentan como reputación, y no hay ninguna clasificación.")
G_NEVER = w("TimeCoins can't be bought, so reputation can't be either. Coins can't be passed on outside an award, and there are no leaderboards.",
            "I TimeCoins non si comprano, quindi nemmeno la reputazione. Le monete non si possono passare ad altri se non assegnandole, e non ci sono classifiche.",
            "Los TimeCoins no se compran, así que la reputación tampoco. Las monedas no se pueden pasar a otros salvo al darlas, y no hay tablas de líderes.")
G_ADD = " A table that goes well also brings you a few TimeCoins to use."
w("A few minutes before the end, ask each chair for one last thought. Then choose End table. Everyone decides whether the conversation is preserved, rates the table and can award you TimeCoins." + G_ADD,
  "Qualche minuto prima della fine, chiedi a ogni posto un ultimo pensiero. Poi scegli Chiudi il tavolo. Ognuno decide se la conversazione viene conservata, valuta il tavolo e può assegnarti TimeCoins. Un tavolo che va bene ti porta anche qualche TimeCoin da usare.",
  "Unos minutos antes del final, pide a cada silla una última idea. Luego elige Terminar la mesa. Cada uno decide si la conversación se conserva, valora la mesa y puede darte TimeCoins. Una mesa que va bien también te trae unos TimeCoins para usar.")
# Notifications
N_T = w("Your table stayed with people", "Il tuo tavolo è rimasto nelle persone", "Tu mesa se quedó con la gente")
N_S = w("Thank you for hosting it. Here are 5 TimeCoins to use.", "Grazie per averlo ospitato. Ecco 5 TimeCoins da usare.", "Gracias por organizarla. Aquí tienes 5 TimeCoins para usar.")

COIN = '<svg class="coin" aria-hidden="true"><use href="#coin"/></svg>'
CSS = ('<style id="tc-rewards">.tcrw .wk{letter-spacing:0;text-transform:none;font-size:13px;color:var(--mute);white-space:nowrap}'
       '.tcrw .rw{list-style:none;margin:6px 0 0;padding:0}'
       '.tcrw .rw li{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 16px;align-items:baseline;padding:14px 2px;border-bottom:1px solid rgba(58,65,117,.6)}'
       '.tcrw .rw b{font-weight:500;font-size:15px}.tcrw .rw .ds{grid-column:1;color:var(--mute);font-size:13.5px;line-height:1.45}'
       '.tcrw .rw .price{grid-column:2;grid-row:1;color:#F2C558}.tcrw .cap{margin:12px 0 0;color:var(--mute);font-size:13px}</style>\n')
SECTION = (MARK + CSS + '  <div class="sec tcrw" id="thanks">\n    <h2><span>%s</span><span class="wk only-old">%s</span></h2>\n    <p class="freenote">%s</p>\n    <ul class="rw">\n' % (SEC_T, SEC_WK, SEC_P)
           + ''.join('      <li><b>%s</b><span class="price">%s<span>%d</span></span><span class="ds">%s</span></li>\n' % (a, COIN, n, b) for a, b, n in ROWS)
           + '    </ul>\n    <p class="cap">%s</p>\n  </div>\n\n' % SEC_CAP)

def dict_tag():
    d = {k: [v[0], v[1], k] for k, v in W.items()}
    return ('<script id="tc-rewards-dict">(function(D,N){if(D)for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,'
            + json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + ');</script>')

def add_dict(h):
    h = re.sub(r'<script id="tc-rewards-dict">.*?</script>', '', h, flags=re.S)
    m = re.search(r'<script id="tc-i18n">.*?</script>', h, flags=re.S)
    return h[:m.end()] + dict_tag() + h[m.end():] if m else h

def swap_p(h, start, new):
    """replace the text of the paragraph or list item that begins with `start` (up to its closing tag)"""
    return re.sub(re.escape(start) + r'[^<]*', lambda m: new, h)

def coins_page(h):
    h = h.replace('<small>Later you may also buy coins for extras. Bought coins never count as reputation.</small>', '<small>%s</small>' % NOBUY)
    if MARK not in h:
        a = '  <div class="sec">\n    <h2><span>Use your coins</span>'
        assert a in h; h = h.replace(a, SECTION + a, 1)
    if '"Thank you: ' not in h:
        a = " ['in','Today','Awards after"
        assert a in h
        h = h.replace(a, " ['in','Today',%s,%s,5],\n ['in','Today',%s,%s,2],\n" % tuple(json.dumps(x, ensure_ascii=False) for x in (H1, HS, H2, HS)) + a, 1)
    if RULE_LI[0] not in h.split('id="v-rule"')[-1]:
        a = '    <li><b>Backed table ideas.</b>'
        assert a in h; h = h.replace(a, '    <li><b>%s</b> %s</li>\n' % RULE_LI + a, 1)
    h = swap_p(h, 'No daily gifts and no login streaks. In the future', RULE_NOGIFT)
    h = swap_p(h, 'They never turn bought coins into reputation.', RULE_NEVER)
    h = h.replace('<li>No leaderboards and no ranking by coins.</li>', '<li>%s</li>' % RULE_RANK)
    return h

def help_page(h):
    h = re.sub(r'(<span>Can I buy TimeCoins\?</span>.*?<p>)Not yet\.[^<]*', lambda m: m.group(1) + FAQ_BUY, h, flags=re.S)
    a = ' <details><summary><span>When can I rate a table?</span>'
    if a in h and FAQ_Q1 not in h.split(a)[0][-3000:]:
        h = h.replace(a, ''.join(' <details>%s<summary><span>%s</span><svg><use href="#i-plus"/></svg></summary><p>%s</p></details>\n' % (MARK, q, p) for q, p in ((FAQ_Q1, FAQ_A1), (FAQ_Q2, FAQ_A2))) + a, 1)
    a = '  <li><div class="body"><h2>Coins you can use</h2>'
    if a in h and '<h2>%s</h2>' % G_H not in h:
        h = h.replace(a, '  <li>%s<div class="body"><h2>%s</h2><p>%s</p></div></li>\n' % (MARK, G_H, G_P) + a, 1)
    for old in ("Reputation can't be bought: coins you might buy", "Reputation can&#39;t be bought: coins you might buy", "You can't buy coins, cash them out or pass them on"):
        h = swap_p(h, '<h2>What coins never do</h2><p>' + old, '<h2>What coins never do</h2><p>' + G_NEVER)
    if G_ADD not in h:
        h = h.replace('can award you TimeCoins.</p>', 'can award you TimeCoins.' + G_ADD + '</p>')
    return h

def notif_page(h):
    if json.dumps(N_T) in h or "t:'%s'" % N_T in h: return h
    a = " {id:6,g:'today',f:'tips',un:0,ic:['k','coin'],t:'Gregory tipped you 2 TimeCoins'"
    assert a in h
    return h.replace(a, " {id:13,g:'today',f:'tips',un:1,ic:['k','coin'],t:'%s',d:[{q:'Is free will an illusion?'}],say2:'%s',time:'11:20',go:'coins'},\n" % (N_T, N_S) + a, 1)

def notif_url(h, f):
    if 'coins:"' in h.split('const URL_={')[-1][:1500] or 'const URL_={' not in h: return h
    up = '../' if f.count('/') == 1 else '../../'
    return h.replace('const URL_={', 'const URL_={coins:"%stimecoins/timecapsule-timecoins.html#thanks",' % up, 1)

JOBS = [
 (coins_page, ['timecoins/body.html', 'timecoins/timecapsule-timecoins.html']),
 (help_page, ['help/faq-body.html', 'help/guides-body.html', 'help/timecapsule-faq.html', 'help/timecapsule-guides.html', 'legal/guides-live.html']),
 (notif_page, ['notifications/body.html', 'notifications/notifications.html', 'help/live-pages/notifications.html', 'invite/pages/notifications.html']),
]
for fn, files in JOBS:
    for f in files:
        p = os.path.join(ROOT, f); h = o = open(p, encoding='utf8').read()
        k = h.find('window.TCI18N_DICT={'); e = h.find('</script>', k) if k >= 0 else -1
        if k >= 0: big = h[k:e]; h = fn(h[:k] + '\0BIG\0' + h[e:]).replace('\0BIG\0', big)   # leave the big dictionary alone
        else: h = fn(h)
        if fn is notif_page: h = notif_url(h, f)
        if k >= 0: h = add_dict(h)
        if h != o: open(p, 'w', encoding='utf8').write(h); print('rewards:', f)
for f in ['timecoins/dict-coins.txt', 'help/dict-help.txt']:
    p = os.path.join(ROOT, f); h = o = open(p, encoding='utf8').read()
    for en, (it, es) in W.items():
        if ('\n' + en + '|') not in '\n' + h: h = h.rstrip('\n') + '\n' + '|'.join((en, it, es)) + '\n'
    if h != o: open(p, 'w', encoding='utf8').write(h); print('rewards:', f)
