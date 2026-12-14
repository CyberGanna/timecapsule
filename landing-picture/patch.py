#!/usr/bin/env python3
"""Landing "How it works" picture (the Live Table mock): the side panel shows the CHAT, not the
transcript, and the EN IT ES EL toggle is gone (Gabriele 2026-12-13: "picture still shows the
transcript. Come up with an inspiring chat instead" / "get rid of the languages toggle too").
Tabs keep their order, Chat is the selected one. Sample chat is English only (data-noi18n).
Once in a while a mind-blown emoji (the product's own, emoji-mindblown/mind-blown.svg) pops on one
face with "from <name>", like the Live Table reaction (Gabriele: "add some mind blowing emojis once
in a while"). Only while the picture is on screen.
Run after landing-video (before fouc/). Idempotent."""
import re, pathlib, json
L = pathlib.Path(__file__).resolve().parent.parent / 'landing'
CHAT = [
 ("Priya", "41:00", "Mateo, “I can’t choose the wood, but I choose the cut.” I’m writing that down."),
 ("Omar", "41:02", "I came in sure of my answer. Now I’m not, and I like it."),
 ("Elena", "41:04", "The book I mentioned is The Human Condition, by Hannah Arendt. She writes about beginning something new."),
 ("Mateo", "41:08", "Four countries at this table, and it feels like one long thought."),
 ("Amara", "41:12", "Same table next week? I want to hear where this goes."),
]
SVG = re.sub(r"\s*\n\s*", "", (L.parent / 'emoji-mindblown/mind-blown.svg').read_text()).replace('<svg xmlns="http://www.w3.org/2000/svg" ', '<svg aria-hidden="true" ')
MB = '''<style id="tc-picmb-css">
.tile .tc-picmb{position:absolute;left:74%;top:50%;z-index:4;pointer-events:none;display:flex;flex-direction:column;align-items:center;gap:3px;margin-left:-22px;animation:tcpicmb 2.6s cubic-bezier(.2,.7,.3,1) forwards}
.tile .tc-picmb svg{display:block;width:44px;height:44px}
.tile .tc-picmb em{font-style:normal;font-size:10px;font-weight:600;line-height:1;padding:3px 6px;border-radius:6px;background:rgba(14,20,48,.78);color:#fff;white-space:nowrap}
@keyframes tcpicmb{0%{opacity:0;transform:translateY(0) scale(.5)}14%{opacity:1;transform:translateY(-6px) scale(1.12)}26%{transform:translateY(-10px) scale(1)}75%{opacity:1}100%{opacity:0;transform:translateY(-46px) scale(.95)}}
@media (max-width:640px){.tile .tc-picmb{margin-left:-14px}.tile .tc-picmb svg{width:28px;height:28px}.tile .tc-picmb em{display:none}}
@media (prefers-reduced-motion:reduce){.tile .tc-picmb{animation:tcpicmbf 2.2s ease forwards}@keyframes tcpicmbf{0%,80%{opacity:1}100%{opacity:0}}}
</style>
<script id="tc-picmb">(function(){var SVG=@@SVG@@;
var side=document.querySelector('.side[data-tc-chatpic]');if(!side)return;var box=side.closest('.lbody')||side.parentNode;var tiles=[].slice.call(box.querySelectorAll('.stage .tile'));if(tiles.length<2)return;
var names=tiles.map(function(t){var l=t.querySelector('.nm [data-noi18n]');return l?l.textContent.trim():''});
var seen=false,last=-1;try{new IntersectionObserver(function(e){seen=e[0].isIntersecting},{threshold:.35}).observe(box)}catch(x){seen=true}
function from(){var d=window.TCI18N_DICT&&TCI18N_DICT['from'],l=(location.hash.match(/lang=(\\w+)/)||[])[1]||'';try{l=l||localStorage.getItem('tc-lang')||''}catch(x){}var i={it:0,es:1,el:2}[l];return d&&i!=null&&d[i]?d[i]:'from'}
function pop(){if(seen&&!document.hidden){var i;do{i=Math.floor(Math.random()*tiles.length)}while(i===last);last=i;var j;do{j=Math.floor(Math.random()*tiles.length)}while(j===i);
 var d=document.createElement('div');d.className='tc-picmb';d.setAttribute('data-noi18n','');d.innerHTML=SVG+(names[j]?'<em></em>':'');if(names[j])d.querySelector('em').textContent=from()+' '+names[j];tiles[i].appendChild(d);setTimeout(function(){d.remove()},2800)}
 setTimeout(pop,5500+Math.random()*4500)}
setTimeout(pop,2500)})();</script>'''.replace('@@SVG@@', json.dumps(SVG).replace('</', '<\\/'))
TOG = '<span class="llg" data-noi18n><i>EN</i>IT ES EL</span>'
for f in ['body.html', 'timecapsule-landing.html', 'timecapsule-landing-artifact.html']:
    p = L / f; s = p.read_text(encoding='utf-8'); o = s
    s = s.replace(TOG, '')
    a = s.find('<div class="side"><div class="tabs">')
    if a >= 0 and 'data-tc-chatpic' not in s[a:a+200]:
        b = s.find('</div>\n        </div>', a)
        assert b > a, f
        seg = s[a:b]
        seg = seg.replace('<div class="side"><div class="tabs"><span class="on">Transcript</span><span>Chat</span>',
                          '<div class="side" data-tc-chatpic><div class="tabs"><span>Transcript</span><span class="on">Chat</span>')
        seg = re.sub(r'\s*<p class="lvt">.*?</p>', '', seg, flags=re.S)
        seg = seg.replace('<div class="ln cur">', '<div class="ln">')
        for name, tm, txt in CHAT:
            pat = re.compile(r'(<b data-noi18n>' + name + r'</b>(?:<span class="tchip">.*?</svg></span>)?<span data-noi18n>)[^<]*(</span></div><p data-noi18n>)[^<]*(</p>)', re.S)
            seg, n = pat.subn(lambda m: m.group(1) + tm + m.group(2) + txt + m.group(3), seg)
            assert n == 1, (f, name, n)
        s = s[:a] + seg + s[b:]
    if 'id="tc-picmb"' not in s and 'data-tc-chatpic' in s and f != 'body.html':
        k = s.rfind('</body>'); s = s[:k] + MB + '\n' + s[k:]
    if s != o: p.write_text(s, encoding='utf-8'); print('patched', f)
    else: print('unchanged', f)
