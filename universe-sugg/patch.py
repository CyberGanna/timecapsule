"""Create a table: Suggestions come only from the person's My universe
(the books and films on their Profile), each showing its source.
Gabriele 2026-11-29. Usage: python3 universe-sugg/patch.py <page.html> ..."""
import re, sys
SP = ('const SPARKS=['
 '["Can we be happy pushing the same rock every day?","Philosophy","The Myth of Sisyphus · Camus"],'
 '["How do we stay calm about what we can\'t control?","Philosophy","Meditations · Marcus Aurelius"],'
 '["Does doing a job well make us better people?","Craft","The Craftsman · Sennett"],'
 '["Why does a house keep our memories?","Home","The Poetics of Space · Bachelard"],'
 '["Why do we leave home to find ourselves?","Travel","On the Road · Kerouac"],'
 '["What do we owe our parents as they grow old?","Books & Films","Tokyo Story · Ozu"],'
 '["How would you live if death sat at your table?","Religion","The Seventh Seal · Bergman"]];')
OLD_T = '${SPARKS.map(([q,th])=>`<button role="menuitem" data-spark="${q}" data-sth="${th}"><i style="background:${THEMES[th]||"#A9B0D6"}"></i><span>${q}</span><small>${th}</small></button>`).join("")}'
NEW_T = '<div class="sgg tcu-h">From My universe</div>${SPARKS.map(([q,th,src])=>`<button role="menuitem" data-spark="${q.replace(/\'/g,"&#39;")}" data-sth="${th}"><i style="background:${THEMES[th]||"#A9B0D6"}"></i><span data-noi18n>${q}</span><small data-noi18n>${src||th}</small></button>`).join("")}'
DICT = '"From My universe":["Dal mio universo","De mi universo","Από το σύμπαν μου"],'
for f in sys.argv[1:]:
    s = open(f, encoding="utf-8").read(); o = s
    if "tcu-h" not in s:
        s, n = re.subn(r'const SPARKS=\[\[.*?\]\];', lambda m: SP, s, count=1, flags=re.S)
        assert n == 1 and s.count(OLD_T) == 1, f
        s = s.replace(OLD_T, NEW_T)
        s = s.replace('window.TCI18N_DICT={', 'window.TCI18N_DICT={' + DICT, 1)
    if s != o: open(f, "w", encoding="utf-8").write(s); print("patched", f)
    else: print("unchanged", f)
