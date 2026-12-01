#!/usr/bin/env python3
"""Landing "Find a table": same card as the Tables page (Gabriele 2026-11-30): photo header,
hour bar, topic + LIVE N of 60 min, serif question, with host, full row of seats, N chairs free,
Listen in + Join table (live) or Save chair. Run after patch.py. Idempotent."""
import os, re, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
FILES = ["landing/body.html", "landing/timecapsule-landing.html", "landing/timecapsule-landing-artifact.html"]
PHOTOS = json.load(open(os.path.join(HERE, "photos.json")))  # Tables page sample photos, resized
MARK1 = "/*tc-lfcards*/"; MARK2 = "/*tc-lfcards2*/"
CSS = MARK2 + """
#lfList.lf-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;align-items:stretch}
.lf-cc{position:relative;display:flex;flex-direction:column;min-width:0;overflow:hidden;border-radius:20px;background:radial-gradient(120% 70% at 0% 0%,color-mix(in srgb,var(--c) 9%,transparent),transparent 60%),#20264A;box-shadow:0 1px 0 rgba(255,255,255,.04) inset,0 12px 30px rgba(5,8,25,.25)}
.lf-cc::after{content:"";position:absolute;inset:0;border:1px solid #323A6C;border-radius:inherit;pointer-events:none;z-index:4;transition:border-color .2s}
.lf-cc:hover::after{border-color:color-mix(in srgb,var(--c) 45%,#323A6C)}
.lf-cc .cc-hd{position:relative;flex:none;height:150px;overflow:hidden;background:#252B52;border-radius:19px 19px 0 0}
.lf-cc .cc-hd::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,25,54,0) 55%,rgba(32,38,74,.55))}
.lf-cc .cc-hd img{width:100%;height:100%;object-fit:cover;display:block}
.lf-cc .cc-hd.plain{display:grid;place-items:center;background:linear-gradient(135deg,color-mix(in srgb,var(--c) 16%,#20264A),color-mix(in srgb,var(--c) 5%,#20264A))}
.lf-cc .cc-hd.plain svg{width:46px;height:46px;fill:none;stroke:color-mix(in srgb,var(--c) 70%,#EEF1FF);stroke-width:1.4;stroke-linecap:round;stroke-linejoin:round;opacity:.75}
.lf-cc .cc-in{position:relative;display:flex;flex-direction:column;flex:1 1 auto;padding:22px 22px 20px}
.lf-cc .cc-hour{position:absolute;left:0;right:0;top:0;height:3px;background:rgba(238,241,255,.06)}
.lf-cc .cc-hour i{display:block;height:100%;background:#3DDC84;border-radius:0 3px 3px 0}
.lf-cc .cc-top{display:flex;align-items:center;justify-content:space-between;gap:10px;font-size:13px;color:#C9CFF0}
.lf-cc .cc-topic{display:flex;align-items:center;gap:8px;min-width:0}.lf-cc .cc-topic i{width:8px;height:8px;border-radius:50%;background:var(--c);flex:none}
.lf-cc .cc-live{font-size:13px;font-weight:600;letter-spacing:.14em;color:#3DDC84;white-space:nowrap}
.lf-cc .cc-live span{color:#A9B0D6;font-weight:400;letter-spacing:0;margin-left:6px}
.lf-cc .cc-when{font-size:12.5px;color:#A9B0D6;white-space:nowrap}
.lf-cc h4{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;font-family:Newsreader,Georgia,serif;font-weight:500;font-size:24px;line-height:1.25;padding-bottom:.12em;margin:16px 0 4px;letter-spacing:-.005em;color:#EEF1FF;text-wrap:balance}
.lf-cc .cc-host{font-size:13.5px;color:#A9B0D6}.lf-cc .cc-host b{color:#C9CFF0;font-weight:500}
.lf-cc .cc-foot{margin-top:auto;padding-top:22px;display:flex;flex-direction:column;gap:14px}
.lf-cc .cc-faces{display:flex;justify-content:space-between;gap:5px;width:100%}
.lf-cc .cc-faces>span,.lf-cc .cc-faces>em{flex:0 1 40px;min-width:0;aspect-ratio:1;border-radius:50%;overflow:hidden;display:block}
.lf-cc .cc-faces svg,.lf-cc .cc-faces img{width:100%;height:100%;display:block}
.lf-cc .cc-faces>em{box-sizing:border-box;border:1.5px dashed rgba(238,241,255,.28)}
.lf-cc .cc-seats{display:block;text-align:center;font-size:13px;color:#A9B0D6;margin-top:10px}
.lf-cc .cc-btns{display:flex;gap:12px}
.lf-cc .cc-btns a{flex:1 1 0;height:42px;border-radius:10px;display:inline-flex;align-items:center;justify-content:center;gap:7px;font-weight:600;font-size:14.5px;text-decoration:none!important;white-space:nowrap;box-sizing:border-box}
.lf-cc .cc-btns .cc-go{background:var(--lamp);color:var(--lamp-ink)!important}
.lf-cc .cc-btns .cc-go:hover{filter:brightness(1.06)}
.lf-cc .cc-btns .cc-gh{background:transparent;color:var(--fg)!important;box-shadow:inset 0 0 0 1px #3A4175}
.lf-cc .cc-btns .cc-gh:hover{box-shadow:inset 0 0 0 1px var(--fg)}
.lf-cc .cc-btns .cc-gh svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.lf-cc .cc-btns .cc-sv{background:rgba(255,255,255,.07);box-shadow:inset 0 0 0 1px rgba(255,255,255,.1);color:var(--fg)!important}
@media (max-width:1000px){#lfList.lf-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:640px){#lfList.lf-grid{grid-template-columns:minmax(0,1fr);gap:14px}.lf-cc .cc-in{padding:18px 18px 16px}.lf-cc h4{font-size:21px;margin-top:12px}.lf-cc .cc-foot{padding-top:18px}.lf-cc .cc-hd{height:128px}}
"""
ROW_RE = re.compile(r"function row\(r(?:,ix)?\)\{var c=C\[cur\],live=r\[0\]==='live';\n.*?</article>'\}", re.S)
NEW_ROW = r"""function row(r,ix){var c=C[cur],live=r[0]==='live';
    var tot=+(r[5].match(/of (\d+)/)||[0,6])[1],free=+(r[5].match(/^(\d+)/)||[0,0])[1],mins=+(r[2].match(/^(\d+)/)||[0,0])[1];
    var pi=(LFPH[cur]||[5,6,7])[ix],hd=pi!=null?'<div class="cc-hd"><img src="'+LFPIC[pi]+'" alt="" loading="lazy"></div>':'<div class="cc-hd plain"><svg viewBox="0 0 24 24" aria-hidden="true">'+TI[cur]+'</svg></div>';
    var faces=r[4].map(function(n){return '<span>'+av(n)+'</span>'}).join('')+new Array(Math.max(0,tot-r[4].length)+1).join('<em aria-hidden="true"></em>');
    var when=live?'<span class="cc-live">LIVE<span>'+mins+' of 60 min</span></span>':'<span class="cc-when"><span>'+r[2]+'</span> · <b data-noi18n style="font-weight:400">'+r[1]+'</b></span>';
    var btn=live?'<a class="cc-gh" href="'+AG+'" target="_top"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="5" height="7" rx="2"/><rect x="16" y="14" width="5" height="7" rx="2"/></svg><span>Listen in</span></a><a class="cc-go" href="'+AG+'" target="_top">Join table</a>':'<a class="cc-sv" href="'+AG+'" target="_top">Save chair</a>';
    return '<article class="lf-cc" style="--c:'+c+'">'+hd+'<div class="cc-in">'+(live?'<div class="cc-hour"><i style="width:'+Math.min(100,mins/60*100)+'%"></i></div>':'')+
      '<div class="cc-top"><span class="cc-topic"><i></i><span>'+cur+'</span></span>'+when+'</div>'+
      '<h4 data-noi18n>'+esc(r[3])+'</h4><div class="cc-host"><span>with</span> <b data-noi18n>'+r[4][0]+'</b></div>'+
      '<div class="cc-foot"><div><span class="cc-faces">'+faces+'</span><span class="cc-seats">'+free+' '+(free===1?'chair':'chairs')+' free</span></div><div class="cc-btns">'+btn+'</div></div></div></article>'}"""
RENDER_OLD = "list.innerHTML=lv.concat(up).map(row).join('');"
RENDER_NEW = "list.innerHTML=lv.concat(up).map(function(r,i){return row(r,i)}).join('');"
MAP = {"Philosophy":[5,8,6],"Science":[5,8,7],"Climate":[0,7,6],"Energy":[1,0,7],"History":[6,7,5],"Travel":[3,7,6],
       "Religion":[8,6,5],"Music":[6,5,8],"Art":[1,6,8],"Craft":[2,4,6],"Technology":[1,0,5],"Food":[4,2,6],
       "Psychology":[1,8,6],"Design":[4,1,7],"Sport":[7,3,0]}
DATA = "var LFPIC=" + json.dumps(PHOTOS) + ";var LFPH=" + json.dumps(MAP) + ";"
TR = {"Listen in":["Ascolta","Escuchar","Άκου"],"Save chair":["Tieni posto","Reservar sitio","Κράτα θέση"],
      "1 chair free":["1 posto libero","1 sitio libre","1 ελεύθερη καρέκλα"]}
for n in range(2, 9): TR[f"{n} chairs free"] = [f"{n} posti liberi", f"{n} sitios libres", f"{n} ελεύθερες καρέκλες"]
for rel in FILES:
    p = os.path.join(ROOT, rel); s = open(p, encoding="utf-8").read(); t = s
    for m in re.findall(r"'live','LIVE','(\d+) min in'", t):
        TR[f"{m} of 60 min"] = [f"{m} di 60 min", f"{m} de 60 min", f"{m} από 60 λεπτά"]
    t = re.sub(r"var LFPIC=.*?;var LFPH=\{.*?\};\n  ", "", t, count=1, flags=re.S)
    t = ROW_RE.sub(lambda m: DATA + "\n  " + NEW_ROW, t, count=1)
    t = t.replace(RENDER_OLD, RENDER_NEW)
    # drop the first card version's CSS, add this one
    a = t.find(MARK1)
    if a >= 0:
        b = t.index(".lf-res{margin-top:34px}", a); t = t[:a] + t[b:]
    a = t.find(MARK2)
    if a >= 0:
        b = t.index(".lf-res{margin-top:34px}", a); t = t[:a] + t[b:]
    if True:
        i = t.index(".lf-res{margin-top:34px}"); t = t[:i] + CSS + t[i:]
    m = re.search(r'window\.TCI18N_DICT=(\{.*?\});\n', t, re.S)
    if m:
        d = json.loads(m.group(1)); ch = False
        for k, v in TR.items():
            if k not in d: d[k] = v; ch = True
        if ch: t = t[:m.start(1)] + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + t[m.end(1):]
    if t != s: open(p, "w", encoding="utf-8").write(t); print("patched", rel)
    assert "lf-cc" in t and RENDER_NEW in t, rel
for rel, f in [("landing/dict-landing.txt", lambda k, v: f"{k}|{v[0]}|{v[1]}"), ("i18n/dict-el.txt", lambda k, v: f"{k}|{v[2]}")]:
    p = os.path.join(ROOT, rel); s = open(p, encoding="utf-8").read(); add = ""
    for k, v in TR.items():
        line = f(k, v)
        if ("\n" + k + "|") not in ("\n" + s) and line not in add: add += line + "\n"
    if add: open(p, "a", encoding="utf-8").write(("" if s.endswith("\n") else "\n") + add); print("added", rel)
