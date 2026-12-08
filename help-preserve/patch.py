#!/usr/bin/env python3
"""Guides + FAQ for the after-the-table vote (Gabriele 2026-12-08): no live transcript; the table votes
"Is this conversation worth preserving?"; appear choice only once preserved; No voters left out unless
they join; next rounds (Plan round N, earlier guests pre-ticked, Ask for a chair, Withdraw); more invited
than chairs. Notes lose the Transcript action. New strings EN/IT/ES (Greek paused).
Usage: python3 help-preserve/patch.py   (patches help/timecapsule-guides.html and help/timecapsule-faq.html;
run after rebuilding them, before fouc/). Idempotent."""
import re, json

def rep(s, old, new, must=True):
    if old in s:
        return s.replace(old, new)
    if must and new not in s:
        raise SystemExit("not found: " + old[:80])
    return s

def add_dict(s, N):
    key = "window.TCI18N_DICT={"
    assert key in s
    for k, v in N.items():
        s = re.sub(re.escape(json.dumps(k, ensure_ascii=False)) + r':\[[^\]]*\],', "", s)
        s = s.replace(key, key + json.dumps(k, ensure_ascii=False) + ":" + json.dumps(v, ensure_ascii=False) + ",", 1)
    return s

# ---------------- GUIDES ----------------
G = "help/timecapsule-guides.html"
s = open(G, encoding="utf-8").read()
NG = {}
def t(en, it, es):
    NG[en] = [it, es]; return en

# Guide 1: Talk and listen (no live transcript)
s = rep(s, "<p>It is an open conversation: no turns to wait for. On the side you can follow the live transcript, write private notes and send a private message to anyone at the table.</p>\n   <div class=\"mini\"><div class=\"tabs\"><span class=\"on\">Transcript</span><span>Chat</span>",
        "<p>" + t("It is an open conversation: no turns to wait for. On the side you can write private notes and send a private message to anyone at the table.",
                  "È una conversazione aperta: non ci sono turni da aspettare. Di lato puoi scrivere note private e mandare un messaggio privato a chiunque sia al tavolo.",
                  "Es una conversación abierta: no hay turnos que esperar. A un lado puedes escribir notas privadas y enviar un mensaje privado a cualquiera de la mesa.") +
        "</p>\n   <div class=\"mini\"><div class=\"tabs\"><span class=\"on\">Chat</span>")
# Guide 1: new step after Rate and award
VOTE1 = ('  <li class="hp-vote"><div class="body"><h2>' + t("Preserve it, or let it go", "Preservarla o lasciarla andare", "Preservarla o dejarla ir") + '</h2><p>' +
         t("When the table ends, you answer one question: Is this conversation worth preserving? If the table says yes, it goes to Conversations with its transcript and video, joining a growing collection of ideas and perspectives, ready to inspire others and spark new conversations. Only then do you choose how you appear: as yourself or anonymously.",
           "Quando il tavolo finisce, rispondi a una sola domanda: Vale la pena preservare questa conversazione? Se il tavolo dice sì, va in Conversazioni con trascrizione e video, in una raccolta crescente di idee e prospettive, pronta a ispirare altri e ad accendere nuove conversazioni. Solo allora scegli come apparire: con il tuo nome o in forma anonima.",
           "Cuando la mesa termina, respondes una sola pregunta: ¿Merece la pena preservar esta conversación? Si la mesa dice que sí, va a Conversaciones con su transcripción y su vídeo, en una colección creciente de ideas y perspectivas, lista para inspirar a otros y encender nuevas conversaciones. Solo entonces eliges cómo apareces: con tu nombre o de forma anónima.") +
         '</p>\n   <div class="mini"><span class="ub teal">' + t("Yes, preserve it", "Sì, preservala", "Sí, presérvala") + '</span><span class="ub gh">' + t("No, let it go", "No, lasciala andare", "No, déjala ir") + '</span></div></div></li>\n')
if 'class="hp-vote"' not in s:
    i = s.find("<h2>Rate and award</h2>"); j = s.rfind("  <li>", 0, i)
    s = s[:j] + VOTE1 + s[j:]

# Guide 2: Set the table
s = rep(s, "<p>Choose up to eight chairs and the language you will speak. Decide whether to keep a transcript of the conversation. Afterwards, everyone chooses to appear as themselves or anonymously.</p>",
        "<p>" + t("Choose up to eight chairs and the language you will speak. Every table is filmed, but when the conversation ends, the people who sat decide together whether to preserve it. There is no transcript during the table.",
                  "Scegli fino a otto sedie e la lingua che parlerai. Ogni tavolo viene filmato, ma quando la conversazione finisce chi si è seduto decide insieme se preservarla. Durante il tavolo non c'è trascrizione.",
                  "Elige hasta ocho sillas y el idioma que hablarás. Todas las mesas se graban en vídeo, pero cuando termina la conversación, quienes se sentaron deciden juntos si preservarla. Durante la mesa no hay transcripción.") + "</p>")
s = rep(s, '<span class="ctr">Seats <b>8</b></span><span class="sw"><i></i>Keep a transcript of the conversation</span>', '<span class="ctr">Seats <b>8</b></span>')
# Guide 2: Invite people
s = rep(s, "Before the table, My tables shows who is coming and lets you message your guests.</p></div></li>\n  <li><div class=\"body\"><h2>Lead",
        "Before the table, My tables shows who is coming and lets you message your guests. " +
        t("You can invite more people than you have chairs: the first to accept sit, and the others get the next chair that frees up.",
          "Puoi invitare più persone delle sedie che hai: siedono i primi che accettano, e gli altri ricevono la prima sedia che si libera.",
          "Puedes invitar a más personas de las sillas que tienes: se sientan los primeros que aceptan, y los demás reciben la primera silla que se libere.") +
        "</p></div></li>\n  <li><div class=\"body\"><h2>Lead")
# Guide 2: Close well + new step Plan the next round
s = rep(s, "<p>A few minutes before the end, ask each chair for one last thought. Then choose End table. Your guests rate the table and can award you TimeCoins.</p>",
        "<p>" + t("A few minutes before the end, ask each chair for one last thought. Then choose End table. Everyone decides whether the conversation is preserved, rates the table and can award you TimeCoins.",
                  "Qualche minuto prima della fine, chiedi a ogni sedia un ultimo pensiero. Poi scegli Chiudi il tavolo. Tutti decidono se preservare la conversazione, valutano il tavolo e possono darti dei TimeCoins.",
                  "Unos minutos antes del final, pide a cada silla una última idea. Luego elige Terminar la mesa. Todos deciden si se preserva la conversación, valoran la mesa y pueden darte TimeCoins.") + "</p>")
ROUND = ('  <li class="hp-round"><div class="body"><h2>' + t("Plan the next round", "Pianifica il prossimo giro", "Planifica la próxima ronda") + '</h2><p>' +
         t("A preserved conversation can go on. On its page, Plan round (with the next number, such as Plan round 2) opens Host a table with the same question, and everyone from the last round is already ticked to be invited. People who weren't there can ask for a chair, and you choose who's invited.",
           "Una conversazione preservata può continuare. Nella sua pagina, Pianifica il giro (con il numero successivo, per esempio Pianifica il giro 2) apre Ospita un tavolo con la stessa domanda, e chi era al giro precedente è già spuntato tra gli invitati. Chi non c'era può chiedere una sedia, e sei tu a scegliere chi invitare.",
           "Una conversación preservada puede seguir. En su página, Planifica la ronda (con el número siguiente, por ejemplo Planifica la ronda 2) abre Organiza una mesa con la misma pregunta, y quienes estuvieron en la última ronda ya aparecen marcados para invitar. Quienes no estuvieron pueden pedir una silla, y tú eliges a quién invitas.") +
         '</p>\n   <div class="mini"><span class="ub vio">' + t("Plan round 2", "Pianifica il giro 2", "Planifica la ronda 2") + '</span></div></div></li>\n')
if 'class="hp-round"' not in s:
    i = s.find("<h2>Close well</h2>"); j = s.find("</li>", i) + len("</li>\n")
    s = s[:j] + ROUND + s[j:]

# TimeCoins guide
s = rep(s, "Sitting, hosting and your own transcript stay free.", t("Sitting and hosting stay free.", "Sedersi e ospitare restano gratis.", "Sentarse y organizar siguen siendo gratis."))

# Notes guide: no transcript action
s = rep(s, "<p>Open the Notes tab and start typing. To catch a moment, tap the note icon next to a line in the transcript, and your note quotes it.</p>",
        "<p>" + t("Open the Notes tab and start typing. Notes are for you: an idea to remember, or a question for the host.",
                  "Apri la scheda Note e inizia a scrivere. Le note sono per te: un'idea da ricordare o una domanda per l'host.",
                  "Abre la pestaña Notas y empieza a escribir. Las notas son para ti: una idea que recordar o una pregunta para el anfitrión.") + "</p>")
s = re.sub(r'\s*<div class="mini gd-catch" aria-hidden="true">.*?</div></div></div>(?=<div class="mini"><div class="note">)', "", s, flags=re.S)
s = rep(s, '<div class="note"><q>Gregory: Maybe choosing is just noticing what we already are.</q>', '<div class="note">', must=False)
s = rep(s, '<span class="flag tr"><svg><use href="#i-lines"/></svg>Transcript</span></div></div></div>', '</div></div></div>', must=False)
s = rep(s, '<h2>Three ways to use a note</h2>', '<h2>' + t("Two ways to use a note", "Due modi di usare una nota", "Dos formas de usar una nota") + '</h2>')
s = re.sub(r'\s*<span class="flag tr"><svg><use href="#i-lines"/></svg>Transcript</span><p>Add the note to the transcript[^<]*</p>', "", s)
s = rep(s, "<p>A note stays private until you choose Ask or Transcript, and you confirm before a question is sent.</p>",
        "<p>" + t("A note stays private until you choose Ask, and you confirm before a question is sent.",
                  "Una nota resta privata finché non scegli Chiedi, e confermi prima che una domanda venga inviata.",
                  "Una nota sigue siendo privada hasta que eliges Preguntar, y confirmas antes de enviar una pregunta.") + "</p>")
s = rep(s, "Private notes on the side, and the three ways to use them.", t("Private notes on the side, and the two ways to use them.", "Note private a lato, e i due modi di usarle.", "Notas privadas a un lado, y las dos formas de usarlas."))

s = add_dict(s, NG)
open(G, "w", encoding="utf-8").write(s)
print("help-preserve: patched", G)

# ---------------- FAQ ----------------
F = "help/timecapsule-faq.html"
s = open(F, encoding="utf-8").read()
NF = {}
def f(en, it, es):
    NF[en] = [it, es]; return en
def qa(q, a, cls):
    return ' <details class="%s"><summary><span>%s</span><svg><use href="#i-plus"/></svg></summary><p>%s</p></details>\n' % (cls, q, a)

OLD_TR = "<p>Only when the host turns it on, and the table page tells you before you sit down. If you'd rather not be named, choose Anonymous: your words stay without your name, and you're not in any video. You can change this any time.</p></details>\n"
NEW_TR = "<p>" + f("Not during the table. When it ends, the people who sat for at least a third of it, and at least 15 minutes, answer one question: Is this conversation worth preserving? If most of those who answer within 24 hours say yes, with at least two yes, it goes to Conversations with its transcript and video. The host has one vote and breaks a tie.",
                   "Non durante il tavolo. Alla fine, chi è rimasto seduto per almeno un terzo del tempo, e almeno 15 minuti, risponde a una domanda: Vale la pena preservare questa conversazione? Se la maggior parte di chi risponde entro 24 ore dice sì, con almeno due sì, va in Conversazioni con trascrizione e video. L'host ha un voto e decide in caso di parità.",
                   "No durante la mesa. Al terminar, quienes estuvieron sentados al menos un tercio del tiempo, y al menos 15 minutos, responden una pregunta: ¿Merece la pena preservar esta conversación? Si la mayoría de quienes responden en 24 horas dice que sí, con al menos dos síes, va a Conversaciones con su transcripción y su vídeo. El anfitrión tiene un voto y desempata.") + "</p></details>\n"
EXTRA_TABLE = (
    qa(f("How do I appear in a preserved conversation?", "Come appaio in una conversazione preservata?", "¿Cómo aparezco en una conversación preservada?"),
       f("When the table preserves a conversation, we ask how you'd like to appear: as yourself, or anonymously. Anonymously, your words stay without your name, and you're left out of the video. If you don't answer within 7 days, you appear anonymously. You can change it any time, and leave out one passage or all your words.",
         "Quando il tavolo preserva una conversazione, ti chiediamo come vuoi apparire: con il tuo nome o in forma anonima. In forma anonima, le tue parole restano senza il tuo nome e tu resti fuori dal video. Se non rispondi entro 7 giorni, appari in forma anonima. Puoi cambiarlo quando vuoi e lasciare fuori un passaggio o tutte le tue parole.",
         "Cuando la mesa preserva una conversación, te preguntamos cómo quieres aparecer: con tu nombre o de forma anónima. De forma anónima, tus palabras se quedan sin tu nombre y tú quedas fuera del vídeo. Si no respondes en 7 días, apareces de forma anónima. Puedes cambiarlo cuando quieras y dejar fuera un fragmento o todas tus palabras."), "hp-q") +
    qa(f("What if I voted no?", "E se ho votato no?", "¿Y si voté que no?"),
       f("If the table still preserves it, your words and your face stay out, and others see that a participant's words aren't included. We ask you once if you'd like to join, as yourself or anonymously. If you don't answer, you stay out.",
         "Se il tavolo la preserva comunque, le tue parole e il tuo volto restano fuori, e gli altri vedono che le parole di un partecipante non sono incluse. Ti chiediamo una volta se vuoi esserci, con il tuo nome o in forma anonima. Se non rispondi, resti fuori.",
         "Si la mesa la preserva igualmente, tus palabras y tu cara quedan fuera, y los demás ven que las palabras de un participante no están incluidas. Te preguntamos una vez si quieres estar, con tu nombre o de forma anónima. Si no respondes, te quedas fuera."), "hp-q") +
    qa(f("What if the table says no?", "E se il tavolo dice no?", "¿Y si la mesa dice que no?"),
       f("The conversation isn't preserved and no transcript is made. The video stays visible only to the people at the table for 7 days, then it's deleted.",
         "La conversazione non viene preservata e non si fa nessuna trascrizione. Il video resta visibile solo a chi era al tavolo per 7 giorni, poi viene cancellato.",
         "La conversación no se preserva y no se hace ninguna transcripción. El vídeo queda visible solo para quienes estuvieron en la mesa durante 7 días, y luego se borra."), "hp-q"))
if 'class="hp-q"' not in s:
    s = rep(s, OLD_TR, NEW_TR + EXTRA_TABLE)
else:
    s = rep(s, OLD_TR, NEW_TR, must=False)

s = rep(s, "Only you. A note leaves your Notes tab only when you choose Ask, which sends it to the host, or Transcript.",
        f("Only you. A note leaves your Notes tab only when you choose Ask, which sends it to the host.",
          "Solo tu. Una nota esce dalla scheda Note solo quando scegli Chiedi, che la manda all'host.",
          "Solo tú. Una nota sale de tu pestaña Notas solo cuando eliges Preguntar, que la envía al anfitrión."))

EXTRA_HOST = (
    qa(f("Can I invite more people than I have chairs?", "Posso invitare più persone delle sedie che ho?", "¿Puedo invitar a más personas de las sillas que tengo?"),
       f("Yes. An invitation isn't a chair: the first to accept sit at the table, and the others get the next chair that frees up.",
         "Sì. Un invito non è una sedia: siedono i primi che accettano, e gli altri ricevono la prima sedia che si libera.",
         "Sí. Una invitación no es una silla: se sientan los primeros que aceptan, y los demás reciben la primera silla que se libere."), "hp-h") +
    qa(f("How do I plan another round?", "Come pianifico un altro giro?", "¿Cómo planifico otra ronda?"),
       f("Open the preserved conversation and choose Plan round in the Rounds box: the button shows the next number, such as Plan round 2. Host a table opens with the same question, and everyone from the last round is already ticked to be invited: untick anyone you like. The Rounds box also shows who would like a chair.",
         "Apri la conversazione preservata e scegli Pianifica il giro nel riquadro Giri: il pulsante mostra il numero successivo, per esempio Pianifica il giro 2. Si apre Ospita un tavolo con la stessa domanda, e chi era al giro precedente è già spuntato tra gli invitati: puoi togliere chi vuoi. Il riquadro Giri mostra anche chi vorrebbe una sedia.",
         "Abre la conversación preservada y elige Planifica la ronda en el recuadro Rondas: el botón muestra el número siguiente, por ejemplo Planifica la ronda 2. Se abre Organiza una mesa con la misma pregunta, y quienes estuvieron en la última ronda ya aparecen marcados para invitar: desmarca a quien quieras. El recuadro Rondas también muestra quién quiere una silla."), "hp-h") +
    qa(f("Can I join the next round of a conversation?", "Posso partecipare al prossimo giro di una conversazione?", "¿Puedo unirme a la próxima ronda de una conversación?"),
       f("If you were at the table, choose Ask the host for another round on the conversation's page. If you weren't, choose Ask for a chair and add a note if you like. The host chooses who's invited, and you can withdraw your request any time.",
         "Se eri al tavolo, scegli Chiedi all'host un altro giro nella pagina della conversazione. Se non c'eri, scegli Chiedi una sedia e, se vuoi, aggiungi una nota. È l'host a scegliere chi invitare, e puoi ritirare la richiesta quando vuoi.",
         "Si estuviste en la mesa, elige Pide al anfitrión otra ronda en la página de la conversación. Si no, elige Pide una silla y añade una nota si quieres. El anfitrión elige a quién invita, y puedes retirar tu solicitud cuando quieras."), "hp-h"))
if 'class="hp-h"' not in s:
    i = s.find("<span>What if someone is unkind at my table?</span>"); i = s.rfind("<details", 0, i)
    s = s[:i] + EXTRA_HOST.lstrip() + " " + s[i:]

s = add_dict(s, NF)
open(F, "w", encoding="utf-8").write(s)
print("help-preserve: patched", F)
