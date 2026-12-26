const {chromium}=require('playwright');
const CSS=`
.nx{margin:14px 0 4px;border:1px solid var(--line);background:var(--surface);border-radius:14px;padding:12px 14px}
.nxrow{display:flex;align-items:center;gap:10px}
.nxk{font-size:11.5px;letter-spacing:1.4px;text-transform:uppercase;color:var(--mute);font-weight:600}
.nxt{flex:1;color:var(--soft);font-size:13.5px}
.nxt b{color:var(--fg);font-weight:500}
.bv{display:inline-flex;align-items:center;min-height:34px;padding:0 14px;border-radius:10px;background:var(--violet);color:#fff;font-size:13.5px;font-weight:600;white-space:nowrap}
.nxreq{margin-top:10px;padding-top:10px;border-top:1px solid var(--line);font-size:13.5px;color:var(--soft);display:flex;align-items:center;gap:8px}
.nxreq .d{width:8px;height:8px;border-radius:50%;background:var(--lamp)}
.nxreq a{color:var(--lamp);margin-left:auto;font-weight:500}
.nxlist{margin:10px 0 0;padding:0;list-style:none}
.nxlist li{padding:10px 0;border-top:1px solid var(--line);font-size:13.5px;color:var(--soft)}
.nxlist li b{color:var(--fg);font-weight:500}.nxlist li q{display:block;margin:4px 0 8px;color:var(--soft)}
.nxlist .bt{display:inline-flex;align-items:center;min-height:30px;padding:0 12px;border-radius:9px;font-size:13px;margin-right:6px}
.nxlist .bt.t{background:var(--lamp);color:var(--lamp-ink);font-weight:600}.nxlist .bt.o{border:1px solid var(--line);color:var(--soft)}
.tl{color:var(--lamp);font-weight:500}
/* B */
#rRounds .r4{border-style:dashed;color:var(--lamp)}
#rRounds .r4 .d{width:7px;height:7px;border-radius:50%;background:var(--lamp);display:inline-block}
.nxB{margin:12px 0 4px;border:1px solid var(--lamp);background:rgba(23,195,200,.06);border-radius:14px;padding:14px}
.nxB h4{margin:0 0 4px;font-size:15px;font-weight:500;color:var(--fg)}
.nxB p{margin:0 0 12px;color:var(--soft);font-size:13px;line-height:1.5}
/* C */
.cnx{display:inline-flex;align-items:center;gap:6px;min-height:36px;padding:0 12px;border-radius:10px;border:1px solid var(--line);color:var(--fg);font-size:13.5px}
.cnx .d{width:7px;height:7px;border-radius:50%;background:var(--lamp)}
.mk{position:absolute;z-index:99;border:2px dashed #F2C14E;border-radius:16px;pointer-events:none}
`;
const REQ=`<ul class="nxlist"><li><b>Amara</b> <span style="color:var(--mute)">Lagos</span><q>I teach ethics to teenagers and read the whole transcript twice. I'd love a chair next round.</q><span class="bt t">Invite</span><span class="bt o">Not this time</span></li><li><b>Yuki</b> <span style="color:var(--mute)">Kyoto</span><q>Round 2 ended on the question of luck. That's exactly what I'd like to talk about.</q><span class="bt t">Invite</span><span class="bt o">Not this time</span></li></ul>`;
const A={host:(open)=>`<div class="nx" id="mk"><div class="nxrow"><span class="nxk">Round 4</span><span class="nxt">Not planned yet</span><span class="bv">Plan round 4</span></div><div class="nxreq"><span class="d"></span>2 people want a seat<a>${open?'Hide':'See who'}</a></div>${open?REQ:''}</div>`,
 guest:()=>`<div class="nx" id="mk"><div class="nxrow"><span class="nxk">Round 4</span><span class="nxt">You'll be invited when Gregory plans it.</span></div><div class="nxreq">Want it to happen? <a>Ask Gregory</a></div></div>`,
 visitor:()=>`<div class="nx" id="mk"><div class="nxrow"><span class="nxk">Round 4</span><span class="nxt">This conversation is still going.</span></div><div class="nxreq">Ask Gregory for a chair next round <a>Ask</a></div></div>`};
async function setup(p,as,w){await p.setViewportSize({width:w,height:w<500?844:900});
 await p.goto(`http://localhost:8811/library/timecapsule-library.html#r=free-will&as=${as}`);await p.reload();await p.waitForTimeout(1300);
 await p.addStyleTag({content:CSS});
 await p.evaluate(()=>{const pb=document.querySelector('.proto, #proto, [class*=proto]');});}
async function shot(p,name,anchorSel,offset){
 const y=await p.evaluate(([s,o])=>{const e=document.querySelector(s);return e.getBoundingClientRect().top+scrollY-o},[anchorSel,offset]);
 await p.evaluate(y=>scrollTo(0,y),y);await p.waitForTimeout(400);await p.screenshot({path:`mock/${name}.png`});}
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2});
for(const w of [390,1280]){const t=w<500?'phone':'desk';const off=w<500?200:220;
 // A
 for(const [as,open] of [['host',false],['host',true],['guest',false],['visitor',false]]){
  await setup(p,as,w);
  await p.evaluate(h=>document.querySelector('#rRounds').insertAdjacentHTML('afterend',h),A[as](open));
  await shot(p,`A-${t}-${as}${open?'-open':''}`,'#rTitle',w<500?120:140);}
 // B
 await setup(p,'host',w);
 await p.evaluate(()=>{const r=document.querySelector('#rRounds');r.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed','false'));r.insertAdjacentHTML('beforeend','<span class="rline"></span><button type="button" class="r4" aria-pressed="true"><span>Round</span> 4 <span class="d"></span></button>');});
 await p.evaluate(h=>document.querySelector('#rRounds').insertAdjacentHTML('afterend',h),`<div class="nxB" id="mk"><h4>Round 4 isn't planned yet</h4><p>Everyone from earlier rounds gets the invite first.</p><span class="bv">Plan round 4</span><div class="nxreq" style="margin-top:14px"><span class="d"></span>2 people want a seat<a>See who</a></div></div>`);
 await shot(p,`B-${t}-host`,'#rTitle',w<500?120:140);
 await setup(p,'host',w);
 await p.evaluate(()=>{const r=document.querySelector('#rRounds');r.insertAdjacentHTML('beforeend','<span class="rline"></span><button type="button" class="r4" aria-pressed="false"><span>Round</span> 4 <span class="d"></span></button>');});
 await shot(p,`B-${t}-host-closed`,'#rTitle',w<500?120:140);
 // C
 await setup(p,'host',w);
 await p.evaluate(()=>{const c=document.querySelector('#cBar .ctl');const aa=c.querySelector('.txaa');aa.insertAdjacentHTML('beforebegin','<span class="cnx"><svg width="16" height="16" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>Round 4<span class="d"></span></span>');});
 await p.evaluate(()=>scrollTo(0,5000));await p.waitForTimeout(500);await p.screenshot({path:`mock/C-${t}-host.png`});
 await p.evaluate(()=>{const a=document.querySelector('.grid>aside');scrollTo(0,a.getBoundingClientRect().top+scrollY-(innerWidth<500?140:120));document.getElementById('moreCard').hidden=true});await p.waitForTimeout(400);await p.screenshot({path:`mock/C-${t}-host-end.png`});
}
await b.close();})();
