"""Conversations: each sample card opens a conversation with ITS OWN title, topic, host and quote
(bug review 2026-12-14, items 3 and 15). Generated sample cards used to open "Is free will an illusion?".
The card passes "cv=<base64 JSON>" and the conversation page builds a short record from it.
Also: more sample quotes (fewer repeats) and the near-white poppy-field picture is dropped.
Idempotent, marker "tc-cvgen". Run before fouc/.
  python3 bug-review/patch_conv.py
"""
import os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
def wr(p, t): open(os.path.join(ROOT, p), 'w', encoding='utf-8').write(t)
def sub(t, old, new, n=1):
    assert t.count(old) == n, (t.count(old), old[:90])
    return t.replace(old, new)

C = 'help/live-pages/discussions.html'
c = rd(C)
if 'tc-cvgen' in c: print('conversations: already patched')
else:
    c = sub(c, 'function href(d){return LIB+(d.gen?"free-will":d.id)+"&as=visitor"}',
        '/*tc-cvgen: a sample card opens its own conversation*/function href(d){if(d.gen){try{return LIB+"g&cv="+btoa(unescape(encodeURIComponent(JSON.stringify({title:d.title,topic:d.topic,sub:d.sub,col:d.col,host:d.host,rounds:d.rounds,people:d.people,names:d.names,day:d.day,mon:d.mon,quote:d.quote})))).replace(/\\+/g,"-").replace(/\\//g,"_").replace(/=+$/,"")+"&as=visitor"}catch(e){}}return LIB+(d.gen?"free-will":d.id)+"&as=visitor"}')
    more = ['I arrived sure of myself and left curious.', 'Someone finally asked the question I was afraid to ask.', 'We laughed more than I expected.',
            'I heard my own idea come back better.', 'Two people disagreed and both were right.', 'I wrote one sentence down and kept it.',
            'It felt like a long walk with friends.', 'Nobody tried to win.', 'I listened more than I spoke, for once.', 'The silence in the middle said a lot.',
            'I want to bring my father next time.', 'An hour is short when people mean it.', 'We ended with a better question.', 'I did not expect to be moved.',
            'A stranger described my own life.', 'I had to explain it simply, and then I understood it.', 'We started far apart and met somewhere new.',
            'It was the example that changed my mind, not the theory.', 'I will call my sister about this.', 'The youngest person at the table taught us the most.']
    i = c.index('const QS=['); j = c.index('];', i)
    c = c[:j] + ',' + ','.join('"%s"' % q for q in more) + c[j:]
    # the poppy field in fog reads as a blank white card: use the picture next to it in the same list
    m = re.search(r'"(\d+-f00d5f5c8f07)"', c); assert m
    white = m.group(1)
    c = c.replace('"happiness-skill": "%s"' % white, '"happiness-skill": "1490730141103-6cac27aaab94"')
    c = re.sub(r'"%s", ' % white, '', c); c = re.sub(r', "%s"' % white, '', c)
    assert white not in c
    wr(C, c); print('conversations: sample cards open their own conversation; more quotes; white picture dropped')

L = 'library/timecapsule-library.html'
l = rd(L)
if 'tc-cvgen' in l: print('conversation page: already patched')
else:
    gen = ('/*tc-cvgen: a sample conversation opened from the Conversations page*/function tcGen(){try{var m=location.hash.match(/[#&]cv=([\\w-]+)/);if(!m)return;'
      'var d=JSON.parse(decodeURIComponent(escape(atob(m[1].replace(/-/g,"+").replace(/_/g,"/")))));if(!d||!d.title||!d.host)return;'
      'var WD=["Sun","Mon","Tue","Wed","Thu","Fri","Sat"],M3=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"],mi=Math.max(0,M3.indexOf(d.mon)),dt=new Date(2026,mi,d.day||1);'
      'var ns=(d.names&&d.names.length?d.names:[d.host]).slice(),h=d.host,a=ns[1]||h,b=ns[2]||a,c3=ns[3]||b,q=d.quote||[a,""],lo=String(d.sub||d.topic||"this").toLowerCase(),n=Math.max(1,d.rounds||1),R=[];'
      'var oq="What would change your mind about "+lo+"?";'
      'for(var i=0;i<n;i++){var x=new Date(dt);x.setDate(dt.getDate()-14*(n-1-i));var last=i==n-1;'
      'R.push({summary:"The table talked about \\""+d.title+"\\". "+(last&&q[1]?q[0]+" said: \\""+q[1]+"\\" ":"")+"Left open: "+oq,date:WD[x.getDay()]+" "+x.getDate()+" "+M3[x.getMonth()],people:d.people||ns.length,out:0,names:ns,'
      'notes:[last&&q[1]?"\\""+q[1]+"\\" ("+q[0]+")":"Round "+(i+1)+": everyone spoke once before anyone spoke twice."],open:[oq],my:null,'
      'tx:[["0:03",h,"Good evening, everyone. Let\'s go round once, then follow whatever is interesting."],["2:10",h,"Tonight: "+d.title+(/[?.!]$/.test(d.title)?"":".")+" Who wants to start?"],'
      '["4:32",a,"I\'ll start. I came with one view on "+lo+" and I\'m not sure I will leave with it."],["9:15",b,"Say more. What made you doubt it?"],["14:40",a,"Listening to people who live it, mostly."],'
      '["21:08",c3,"Can I offer an example from my own week?"],["27:05",q[0],q[1]||"I need to think about that."],["33:20",h,"Let\'s stay with that for a moment."],'
      '["41:12",b,"I don\'t agree yet, but I can see why you think so."],["48:50",c3,"I would like another evening on this."],["55:30",h,"Then we keep it open. Thank you all."]]})}'
      'D.byId.g={id:"g",topic:d.topic,sub:d.sub,title:d.title,col:d.col||"#F4A6D7",private:false,host:h,rounds:R}}catch(e){}}\n')
    l = sub(l, 'function fromHash(){var m=location.hash.match(/r=([a-z-]+)/);', gen + 'function fromHash(){tcGen();var m=location.hash.match(/r=([a-z-]+)/);')
    wr(L, l); print('conversation page: builds sample conversations from the link')

# My conversations: each conversation shows the same picture as on the Conversations page
# (the small built-in pool repeated the mountain and the sunset).
import json
M = 'help/live-pages/myconversations.html'
m = rd(M)
if 'tc-cvsame' in m: print('my conversations: already patched')
else:
    d = rd(C); i = d.index('CVONE='); j = d.index('}', i)
    one = {k: v for k, v in json.loads(d[i + 6:j + 1]).items() if not v.startswith('data:')}
    old = 'function cvPic(d){let h=0;'
    new = ('/*tc-cvsame*/const CVU=' + json.dumps(one) + ';function cvPic(d){if(CVU[d.id])return "https://images.unsplash.com/photo-"+CVU[d.id]+"?w=600&h=520&fit=crop&q=70&auto=format";let h=0;')
    m = sub(m, old, new); wr(M, m); print('my conversations: pictures match the Conversations page')
