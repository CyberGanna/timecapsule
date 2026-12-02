"""TimeCapsule investor presentation (Karim's text, 2 December 2026).
Run from this folder: python3 build.py && node render.js  ->  TimeCapsule-Investor-Presentation.pdf
Reuses the CSS, fonts and cut-out logo of ../keeping-the-record/build.py (everything above its 'TOTAL =' line).
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, '..', 'keeping-the-record', 'build.py')
src = open(BASE).read()
g = {'__file__': BASE, '__name__': 'base'}
exec(compile(src[:src.index('\nTOTAL =')], BASE, 'exec'), g)
CSS, logo = g['CSS'], g['logo']

CSS += """
.four{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;margin-top:38px}
.four .card{padding:26px 24px 28px}
.four b{display:block;font-size:21px;font-weight:600;color:var(--navy);margin-bottom:10px}
.four p{font-family:'Newsreader',Georgia,serif;font-size:18.5px;line-height:1.4;color:#3A3D55}
.four em{display:block;font-style:normal;font-size:12px;font-weight:600;letter-spacing:.2em;color:var(--violet);margin-bottom:10px}
.under{font-family:'Newsreader',Georgia,serif;font-size:20px;line-height:1.45;color:#3A3D55;max-width:1000px;margin-top:30px}
.under b{font-family:'Sora',sans-serif;font-weight:600;font-size:.88em;color:var(--navy)}
.lead.sm{font-size:21px;margin-top:18px}
.choice{position:absolute;left:104px;right:104px;bottom:96px;border-left:3px solid var(--teal);padding:4px 0 4px 22px;font-family:'Newsreader',Georgia,serif;font-size:21px;line-height:1.45;color:var(--ink)}
.choice b{font-family:'Sora',sans-serif;font-weight:600;font-size:.86em;color:#0B7F83;margin-right:6px}
.cover .intro{font-family:'Newsreader',Georgia,serif;font-size:20px;line-height:1.5;color:#B9BCD6;max-width:760px;margin-top:22px}
.three.tall .card p{font-size:19px}
.tight h1{font-size:42px}
.tight .three .card{padding:24px 28px 24px}
"""

TOTAL = 10


def slide(n, body, dark=False, cls=''):
    foot = '<div class="foot">%s<span>Investor presentation &nbsp;·&nbsp; %d / %d</span></div>' % (logo(), n, TOTAL)
    return '<section class="s%s%s">%s%s</section>' % (' dark' if dark else '', ' ' + cls if cls else '', body, foot)


S = []

# 1 The world, talking
S.append('<section class="s dark cover">%s<div class="big"><div class="rule"></div>'
         '<h1><b>The world, talking</b></h1>'
         '<div class="lead">Small tables. Real people. A world of conversations.</div>'
         '<div class="intro">TimeCapsule is a new kind of social platform built around live conversations, human participation and the preservation of ideas over time.</div>'
         '<div class="ed">Investor presentation &nbsp;·&nbsp; December 2026</div></div></section>' % logo())

# 2 A changing world
S.append(slide(2, '<div class="kick">A changing world</div>'
               '<h1>AI is transforming how we <b>work, learn, create and communicate</b>.</h1>'
               '<div class="lead">As information and content become increasingly abundant, human participation, relationships and shared experiences may become more valuable.</div>'
               '<div class="quote">The question is no longer just what technology can produce, but what people can contribute to one another.</div>'))

# 3 The opportunity
S.append(slide(3, '<div class="kick">The opportunity</div>'
               '<h1>A different kind of <b>social experience</b></h1>'
               '<div class="two">'
               '<div class="card v"><h3>Today</h3><p>Most social platforms are designed around attention: feeds, algorithms, endless content and quick reactions.</p><p>They connect people, but often turn them into audiences rather than participants.</p></div>'
               '<div class="card t"><h3>What we see</h3><p>An opportunity for a different kind of social experience, one built around conversation, curiosity and continuity.</p></div>'
               '</div>'))

# 4 The idea
S.append(slide(4, '<div class="kick">The idea</div>'
               '<h1>TimeCapsule brings people together in <b>small, live virtual tables</b>.</h1>'
               '<div class="lead">People explore subjects, exchange experiences, ask questions and challenge perspectives. The format gives everyone room to participate, listen and think together.</div>'
               '<div class="quote">A good conversation doesn&rsquo;t require agreement. Its value can be in discovering a new perspective or leaving with a better question.</div>'))

# 5 How it works
S.append(slide(5, '<div class="kick">How it works</div>'
               '<h1>Find, host, back, return</h1>'
               '<div class="four">'
               '<div class="card"><em>01</em><b>Find a table</b><p>Join a live conversation or reserve a place at an upcoming one.</p></div>'
               '<div class="card"><em>02</em><b>Host a table</b><p>Bring people together around a subject.</p></div>'
               '<div class="card"><em>03</em><b>Back it</b><p>Support a conversation topic with TimeCoins so someone can host it.</p></div>'
               '<div class="card"><em>04</em><b>Return</b><p>Revisit subjects, meet again and continue the conversation.</p></div>'
               '</div>'
               '<div class="under">People suggest subjects they want to explore. Others back them with <b>Back it</b>, and a host brings the conversation to life with <b>Host it</b>. The backing goes to the host after the table takes place. TimeCoins recognize and support the people who make conversations happen.</div>'))

# 6 Conversations that continue
S.append(slide(6, '<div class="kick">Conversations that continue</div>'
               '<h1>A conversation doesn&rsquo;t have to end when <b>the table closes</b>.</h1>'
               '<div class="lead">People can return to a subject, meet again with some of the same participants, bring new people into the conversation and explore how their thinking changes.</div>'
               '<div class="quote">The conversation becomes a starting point, not an endpoint.</div>'))

# 7 Preserving the evolution of thought
S.append(slide(7, '<div class="kick">Preserving the evolution of thought</div>'
               '<h1>An archive captures what was said. <b>A history of thinking</b> reveals how ideas changed.</h1>'
               '<div class="lead sm">With participants&rsquo; consent, conversations can be preserved and revisited.</div>'
               '<div class="three tall" style="margin-top:28px">'
               '<div class="card"><b>Individuals</b><p>look back at how their perspectives evolved.</p></div>'
               '<div class="card"><b>Groups</b><p>follow the development of ideas they explored together.</p></div>'
               '<div class="card"><b>Future participants</b><p>discover the conversations that came before them.</p></div>'
               '</div>'
               '<div class="choice"><b>Preservation comes with choice.</b> Take part under your name or anonymously, leave your words out of what is kept, and change your mind later.</div>', cls='tight'))

# 8 A different network effect
S.append(slide(8, '<div class="kick">A different network effect</div>'
               '<h1>The network becomes more valuable because <b>it has a history</b>.</h1>'
               '<div class="lead">It grows through participation that brings people back. As more people contribute, the library of conversations grows, making it easier to discover people, ideas and previous conversations that enrich the next one.</div>',
               dark=True, cls='q'))

# 9 The role of AI
S.append(slide(9, '<div class="kick">The role of AI</div>'
               '<h1>AI supports the conversation. <b>People make it.</b></h1>'
               '<ul class="list">'
               '<li><b>AI helps.</b> It can help people explore subjects, organize knowledge, translate ideas and make conversations more accessible.</li>'
               '<li><b>The experience stays human.</b> People listening, responding, challenging one another and discovering things together.</li>'
               '<li><b>Never training data.</b> Conversations on TimeCapsule are never used to train AI.</li>'
               '</ul>'))

# 10 The vision
S.append(slide(10, '<div class="kick">The vision</div>'
               '<h1><b>TimeCapsule gives conversations a memory.</b></h1>'
               '<div class="lead">We believe the future needs more than platforms that compete for attention. It needs places where people can participate, contribute, connect and preserve what they discover together.</div>',
               dark=True, cls='q'))

page = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        '<title>TimeCapsule: Investor presentation</title><style>%s</style></head><body>%s</body></html>') % (CSS, '\n'.join(S))
open(os.path.join(HERE, 'slides.html'), 'w').write(page)
print('ok', len(S), 'slides')
