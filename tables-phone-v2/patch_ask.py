# "Tables people are asking for": the suggest card (Gabriele 2026-12-05). Title "Have a suggestion for a
# table?", a label "Offer some coins for the host" above the coin choices in the form, a short inspiring line with no coin numbers, teal "Suggest a topic" button (all widths).
# On phones the card is narrower (tp2.css) so the asked-for tables show to its right.
# Re-run after rebuilding help/live-pages/agenda.html or re-running table-ideas/patch.py. Idempotent.
import pathlib, sys, json, re
root = pathlib.Path(__file__).resolve().parent.parent
f = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "help/live-pages/agenda.html"
s = f.read_text()
OLD_T, NEW_T = "Have a topic in mind?", "Have a suggestion for a table?"
OLD_B = "Write it, choose 5 to 20 coins, and name a host if you like. You take a chair or listen in."
NEW_B = "Name a conversation you'd love to have. If others want it too, someone will host it."
old = '<span class="tci-t">' + OLD_T + '</span><span class="tci-sm">' + OLD_B + '</span><div class="tci-act"><button type="button" class="tci-b" data-tci-ask>'
new = '<span class="tci-t">' + NEW_T + '</span><span class="tci-sm">' + NEW_B + '</span><div class="tci-act"><button type="button" class="tci-b pri" data-tci-ask>'
if new not in s:
    assert s.count(old) == 1, "suggest card not found"
    s = s.replace(old, new)
LBL = "Offer some coins for the host"
OLD_L = "Offer some TimeCoins to the future host"
s = s.replace('<span class="tci-sm">' + OLD_L + '</span>', '<span class="tci-sm">' + LBL + '</span>')
s = re.sub(re.escape(json.dumps(OLD_L, ensure_ascii=False)) + r':\[[^\]]*\],', '', s)
o2 = '</option>`).join("")}</select>${step()}${hostSel()}'
n2 = '</option>`).join("")}</select><span class="tci-sm">' + LBL + '</span>${step()}${hostSel()}'
if n2 not in s and 'tci-sm tci-lq' not in s:
    assert s.count(o2) == 1, "suggest form not found"
    s = s.replace(o2, n2)
D = {LBL: ["Offri qualche moneta per chi ospita", "Ofrece algunas monedas para quien organiza", "Πρόσφερε μερικά νομίσματα για τον οικοδεσπότη"],
     NEW_T: ["Hai un suggerimento per un tavolo?", "¿Tienes una sugerencia para una mesa?", "Έχεις μια πρόταση για τραπέζι;"],
     NEW_B: ["Proponi una conversazione che ti piacerebbe fare. Se interessa anche ad altri, qualcuno la ospiterà.",
             "Propón una conversación que te encantaría tener. Si otros también la quieren, alguien la organizará.",
             "Πρότεινε μια συζήτηση που θα ήθελες πολύ να κάνεις. Αν τη θέλουν κι άλλοι, κάποιος θα τη φιλοξενήσει."]}
head = 'window.TCI18N_DICT={'
assert s.count(head) == 1
for k, v in D.items():
    key = json.dumps(k, ensure_ascii=False) + ':'
    if key not in s:
        s = s.replace(head, head + key + json.dumps(v, ensure_ascii=False) + ',', 1)
# "?" after the coin label opens the same "How this works" pop-up as the row heading (Gabriele 2026-12-05)
HELP = '<a class="tci-help" href="../timecapsule-faq.html#ideas" target="_top" aria-label="How this works" aria-haspopup="dialog" title="How this works">?</a>'
lbl_old = '<span class="tci-sm">' + LBL + '</span>${step()}'
lbl_new = '<span class="tci-sm tci-lq"><span>' + LBL + '</span>' + HELP + '</span>${step()}'
if lbl_new not in s:
    assert s.count(lbl_old) == 1, "coin label not found"
    s = s.replace(lbl_old, lbl_new)
css = '<style id="tci-lq">.tci-lq{display:flex;align-items:center;gap:8px}.tci-lq .tci-help{margin-left:6px}</style>'
if 'id="tci-lq"' not in s:
    s = s.replace('</head>', css + '</head>', 1)
f.write_text(s)
print("suggest card patched", f)
