#!/usr/bin/env python3
"""Keep test tables off the Tables page (2026-12-23): question check, practice table, one live table at a time (check.js),
and live tables where the host is still alone go lower, under "Waiting for guests".
Idempotent. Run after host-steps/, edit-blocks/ and host-alone/, before lang-dormant/ and fouc/."""
import os, re, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
rd = lambda f: open(os.path.join(HERE, f), encoding='utf8').read()
B = '<style id="tc-real-css">' + rd('check.css') + '</style><script id="tc-real-js">' + rd('check.js').replace('</', '<\\/') + '</script>'
D = {"Practice table": ["Tavolo di prova", "Mesa de prueba"], "Waiting for guests": ["In attesa di ospiti", "Esperando invitados"],
     "The first chair is yours": ["Il primo posto è tuo", "La primera silla es tuya"]}
SAMPLE = '{id:41,title:"Which smell takes you back to childhood?",theme:"Home",host:"Elif",country:"Turkey",lang:"English",live:2,seats:6,people:["Elif"],talk:null},'
for f in ['help/live-pages/create.html', 'invite/pages/create.html', 'help/live-pages/agenda.html', 'invite/pages/agenda.html', 'table-detail/timecapsule-table.html']:
    p = os.path.join(ROOT, f); s = open(p, encoding='utf8').read()
    s = re.sub(r'<style id="tc-real-css">.*?</style><script id="tc-real-js">.*?</script>', '', s, flags=re.S)
    s = s.replace('window.TCI18N_DICT={', 'window.TCI18N_DICT={' + ''.join(json.dumps(k) + ':' + json.dumps(v + [k], ensure_ascii=False) + ',' for k, v in D.items() if json.dumps(k) + ':[' not in s), 1)
    if 'agenda' in f and 'tc-waitg' not in s:
        def one(a, b):
            global s
            assert s.count(a) == 1, (f, a[:60], s.count(a)); s = s.replace(a, b)
        one('const T=[\n', 'const T=[\n ' + SAMPLE + '\n')
        one('const live=vis.filter(t=>t.live).sort((a,b)=>b.live-a.live);',
            'const alone=t=>t.live&&!t.mine&&t.people.length+(S.joined.has(t.id)?1:0)<2, waitg=vis.filter(alone), live=vis.filter(t=>t.live&&!alone(t)).sort((a,b)=>b.live-a.live);')
        one('const live=T.filter(match).filter(t=>t.live).length;', 'const live=T.filter(match).filter(t=>t.live&&t.people.length>1).length;')
        m = re.search(r'<h2>Starting soon</h2>.*?</section>`;\n  }\n', s, re.S); assert m, f
        s = s[:m.end()] + '''  if((S.day==="all"||S.day==="live")&&waitg.length){
    h+=`<section class="sec tc-waitg"><div class="sh"><h2>Waiting for guests</h2><span>The first chair is yours</span></div>${box(waitg)}</section>`;
  }
''' + s[m.end():]
    i = s.rfind('</body>')
    if i >= 0 and '</template>' in s[i:]: i = -1
    s = s[:i] + B + s[i:] if i >= 0 else s + B
    open(p, 'w', encoding='utf8').write(s); print('patched', f)
