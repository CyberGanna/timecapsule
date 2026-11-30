"""Globe listen-in: make the voices audible again (World page and landing hero).
The browser reads the lines aloud. Some voices a device lists are silent (not downloaded)
or are novelty voices; a line read with such a voice gave no sound at all.
Now: novelty voices are skipped, a voice that has not started after 2.5 s is dropped
and the line is read again with the device's default voice, and the speech engine is
reset when listening starts (Chrome can get stuck after a page has been open a while).
Idempotent. Usage: python3 listen-voice/patch.py"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['world/timecapsule-world.html', 'landing/world-base.html', 'landing/timecapsule-landing.html',
         'landing/timecapsule-landing-artifact.html', 'help/live-pages/world.html']
A = 'const SS=window.speechSynthesis;let VO=[];'
B = 'function hush(){try{SS&&SS.cancel()}catch(e){}}'
NEW = r'''const SS=window.speechSynthesis;let VO=[];const BADV=new Set();/*tc-listen-voice*/
// skip novelty voices; a voice the device lists but cannot play is dropped after one try
const ODD=/^(Albert|Bad News|Bahh|Bells|Boing|Bubbles|Cellos|Good News|Jester|Organ|Pipe Organ|Superstar|Trinoids|Whisper|Wobble|Zarvox)\b/i;
function loadV(){try{const v=SS.getVoices();VO=v.filter(x=>/^en/i.test(x.lang)&&!ODD.test(x.name));if(!VO.length)VO=v.filter(x=>!ODD.test(x.name))}catch(e){}}
if(SS){loadV();try{SS.addEventListener("voiceschanged",loadV)}catch(e){}}
function voice(n,text,done){
  const sid=LIS.sid;let fin=false;const end=()=>{if(fin||sid!==LIS.sid)return;fin=true;done()};
  const ms=1600+text.length*60;
  setTimeout(end,ms+5000); // never wait forever on a voice
  if(!SS){setTimeout(end,ms);return}
  const h=[...n].reduce((a,c)=>(a*31+c.charCodeAt(0))>>>0,7),pool=VO.filter(v=>!BADV.has(v.name));
  const go=(v,retry)=>{let ok=false;
    try{if(SS.paused)SS.resume();
      const u=new SpeechSynthesisUtterance(text.replace(/[“”]/g,""));
      if(v)u.voice=v;u.lang=v?v.lang:"en-US";u.pitch=.82+(h%5)*.08;u.rate=.97;
      u.onstart=()=>{ok=true};u.onend=()=>{if(ok||!retry)end()};
      u.onerror=ev=>{const er=ev&&ev.error;if(sid!==LIS.sid||er==="interrupted"||er==="canceled")return;
        if(!ok&&retry){if(v)BADV.add(v.name);go(null,false)}else setTimeout(end,ms)};
      SS.speak(u);
      // no sound after 2.5 s: drop that voice and read the line with the default voice
      if(retry)setTimeout(()=>{if(ok||fin||sid!==LIS.sid)return;if(v)BADV.add(v.name);try{SS.cancel()}catch(e){}go(null,false)},2500);
    }catch(e){setTimeout(end,ms)}};
  go(pool.length?pool[h%pool.length]:null,true);
}
'''
OLD_START = 'LIS.sid++;LIS.T=T;LIS.on=true;LIS.last=-1;'
NEW_START = 'try{SS&&(SS.cancel(),SS.resume())}catch(e){}/*tc-listen-reset*/' + OLD_START
for rel in FILES:
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p): continue
    s = open(p, encoding='utf8').read(); o = s
    if 'tc-listen-voice' not in s:
        a = s.find(A); b = s.find(B, a)
        assert a >= 0 and b > a, rel
        s = s[:a] + NEW + s[b:]
    if 'tc-listen-reset' not in s:
        assert s.count(OLD_START) == 1, rel
        s = s.replace(OLD_START, NEW_START)
    if s != o:
        open(p, 'w', encoding='utf8').write(s); print('patched', rel)
