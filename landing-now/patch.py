#!/usr/bin/env python3
"""Home page pictures brought up to date with the product (Gabriele 2026-12-14, on the "How it works"
Live Table picture: "update this with new video conferencing. No transcript tab. New Raise hand.";
on the "Find a table" cards: "same here. Update").

1. Live Table picture (.lcall):
   - LIVE is green text with a dot and the time beside it, as on the Live Table (no green pill).
   - No Transcript tab: the panel reads Chat · Notes · People with a close cross; the People count is
     grey (violet is only for hosting).
   - "Wants to speak" tag as on the Live Table (gold on a dark backing so it reads on a photo).
   - Fourth control "Chat & notes", shown pressed because the panel is open.
   - No Trusted badges on the faces.
2. "Find a table" cards (.lf-cc) look like today's Tables page cards:
   - no border, one shadow (the card rule); real faces (the globe's face(), drawn avatar as fallback);
   - a dim "<name> is speaking" line above the faces on live cards, the name changes every 3.2 s,
     no wave (the wave only shows while listening);
   - free chairs teal dashed, the first one glows, no plus; "N chairs left" in teal;
   - cover pictures are photos, one per table (Gabriele: "Update new pictures").

New words: "Chat & notes", "N chair(s) left" get IT/ES lines (Greek is paused).
Run after landing-cards/ (patch.py, patch_v2.py) and landing-picture/, before lang-dormant/ and fouc/.
Idempotent.
  python3 landing-now/patch.py
"""
import pathlib
L = pathlib.Path(__file__).resolve().parent.parent / 'landing'
X = '<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>'
CHAT = '<span class="cb ln-on"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.4A8 8 0 1 1 21 12z"/></svg><span>Chat &amp; notes</span></span>'
import json
# cover pictures, as on the Tables page: hotlinked Unsplash photos per table title (same ids as
# tables-faces/ and conv-faces/ where the table exists there). The embedded LFPIC stays as fallback.
PICS = {
 "Is free will an illusion?": "1545987796-200677ee1011",  # web of threads
 "What makes a good question?": "1462331940025-496dfbfc7564",  # nebula
 "Is it ever right to lie?": "1558591710-4b4a1ae0f04d",  # white folds
 "Organic chemistry: how reactions really work": "1532094349884-543bc11b234d",  # lab glass
 "Chemistry without tears: a friendly start": "1507413245164-6160d8298b31",  # plasma filaments
 "Do we really need to go to Mars?": "1614728894747-a83421e2b9c9",  # Mars
 "Why is the night sky dark?": "1444703686981-a3abbc4d4fe3",  # one person under the Milky Way
 "Cities without cars: dream or plan?": "1449824913935-59a10b8d2000",  # city street
 "Is eating less meat enough?": "1542601906990-b4d3fb778b09",  # hands holding a fern
 "Green chemistry: can industry be clean?": "1448375240586-882707db888b",  # forest in mist
 "Green technology versus nuclear: what should power our future?": "1532601224476-15c79f2f7a51",  # turbines
 "Home batteries: are they worth it yet?": "1497435334941-8c899ee9e8e9",  # solar field
 "Who should own the power grid?": "1473341304170-971dccb5ac1e",  # pylons at dusk
 "Was the printing press the first internet?": "1455390582262-044cdead277a",  # pen on a letter
 "Which empire do we still live in?": "1524661135-423995f22d0b",  # old wall map
 "What should museums give back?": "1566127444979-b3d2b654e3d7",  # museum courtyard
 "The city that changed your mind": "1488646953014-85cb44e25828",  # map, camera, bag
 "Will we ever stop flying?": "1446776811953-b23d57bd21aa",  # Earth from orbit
 "Slow travel: is it worth the time?": "1474487548417-781cb71495f3",  # train in a bend
 "What do rituals give us?": "1519791883288-dc8bd696e667",  # book full of lights
 "Can we be good without God?": "1438032005730-c779502df39b",  # stained glass
 "Does anyone still listen to whole albums?": "1458560871784-56d23406c091",  # needle on a record
 "The song that raised you": "1510915361894-db8b60106cb1",  # hands on a guitar
 "Can AI write a good song?": "1507838153414-b4b713384a76",  # sheet music
 "The book that changed you": "1524995997946-a1c2e315a42f",  # curved library
 "Is AI art still art?": "1550684848-fac1c5b4e853",  # colour shapes
 "Should street art be protected?": "1547826039-bfc35e0f1ea8",  # paint strokes
 "Kitchen chemistry: why does bread rise?": "1509440159596-0249088772ff",  # bread
 "Repair, don't replace": "1530124566582-a618bc2615dc",  # worn pliers
 "Learning to knit at 40": "1452860606245-08befc0ff44b",  # tools on a bench
 "Should AI have a say in hiring?": "1485827404703-89b55fcc595e",  # small robot
 "Are phones making us lonelier?": "1508672019048-805c876b67e2",  # alone on a dock
 "Open source: who pays for it?": "1518770660439-4636190af475",  # circuit board
 "What did your grandmother cook?": "1556910103-1c02745aae4d",  # cooking together
 "Does slow food still matter?": "1504674900247-0877df9cc836",  # plates on a table
 "Can you learn to be happy?": "1465146344425-f00d5f5c8f07",  # poppies
 "Why do we put things off?": "1506439773649-6e0eb8cfb237",  # one chair on grass
 "What makes a city feel kind?": "1480714378408-67cf0d13bc1b",  # city at sunrise
 "Less, but better: does it still hold?": "1519710164239-da123dc03ef4",  # white table, one plant
 "Should sport and politics mix?": "1461896836934-ffe607ba8211",  # runner on the blocks
 "Why do we love to watch others win?": "1517649763962-0c623066013b",  # cycling race
}
R = [
 # picture: LIVE as text
 ('<span class="lpill"><i></i><span data-noi18n>LIVE · 41:12</span></span>',
  '<span class="lpill ln-live"><i></i><span data-noi18n>LIVE</span><b data-noi18n>41:12</b></span>'),
 # picture: no Transcript tab
 ('<div class="side" data-tc-chatpic><div class="tabs"><span>Transcript</span><span class="on">Chat</span>',
  '<div class="side" data-tc-chatpic><div class="tabs ln-tabs"><span class="on">Chat</span>'),
 ('<span>People <i>6</i></span></div>', '<span>People <i>6</i></span><span class="ln-x">' + X + '</span></div>'),
 # picture: Chat & notes control
 ('<span class="cb"><span class="hico">✋</span><span>Raise hand</span></span></div>',
  '<span class="cb"><span class="hico">✋</span><span>Raise hand</span></span>' + CHAT + '</div>'),
 # cards: real faces, first free chair marked
 ("""var faces=r[4].map(function(n){return '<span>'+av(n)+'</span>'}).join('')+new Array(Math.max(0,tot-r[4].length)+1).join('<em aria-hidden="true"></em>');""",
  """var faces=r[4].map(function(n){return '<span>'+(typeof face==='function'?face(n):av(n))+'</span>'}).join('')+new Array(Math.max(0,tot-r[4].length)+1).join('<em aria-hidden="true"></em>').replace('<em','<em class="ln-first"');/*tc-landnow*/"""),
 # cards: speaking line + chairs left
 ("""'<div class="cc-foot"><div><span class="cc-faces">'+faces+'</span><span class="cc-seats">'+free+' '+(free===1?'chair':'chairs')+' free</span></div>""",
  """'<div class="cc-foot">'+(live&&r[4].length>1?'<div class="ln-sp" data-p="'+r[4].join('|')+'"><b data-noi18n>'+r[4][1]+'</b> <span>is speaking</span></div>':'')+'<div><span class="cc-faces">'+faces+'</span><span class="cc-seats ln-left">'+free+' '+(free===1?'chair':'chairs')+' left</span></div>"""),
 # cards: new cover pictures
 ("function row(r,ix){var c=C[cur],live=r[0]==='live';",
  "var LNP=" + json.dumps(PICS, ensure_ascii=False).replace('</', '<\\/') + ";function row(r,ix){var c=C[cur],live=r[0]==='live';"),
 ("""'<div class="cc-hd"><img src="'+LFPIC[pi]+'" alt="" loading="lazy"></div>'""",
  """'<div class="cc-hd"><img src="'+(LNP[r[3]]?'https://images.unsplash.com/photo-'+LNP[r[3]]+'?w=760&h=320&fit=crop&q=70&auto=format':LFPIC[pi])+'" alt="" loading="lazy"></div>'"""),
]
CSS = """<style id="tc-landnow">
/* Live Table picture, as the Live Table is today */
.lcall .lpill.ln-live{padding:0;border-radius:0;background:none;color:#3DDC97;font-size:12px;font-weight:600;letter-spacing:.06em;gap:7px}
.lcall .lpill.ln-live i{width:7px;height:7px;background:#3DDC97;box-shadow:0 0 0 3px rgba(61,220,151,.2)}
.lcall .lpill.ln-live b{margin-left:2px;color:var(--soft);font-weight:500;letter-spacing:.02em}
.lcall .tabs.ln-tabs{gap:4px;align-items:center}
.lcall .tabs.ln-tabs>span{flex:1 1 0;justify-content:center;padding:7px 6px}
.lcall .tabs.ln-tabs>.ln-x{flex:none;width:28px;padding:7px 0;color:var(--mute)}
.lcall .tabs.ln-tabs i{background:rgba(255,255,255,.12);color:var(--soft)}
.lcall .hand{left:10px;top:10px;font-size:12px;color:#F2C14E;background:linear-gradient(rgba(242,193,78,.2),rgba(242,193,78,.2)),rgba(20,25,54,.82)}
.lcall .cb.ln-on{background:rgba(255,255,255,.12);border-color:rgba(169,176,214,.75)}
/* no Trusted badges on the faces (Gabriele: "lose those") */
.lcall .tile .tbadge{display:none}
@media (max-width:760px){.lcall .hand{left:4px;top:4px;padding:2px 5px;font-size:10px}}
/* Find a table cards, as the Tables page cards are today */
.lf-cc{box-shadow:0 14px 28px rgba(4,6,20,.5)}
.lf-cc::after,.lf-cc:hover::after{border-color:transparent}
.lf-cc .ln-sp{font-size:14px;line-height:1.3;color:rgba(238,241,255,.42);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.lf-cc .ln-sp b{font-weight:500;color:rgba(238,241,255,.6)}
.lf-cc .cc-faces{overflow:visible}
.lf-cc .cc-faces>em{border:1.5px dashed rgba(23,195,200,.75)}
.lf-cc .cc-faces>em.ln-first{overflow:visible;background:rgba(23,195,200,.12);box-shadow:0 0 0 5px rgba(23,195,200,.10);animation:lnglow 2.8s ease-in-out infinite}
.lf-cc .cc-seats.ln-left{color:#17C3C8;font-weight:500}
@keyframes lnglow{0%,100%{box-shadow:0 0 0 4px rgba(23,195,200,.08)}50%{box-shadow:0 0 0 7px rgba(23,195,200,.16)}}
@media (prefers-reduced-motion:reduce){.lf-cc .cc-faces>em.ln-first{animation:none}}
</style>
<script id="tc-landnow-js">(function(){
var D=window.TCI18N_DICT;if(D){var X={"Chat & notes":["Chat e note","Chat y notas"],"1 chair left":["1 posto rimasto","Queda 1 sitio"]};for(var n=2;n<=8;n++)X[n+" chairs left"]=[n+" posti rimasti","Quedan "+n+" sitios"];for(var k in X)if(!D[k])D[k]=X[k]}
setInterval(function(){if(document.hidden)return;[].forEach.call(document.querySelectorAll('.lf-cc .ln-sp[data-p]'),function(e){var p=e.getAttribute('data-p').split('|'),b=e.querySelector('b');if(!b||p.length<2)return;var x;do{x=p[Math.floor(Math.random()*p.length)]}while(x===b.textContent);b.textContent=x})},3200);
})();</script>
"""
for f in ['body.html', 'timecapsule-landing.html', 'timecapsule-landing-artifact.html']:
    p = L / f; s = p.read_text(encoding='utf-8'); o = s
    for old, new in R:
        if new in s: continue
        assert s.count(old) == 1, (f, old[:60], s.count(old))
        s = s.replace(old, new)
    a = s.find('<style id="tc-landnow">')
    if a >= 0:
        b = s.find('</script>', s.find('<script id="tc-landnow-js">', a)) + len('</script>\n')
        s = s[:a] + CSS + s[b:]
    else:
        k = s.rfind('</body>')
        s = s[:k] + CSS + s[k:] if k >= 0 else s.rstrip('\n') + '\n' + CSS
    if s != o: p.write_text(s, encoding='utf-8'); print('patched', f)
    else: print('unchanged', f)
