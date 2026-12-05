#!/usr/bin/env python3
"""Profile v2, Conversations tab: rows become the same cards as the Conversations
and My conversations pages (topic · subtopic, title, quote, avatar stack).
Topic headings stay; the small caps subtopic labels go (the subtopic is in the card).
Usage: python3 profile-conv-cards/patch.py profile/timecapsule-profile-v2.html
Re-run after rebuilding Profile v2 (before fouc/)."""
import json, os, re, sys, html
HERE = os.path.dirname(os.path.abspath(__file__))
F = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'profile', 'timecapsule-profile-v2.html')
s = open(F, encoding='utf-8').read()
if 'id="tc-convcards"' in s:
    print('already patched'); sys.exit(0)
D = json.load(open(os.path.join(HERE, 'data.json'), encoding='utf-8'))
a = s.find('<section class="panel" id="p-lb"')
b = s.find('<p class="seeall">', a)
assert a > 0 and b > a
region = s[a:b]
start = region.find('<div class="lbt">')
head, body = region[:start], region[start:]
E = lambda x: html.escape(str(x), quote=True)
LOCK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6 10V8a6 6 0 0112 0v2h1v11H5V10zm2 0h8V8a4 4 0 00-8 0z"/></svg>'

def card(m):
    li = m.group(0)
    rid = re.search(r'data-r="([^"]+)"', li).group(1)
    title = re.search(r'<b data-noi18n>(.*?)</b>', li).group(1)
    href = re.search(r'href="([^"]+)"', li).group(1)
    d = D[rid]
    priv = 'lbpriv' in li
    rn = '<span class="rn"><span>Round</span> %d</span>' % d['rounds'] if d['rounds'] > 1 else ''
    pv = '<span class="pv">%s<span>Private</span></span>' % LOCK if priv else ''
    return ('<li class="lbr lbc%s" style="--c:%s"><a href="%s" target="_top" data-r="%s">'
            '<span class="ct"><i></i><span>%s</span><span class="sub">· <span>%s</span></span>%s%s</span>'
            '<b class="ttl" data-noi18n>%s</b>'
            '<span class="qt" data-noi18n>“%s”</span><span class="said"><span>said</span> <span data-noi18n>%s</span></span>'
            '<span class="cf">%s<span class="dt">%d <span>%s</span></span><span class="pp">%d <span>people</span></span></span>'
            '</a></li>') % (' lbpriv' if priv else '', d['col'], href, rid, E(d['topic']), E(d['sub']), rn, pv,
                            title, E(d['quote'][1]), E(d['quote'][0]), d['stack'], d['day'], d['mon'], d['people'])

body = re.sub(r'<li class="lbr[^"]*">.*?</li>', card, body, flags=re.S)
# one list per topic, no subtopic labels
body = re.sub(r'\s*<h4[^>]*>[^<]*</h4>', '', body)
body = re.sub(r'</ul>\s*<ul class="lbl">', '', body)
body = body.replace('<ul class="lbl">', '<ul class="lbl lbcs">')
s = s[:a] + head + body + s[b:]

CSS = '''<style id="tc-convcards">
#p-lb .lbt{margin:0 0 30px}
#p-lb .lbt+.lbt{border-top:0;padding-top:0}
#p-lb .lbt h3{margin:0 0 12px}
#p-lb .lbcs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;padding:0;margin:0}
#p-lb .lbc{display:block;padding:0}
#p-lb .lbc a{position:relative;display:flex;flex-direction:column;gap:10px;height:100%;box-sizing:border-box;padding:18px 18px 14px;border-radius:16px;border:1px solid var(--line);color:inherit;text-decoration:none;box-shadow:0 1px 0 rgba(255,255,255,.04) inset,0 8px 22px rgba(4,6,20,.32);transition:border-color .2s,transform .2s,box-shadow .2s}
#p-lb .lbc a:hover{border-color:#4A5290;transform:translateY(-2px);box-shadow:0 1px 0 rgba(255,255,255,.05) inset,0 10px 26px rgba(4,6,20,.4)}
#p-lb .lbc a:focus-visible{outline:2px solid var(--teal);outline-offset:3px}
#p-lb .lbc .ct{display:flex;align-items:center;gap:7px;font-size:12.5px;color:#C9CEEA;min-width:0}
#p-lb .lbc .ct i{width:7px;height:7px;border-radius:50%;background:var(--c);flex:none}
#p-lb .lbc .ct .sub{color:var(--mute);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#p-lb .lbc .ct .rn{margin-left:auto;flex:none;color:var(--mute)}
#p-lb .lbc .ct .pv{margin-left:auto;flex:none;display:inline-flex;align-items:center;gap:4px;color:var(--mute)}
#p-lb .lbc .ct .rn+.pv{margin-left:8px}
#p-lb .lbc .ct .pv svg{width:11px;height:11px}
#p-lb .lbc .ttl{font-size:16.5px;line-height:1.3;font-weight:500;text-decoration:none!important}
#p-lb .lbc .qt{font-family:'Newsreader',Georgia,serif;font-style:italic;font-size:16.5px;line-height:1.4;color:#DCE0F7;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
#p-lb .lbc .said{font-size:12.5px;color:var(--mute);margin-top:-4px}
#p-lb .lbc .cf{margin-top:auto;padding-top:12px;border-top:1px solid var(--line);display:flex;align-items:center;gap:10px;font-size:12.5px;color:var(--mute);min-width:0}
#p-lb .lbc .cf .pp{margin-left:auto;white-space:nowrap}
#p-lb .lbc .cf .dt{white-space:nowrap}
#p-lb .fc{display:flex;flex:none}
#p-lb .fc>span{width:24px;height:24px;border-radius:50%;overflow:hidden;border:2px solid var(--bg,#1B2144);margin-left:-8px;position:relative}
#p-lb .fc>span:first-child{margin-left:0}
#p-lb .fc>span.h{box-shadow:0 0 0 1.5px var(--gold,#F0C858)}
#p-lb .fc svg{width:100%;height:100%;display:block}
@media (max-width:640px){#p-lb .lbcs{grid-template-columns:1fr;gap:12px}#p-lb .lbt{margin-bottom:26px}}
</style>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@1,6..72,400&display=swap">'''
if '"said":' not in s[:s.find('</script>', s.find('window.TCI18N_DICT='))]:
    s = s.replace('window.TCI18N_DICT={', 'window.TCI18N_DICT={"said":["ha detto","dijo","είπε"],', 1)
s = s.replace('</head>', CSS + '\n</head>', 1)
open(F, 'w', encoding='utf-8').write(s)
print('patched', F)
