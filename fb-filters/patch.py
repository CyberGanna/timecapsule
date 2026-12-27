"""Profile, Feedbacks tab: the filters follow the controls rule and sit on ONE line
(Gabriele 2026-12-26, with a picture of the tab: "Style of tabs not consistent. Is there a way to
show on one line?").
- Received | Given are BUTTONS (white box when chosen, radius 10), like Upcoming | Past on My tables.
- The three rating pills (round pills are for topics only) become one QUIET MENU at the right end of
  the same line: "All ratings", "Mind-blowing · 31", "Pleasant · 14", "Not so inspiring · 3".
  The pills stay in the page, hidden, and still do the filtering; the menu presses them and follows them.
- A visitor does not see Received | Given, so the menu stands alone on the line.
- Given: the phrase "Only you can see this" hid the ratings menu, so only the LOCK shows; a tap (or
  hover) opens a small tip with the phrase, in the dark tip look of the
  other tips (#2A3270, light words; "Not white the tip. Like the others.") (Gabriele 2026-12-26).
All widths. Idempotent, marker tc-fbf. ORDER after a rebuild of Profile v2: after its other patches,
before lang-dormant/ and fouc/.
  python3 fb-filters/patch.py
"""
import os, re
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'profile', 'timecapsule-profile-v2.html')
CSS = """
#p-fb .tc-fbrow{display:flex;align-items:center;gap:12px;margin:0 0 14px;min-height:36px}
#p-fb .tc-fbrow .fbsw{margin:0;flex:none}
#p-fb .tc-fbrow .fbsw .seg{gap:6px}
#p-fb .tc-fbrow .fbsw .seg button{min-height:36px;padding:0 13px;border-radius:10px;border:1px solid #3A4175;background:none!important;color:#EEF1FF;font-size:14.5px;font-weight:500;box-shadow:none!important}
#p-fb .tc-fbrow .fbsw .seg button b{color:#9AA3CF;font-weight:400;margin-left:4px}
#p-fb .tc-fbrow .fbsw .seg button[aria-pressed=true]{background:#EEF1FF!important;border-color:#EEF1FF;color:#12193A}
#p-fb .tc-fbrow .fbsw .seg button[aria-pressed=true] b{color:#4A5280}
#p-fb .opt-rchips{display:none!important}
#p-fb .tc-fbrow .fbonly{position:relative;font-size:0;gap:0;width:24px;height:36px;justify-content:center;cursor:pointer;flex:none;-webkit-tap-highlight-color:transparent}
#p-fb .tc-fbrow .fbonly::before{width:15px;height:15px}
#p-fb .tc-fbrow .fbonly:focus{outline:none}
#p-fb .tc-fbrow .fbonly:focus-visible{outline:2px solid #17C3C8;outline-offset:-4px;border-radius:8px}
#p-fb .tc-fbrow .fbonly::after{content:attr(data-tip);position:absolute;top:calc(100% + 4px);left:50%;transform:translateX(-50%);z-index:5;white-space:nowrap;
  padding:8px 11px;border-radius:9px;background:#2A3270;color:#EEF1FF;font-size:13.5px;font-weight:400;line-height:1.2;box-shadow:0 12px 32px rgba(6,9,28,.5);opacity:0;visibility:hidden;transition:opacity .15s;pointer-events:none}
#p-fb .tc-fbrow .fbonly.tip::after{opacity:1;visibility:visible}
@media (hover:hover){#p-fb .tc-fbrow .fbonly:hover::after{opacity:1;visibility:visible}}
#p-fb .tc-fbrow .fbsw{flex-wrap:nowrap;gap:6px}
@media (max-width:440px){#p-fb.giv .tc-fbrow .fbsw button[aria-pressed=false] b{display:none}}
@media (max-width:390px){#p-fb.giv .tc-fbrow .fbsw button b{display:none}}
#p-fb select.tc-fbm{appearance:none;-webkit-appearance:none;border:0;border-radius:0;box-shadow:none;margin:0 0 0 auto;min-width:0;max-width:100%;cursor:pointer;
  background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 12' fill='none' stroke='%239AA3CF' stroke-width='1.6'%3E%3Cpath d='M2 4l4 4 4-4'/%3E%3C/svg%3E") right 2px center/12px no-repeat;
  color:#9AA3CF;font:inherit;font-size:15px;font-weight:400;line-height:1.3;padding:8px 20px 8px 0;text-overflow:ellipsis}
#p-fb select.tc-fbm.on{color:#EEF1FF}
#p-fb select.tc-fbm option{color:#12193A;background:#fff}
#p-fb select.tc-fbm:focus{outline:none}
#p-fb select.tc-fbm:focus-visible{outline:2px solid #17C3C8;outline-offset:3px;border-radius:6px}
.tc-fbm-m{position:absolute;left:-9999px;top:0;visibility:hidden;white-space:nowrap;pointer-events:none}
#p-fb select.tc-fbm{flex:0 1 auto}
@media (max-width:640px){#p-fb select.tc-fbm{font-size:16px}
#p-fb .tc-fbrow{gap:8px}
#p-fb .tc-fbrow .fbsw .seg button{padding:0 9px;font-size:14px}}
@media (max-width:380px){#p-fb .tc-fbrow .fbsw .seg{gap:4px}
#p-fb .tc-fbrow .fbsw .seg button{padding:0 8px}}
"""
JS = r"""(function(){
var pn=document.getElementById('p-fb');if(!pn||pn.__fbf)return;pn.__fbf=1;
var s=document.createElement('select');s.className='tc-fbm';s.setAttribute('aria-label','Filter by rating');
var m=document.body.appendChild(Object.assign(document.createElement('span'),{className:'tc-fbm-m'}));
function chips(){var b=pn.querySelector('.opt-rchips');return b?[].slice.call(b.querySelectorAll('button')):[]}
function isOn(b){return b.classList.contains('on')||b.getAttribute('aria-pressed')==='true'}
function name(b){var n=b.querySelector('b'),c=n?n.textContent.trim():'';return b.textContent.replace(c,'').trim()}
function label(b){var n=b.querySelector('b'),c=n?n.textContent.trim():'';return c?name(b)+' \u00B7 '+c:name(b)}
/* the closed menu is as wide as its word; on a narrow phone the chosen rating drops its count so the line still fits */
function fit(){var cs=getComputedStyle(s),o=s.options[s.selectedIndex],r=s.parentNode,sw=r&&r.querySelector('.fbsw');if(!o)return;m.style.font=cs.font;
 [].forEach.call(s.options,function(x){if(x!==o&&x.textContent!==x.__full)x.textContent=x.__full});
 var room=r?r.clientWidth-(sw&&sw.offsetParent?sw.offsetWidth+parseFloat(getComputedStyle(r).columnGap||0):0):1e4;
 m.textContent=o.__full;var w=Math.ceil(m.getBoundingClientRect().width)+24;
 var t=o.__full;if(room>0&&w>room&&o.__short){t=o.__short;m.textContent=t;w=Math.ceil(m.getBoundingClientRect().width)+24}
 if(o.textContent!==t)o.textContent=t;
 s.style.width=w+'px'}
function place(){var sw=pn.querySelector('.fbsw'),box=pn.querySelector('.opt-rchips');if(!box)return;var r=pn.querySelector('.tc-fbrow');
 if(!r){r=document.createElement('div');r.className='tc-fbrow';var a=sw||box;a.parentNode.insertBefore(r,a);if(sw)r.appendChild(sw)}
 if(s.parentNode!==r)r.appendChild(s)}
var busy=0;
function sync(){if(busy)return;busy=1;place();var c=chips(),want=['All ratings'].concat(c.map(label)),sh=[''].concat(c.map(name));
 if(want.length!==s.options.length||want.some(function(t,i){return s.options[i].__full!==t})){s.innerHTML='';want.forEach(function(t,i){var o=document.createElement('option');o.value=i;o.textContent=t;o.__full=t;o.__short=sh[i];s.appendChild(o)})}
 var k=0;c.forEach(function(b,i){if(isOn(b))k=i+1});s.selectedIndex=k;s.classList.toggle('on',k>0);fit();busy=0}
s.addEventListener('change',function(){var c=chips(),k=s.selectedIndex,cur=-1;c.forEach(function(b,i){if(isOn(b))cur=i});
 if(k===0){if(cur>=0)c[cur].click()}else if(cur!==k-1)c[k-1].click();setTimeout(sync,0)});
var lk=pn.querySelector('.fbsw .fbonly');
if(lk){var tx=lk.textContent.trim();lk.setAttribute('data-tip',tx);lk.setAttribute('role','button');lk.setAttribute('tabindex','0');lk.setAttribute('aria-label',tx);var tt;
 var show=function(on){clearTimeout(tt);lk.classList.toggle('tip',on);if(on)tt=setTimeout(function(){lk.classList.remove('tip')},4000)};
 lk.addEventListener('click',function(e){e.stopPropagation();show(!lk.classList.contains('tip'))});
 lk.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();show(!lk.classList.contains('tip'))}if(e.key==='Escape')show(false)});
 lk.addEventListener('blur',function(){show(false)});document.addEventListener('click',function(){show(false)})}
sync();new MutationObserver(function(ms){for(var i=0;i<ms.length;i++){var t=ms[i].target;if(t!==s&&!s.contains(t)&&t!==m){sync();return}}}).observe(pn,{attributes:true,subtree:true,childList:true,characterData:true,attributeFilter:['class','aria-pressed','hidden']});
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);addEventListener('resize',fit);
})();"""
s = open(P, encoding='utf-8').read()
s = re.sub(r'<!--tc-fbf-->.*?<!--/tc-fbf-->\n?', '', s, flags=re.S)
i = s.rindex('</body>')
s = s[:i] + '<!--tc-fbf--><style id="tc-fbf">' + CSS + '</style><script>' + JS + '</script><!--/tc-fbf-->\n' + s[i:]
open(P, 'w', encoding='utf-8').write(s); print('patched profile v2')
