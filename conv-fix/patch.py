"""Saved conversation page: errors on conversations that have no chapters (2026-12-14).
Short conversations and the sample ones opened from the Conversations page ("cv=" links) showed
the old two-column page, an empty "More from" card, fewer faces than people, a thin transcript
and chair requests copied from "Is free will an illusion?".

1. the calm one-column page (conv-calm/) is used for every conversation, with or without chapters
2. "More from <host>" is hidden when the host has no other conversation
3. sample conversations: as many faces as people, a transcript that reads as one conversation,
   a matching summary, notes and open questions
4. host view: chair requests come from people who were not at the table (free will keeps its own)
5. My notes: the two free-will notes no longer show on other conversations
6. summaries: no full stop after a title that ends with a question mark
7. "AI summary, edited by <host>" names the real host; every sample name has its own colour

Idempotent, marker "tc-convfix". Run after bug-review/patch_conv.py and conv-calm/, before lang-dormant/ and fouc/.
  python3 conv-fix/patch.py
"""
import os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
P = os.path.join(ROOT, 'library/timecapsule-library.html')
s = open(P, encoding='utf-8').read()
if 'tc-convfix' in s:
    print('conv-fix: already patched'); raise SystemExit


def sub(t, old, new, n=1):
    assert t.count(old) == n, (t.count(old), old[:90])
    return t.replace(old, new)


# 1. calm page without chapters
s = sub(s, 'if(!c)return;\n  var tx=x.rd.tx,box=',
        'if(!c){/*tc-convfix*/if(S.scr!="save"&&window.tcCalm)tcCalm([],x.rd.tx,chList,T);return}\n  var tx=x.rd.tx,box=')

# 2. More from: stays hidden when there is nothing else
s = sub(s, 'if(tcMH)tcMH.hidden=S.role=="host";', 'if(tcMH)tcMH.hidden=S.role=="host"||!oth.length;tcReqs(r,rd);')

# 3. sample conversations
i = s.index('/*tc-cvgen:'); j = s.index('function fromHash(){tcGen();')
GEN = r'''/*tc-cvgen: a sample conversation opened from the Conversations page*/function tcGen(){try{var m=location.hash.match(/[#&]cv=([\w-]+)/);if(!m)return;
var d=JSON.parse(decodeURIComponent(escape(atob(m[1].replace(/-/g,"+").replace(/_/g,"/")))));if(!d||!d.title||!d.host)return;
var WD=["Sun","Mon","Tue","Wed","Thu","Fri","Sat"],M3=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"],mi=Math.max(0,M3.indexOf(d.mon)),dt=new Date(2026,mi,d.day||1);
var h=d.host,ns=[h];(d.names||[]).forEach(function(x){if(x&&ns.indexOf(x)<0)ns.push(x)});
var q=d.quote&&d.quote[1]?d.quote.slice():["","I need to think about that."];if(q[0]&&ns.indexOf(q[0])<0)ns.push(q[0]);
var POOL=["Lena","Marco","Ana","Sofia","Jonas","Mia","Omar","Yuki","Tom","Priya","Elif","Kofi","Amara","Nikos","Lea","Ines","Elena","Maya","David"],sd=0;for(var k=0;k<d.title.length;k++)sd=(sd*31+d.title.charCodeAt(k))%9973;
var want=Math.min(8,Math.max(ns.length,d.people||0));for(var g=0;ns.length<want&&g<POOL.length;g++){var pn=POOL[(sd+g*7)%POOL.length];if(ns.indexOf(pn)<0)ns.push(pn)}
var rest=ns.slice(1).filter(function(x){return x!=q[0]}),Q=q[0]||rest.shift()||h;if(Q==rest[0])rest.shift();
var a=rest[0]||h,b=rest[1]||a,c3=rest[2]||b,e5=rest[3]||"",lo=String(d.sub||d.topic||"this").toLowerCase(),n=Math.max(1,d.rounds||1),R=[];
var oq="Where does a view of your own come from?",oq2="What do we have to learn from others first?";
for(var i=0;i<n;i++){var x=new Date(dt);x.setDate(dt.getDate()-14*(n-1-i));var last=i==n-1,home=last?q[1]:"That I want to come back for the next round.";
var tx=[["0:03",h,"Good evening, everyone, and thank you for coming. We go round once so everybody speaks, then we follow whatever is interesting."],
["1:40",h,"The table tonight is \""+d.title+"\" Let's not start with definitions. Start with your own life. Who wants to go first?"],
["3:25",a,"I'll go. I came with a clear opinion about "+lo+", and I should admit I mostly came to defend it."],
["5:10",b,"What is the opinion?"],
["5:18",a,"That most of what people say about "+lo+" is repeated from somewhere else. Me included."],
["7:02",Q,"That's honest. I think I repeat things too. It's easier than saying what I actually think."],
["9:30",h,"What do you actually think, "+Q+"?"],
["9:41",Q,"Give me a minute. I'd like to hear someone else first."],
["11:15",c3,"Then I'll tell a small story. Last month someone asked me about "+lo+" at dinner, and I noticed I had no answer of my own. Only other people's."],
["14:48",b,"Same here. And I read a lot about it."],
["18:20",h,"So where does an answer of your own come from?"],
["19:05",a,"From something that happened to you, I think. Not from something you read."],
["22:36",b,"Or from a conversation like this one. I change my mind more easily when someone is in front of me."],
["27:05",h,Q+", you asked for a minute. We've given you almost twenty."],
["27:20",Q,"All right. I think I avoid having a view of my own on "+lo+", because then I could be wrong in front of people."],
["29:02",b,"You could be wrong in front of us. Nothing would happen."],
["29:10",a,"I've been wrong for twenty-five minutes and I'm still here."],
["33:44",h,"Let's stay with that. Does it change what you came to defend, "+a+"?"],
["34:30",a,"A little. I still hold the opinion. I hold it less tightly."],
["38:15",c3,"Can I disagree? Some things about "+lo+" you do have to learn from others first. Nobody starts from nothing."],
["40:02",b,"I don't agree yet, but I can see why you think so."],
["44:27",h,"Good. We don't have to settle it tonight."],
["49:10",h,"We're close to the hour. One sentence each: what are you taking home?"],
["49:35",a,"That I can keep an opinion and still doubt it."],
["50:02",Q,home],
["50:20",b,"That I'd like another evening on this."]];
if(c3!=b)tx.push(["50:41",c3,"That nobody starts from nothing, and that's fine."]);
if(e5)tx.push(["51:03",e5,"That listening was enough for me tonight."]);
tx.push(["52:40",h,"Then we keep it open. Thank you all."]);
R.push({summary:h+" asked everyone to start from their own life, not from definitions. "+a+" came to defend an opinion about "+lo+" and ended up holding it less tightly. "+(last?Q+" said: \""+q[1]+"\" ":"")+c3+" disagreed: some things have to be learned from others first. Left open: "+oq,
date:WD[x.getDay()]+" "+x.getDate()+" "+M3[x.getMonth()],people:ns.length,out:0,names:ns,
notes:(last?["\""+q[1]+"\" ("+Q+")"]:[]).concat(["You can keep an opinion and still doubt it. ("+a+")","Everyone spoke once before anyone spoke twice."]),open:[oq,oq2],my:null,tx:tx})}
D.byId.g={id:"g",topic:d.topic,sub:d.sub,title:d.title,col:d.col||"#F4A6D7",private:false,host:h,rounds:R}}catch(e){}}
'''
# the opening line names the table: add the full stop only when the title has no end mark of its own
GEN = GEN.replace('''"The table tonight is \\""+d.title+"\\" Let's''', '''"The table tonight is \\""+d.title+(/[?.!]$/.test(d.title)?"\\"":"\\".")+" Let's''')
assert '/[?.!]$/' in GEN
s = s[:i] + GEN + s[j:]

# 4, 5, 7. helpers placed just before render()
HELP = r'''/*tc-convfix: chair requests, my notes and colours for conversations other than free will*/
(function(N){for(var k in N)if(!AC[k])AC[k]=N[k]})({Amara:"#E07A5F",Yuki:"#3D9BE9",Kofi:"#5B8C5A",Mia:"#B06AE0",Omar:"#D98C3D",Priya:"#C2649A",Elif:"#4F9DA6",David:"#5C7BD9"});
(function(T,N){if(!T)return;for(var k in N)if(!(k in T))T[k]=N[k]})(window.TCI18N_DICT,{"AI summary, edited by the host":["Riassunto IA, modificato dall'host","Resumen IA, editado por el anfitrión"]});
var REQ0=null,REQP=[["Amara","Lagos"],["Yuki","Kyoto"],["Kofi","Accra"],["Mia","Berlin"],["Omar","Cairo"],["David","Toronto"],["Priya","Pune"]],
 REQQ=["I read the whole transcript twice. I'd love a chair next round.","You left one question open. That's exactly what I'd like to talk about."];
function tcReqs(r,rd){var u=$("reqs");if(!u)return;if(REQ0===null)REQ0=u.innerHTML;if(u.dataset.rec===r.id)return;u.dataset.rec=r.id;
 if(r.id=="free-will")u.innerHTML=REQ0;
 else{var at=(rd.names||[]).concat([r.host||"Gregory","Gabriele"]);
  u.innerHTML=REQP.filter(function(p){return at.indexOf(p[0])<0}).slice(0,2).map(function(p,i){return '<li data-n="'+esc(p[0])+'"><span class="av" style="--a:'+(AC[p[0]]||"#7C5CFF")+'" data-noi18n>'+esc(p[0][0])+'</span><div><b data-noi18n>'+esc(p[0])+'</b> <small data-noi18n>'+esc(p[1])+'</small><q data-noi18n>'+esc(REQQ[i])+'</q><div class="ra"><button type="button" class="ok">Invite</button><button type="button">Not this time</button></div></div></li>'}).join("");
  if(window.TCI18N&&TCI18N.refresh)try{TCI18N.refresh()}catch(e){}}
 $("reqN").textContent=u.querySelectorAll(".ra").length||""}
function tcMyNotes(r,rd){if(rd.my)return rd.my;if(r.id=="free-will")return ["Look up Frankfurt's cases before next round.","Gregory's point about owning a choice: ask him for the source."];
 return ["Read the open question again before the next round."].concat(rd.notes&&rd.notes[0]?["Keep: "+rd.notes[0]]:[])}
'''
s = sub(s, 'function render(){\n var r=rec(),rd=r.rounds[S.round],tl=rd.tx;', HELP + 'function render(){\n var r=rec(),rd=r.rounds[S.round],tl=rd.tx;')
a = s.index('(rd.my||["Look up Frankfurt'); b = s.index(').map(', a)
s = s[:a] + 'tcMyNotes(r,rd)' + s[b + 1:]
s = sub(s, '$("sumTag").textContent=ed?"AI summary, edited by Gregory":',
        '$("sumTag").textContent=ed?(r.host?"AI summary, edited by the host":"AI summary, edited by Gregory"):')
s = sub(s, '$("sumTag").textContent="AI summary, edited by Gregory"}sumClose()',
        '$("sumTag").textContent=rec().host?"AI summary, edited by the host":"AI summary, edited by Gregory"}sumClose()')

# 6. "Is faith a choice?". -> "Is faith a choice?"
n = s.count('?\\". ')
s = s.replace('?\\". ', '?\\" ')

open(P, 'w', encoding='utf-8').write(s)
print('conv-fix: patched (%d summaries)' % n)
