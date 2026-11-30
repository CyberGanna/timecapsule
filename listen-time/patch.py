"""After the table (host): one private, passive line about listeners. Nobody is asked
anything; the host sees how many listened and how long on average. Never counts in
ratings, TimeCoins or profiles (Gabriele 2026-11-30, "Listening time only").
Usage: python3 listen-time/patch.py"""
import json, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
HP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="5" height="7" rx="2"/><rect x="16" y="14" width="5" height="7" rx="2"/></svg>'
D = {"people listened,": ["persone hanno ascoltato,", "personas escucharon,", "άτομα άκουσαν,"],
 "on average for": ["in media per", "de media durante", "κατά μέσο όρο για"],
 "minutes.": ["minuti.", "minutos.", "λεπτά."],
 "Only you see this. It doesn't count in ratings or TimeCoins.": ["Lo vedi solo tu. Non conta nelle valutazioni né nei TimeCoins.", "Solo tú lo ves. No cuenta en las valoraciones ni en los TimeCoins.", "Το βλέπεις μόνο εσύ. Δεν μετράει στις αξιολογήσεις ούτε στα TimeCoins."]}
f = root / "library/timecapsule-library.html"
s = f.read_text()
s = re.sub(r'<!--lis-time-->.*?<!--/lis-time-->', '', s, flags=re.S)
a = '<p class="fnote" id="hSavedTx">'; k = s.index(a); e = s.index("</p>", k) + 4
blk = ('<!--lis-time--><div class="listm">' + HP + '<div><b><span data-noi18n>14</span> <span>people listened,</span></b> '
 '<span>on average for</span> <span data-noi18n>32</span> <span>minutes.</span>'
 '<small>Only you see this. It doesn\x27t count in ratings or TimeCoins.</small></div></div>'
 '<style>.listm{display:flex;gap:12px;align-items:flex-start;margin:18px 0 0;padding:14px 16px;border:1px solid var(--line,rgba(255,255,255,.1));border-radius:14px;text-align:left;font-size:14px;color:var(--soft,#C9CEEA)}'
 '.listm svg{flex:none;width:22px;height:22px;color:#2CC5C9;margin-top:1px}.listm b{color:var(--text,#E9ECF8);font-weight:600}'
 '.listm small{display:block;margin-top:4px;font-size:12px;color:var(--muted,#9AA3C7)}</style>'
 '<!--/lis-time-->')
s = s[:e] + blk + s[e:]
H = 'window.TCI18N_DICT={'; h = s.index(H) + len(H)
for k, v in D.items():
    ent = json.dumps(k, ensure_ascii=False) + ':' + json.dumps(v, ensure_ascii=False) + ','
    if ent not in s: s = s[:h] + ent + s[h:]
f.write_text(s); print("patched", f)
