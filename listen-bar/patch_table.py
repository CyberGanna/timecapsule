"""Table page (live table, no chair yet): an outlined "Listen in" next to Join table
opens the same floating audio player as the Tables page (Gabriele 2026-11-30).
Run after listen-bar/patch.py's bar.js changes. Usage: python3 listen-bar/patch_table.py"""
import json, os, re, pathlib
H = pathlib.Path(__file__).resolve().parent; root = H.parent
CSS = (H / "bar.css").read_text(); JS = (H / "bar.js").read_text()
DICT = {"Listening": ["In ascolto", "Escuchando", "Ακούς"],
 "Listening to a live table": ["In ascolto di un tavolo dal vivo", "Escuchando una mesa en vivo", "Ακούς ένα ζωντανό τραπέζι"],
 "Video": ["Video", "Vídeo", "Βίντεο"], "Hide video": ["Nascondi video", "Ocultar vídeo", "Απόκρυψη βίντεο"],
 "Full view": ["Vista completa", "Vista completa", "Πλήρης προβολή"],
 "Pause": ["Pausa", "Pausa", "Παύση"], "Play": ["Riproduci", "Reproducir", "Αναπαραγωγή"],
 "Stop listening": ["Smetti di ascoltare", "Dejar de escuchar", "Σταμάτα να ακούς"]}
HS = '<svg viewBox="0 0 24 24" aria-hidden="true" style="width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round"><path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="5" height="7" rx="2"/><rect x="16" y="14" width="5" height="7" rx="2"/></svg>'
f = root / "table-detail/timecapsule-table.html"; s = f.read_text()
OLD = '<div class="acts2"><button class="btn go" data-act="join">Join table</button>${share}</div>'
NEW = ('<div class="acts2"><button class="btn go" data-act="join">Join table</button>${hasChair()?"":`<a class="btn lsn" data-lid="td" href="../live-table/timecapsule-live-table.html#listen" target="_top" style="display:inline-flex;align-items:center;gap:8px">' + HS + '<span>Listen in</span></a>`}${share}</div>')
if OLD in s: s = s.replace(OLD, NEW)
s = re.sub(r'<style id="tc-lbar-css">.*?</style>', '', s, flags=re.S)
s = re.sub(r'<script id="tc-lbar">.*?</script>', '', s, flags=re.S)
SRC = ('window.TCLB_HREF="../live-table/timecapsule-live-table.html#listen";'
       'window.TCLB_SRC=function(){var t=T(),p=people().filter(function(x){return x!=="You"});return [{id:"td",title:t.title,theme:t.topic,people:p,talk:t.talk,src:(document.querySelector(".tdhd img")||{}).src}]};\n')
d = '(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,' + json.dumps(DICT, ensure_ascii=False) + ');\n'
i = s.rindex("</body>"); s = s[:i] + '<style id="tc-lbar-css">' + CSS + '</style><script id="tc-lbar">' + d + SRC + JS + "</script>" + s[i:]
f.write_text(s); print("patched", f.name, "listen btn" if 'data-lid="td"' in s else "NO BUTTON")
