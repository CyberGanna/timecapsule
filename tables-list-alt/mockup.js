// Mock-ups only (2026-12-13): alternative phone list for the Tables page. Nothing here is built into the page.
// node mockup.js  (needs the repo served on localhost:8765)
const {chromium}=require('playwright');
const CSS_A=`
.agenda.mk{border-top:0!important;display:flex;flex-direction:column;gap:12px;padding:4px 0 8px}
.mk-card{background:#20264A;border-radius:16px;box-shadow:0 14px 28px rgba(4,6,20,.5);padding:16px 16px 14px;position:relative;overflow:hidden}
.mk-top{display:flex;align-items:center;gap:8px;font:500 12.5px Sora;color:#A9B0D6;letter-spacing:.02em}
.mk-top b{color:#3DDC84;font-weight:700;letter-spacing:.08em;display:inline-flex;align-items:center;gap:6px}
.mk-top b i{width:8px;height:8px;border-radius:50%;background:#3DDC84;box-shadow:0 0 0 4px rgba(61,220,132,.18)}
.mk-top b.t{color:#fff;letter-spacing:0;font-size:14px}
.mk-bars{display:inline-flex;align-items:center;gap:2.5px;height:16px;margin-left:auto}
.mk-bars i{width:2.5px;border-radius:2px;background:#3DDC84;opacity:.85}
.mk-body{display:flex;gap:12px;align-items:flex-start;margin-top:10px}
.mk-l{flex:1;min-width:0}
.mk-l h3{font:600 18.5px/1.28 Sora;color:#fff;margin:0;letter-spacing:-.005em}
.mk-meta{margin-top:8px;font:400 14px Sora;color:#8F97C4;display:flex;align-items:center;gap:7px;white-space:nowrap}
.mk-meta i{width:8px;height:8px;border-radius:50%;background:var(--c);flex:none}
.mk-meta span{color:#E9EBFA}.mk-meta b{color:#C9CEEC;font-weight:500}
.mk-faces{position:relative;width:104px;height:92px;flex:none;margin:-4px -4px 0 0}
.mk-faces .f{position:absolute;border-radius:50%;overflow:hidden;box-shadow:0 0 0 2.5px #20264A}
.mk-faces .f svg{width:100%;height:100%;display:block}
.mk-faces .f.sp{box-shadow:0 0 0 2.5px #20264A,0 0 0 4.5px #3DDC84,0 0 14px 3px rgba(61,220,132,.35)}
.mk-faces .more{position:absolute;border-radius:50%;background:#2C3360;color:#B9C0E6;font:600 11.5px Sora;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 2.5px #20264A}
.mk-foot{display:flex;align-items:center;justify-content:space-between;margin-top:6px}
.mk-ch{font:600 14px Sora;color:#19C2C9}
.mk-btn{font:600 15.5px Sora;border-radius:12px;padding:9px 24px;border:0;background:#19C2C9;color:#0B1030}
.mk-btn.ghost{background:transparent;color:#19C2C9;box-shadow:inset 0 0 0 1.5px #19C2C9}
.mk-btn.on{background:transparent;color:#F2C14E;box-shadow:inset 0 0 0 1.5px #19C2C9}
`;
const CSS_SW=`
.mk-sw{position:relative;overflow:hidden}
.mk-swA{border-radius:16px;background:#12383F;box-shadow:0 14px 28px rgba(4,6,20,.5)}
.mk-swA .mk-card{transform:translateX(-150px);box-shadow:8px 0 24px rgba(4,6,20,.45)}
.mk-swB{background:#12383F;margin:0 -20px;padding:0 20px;border-top:1px solid rgba(255,255,255,.14)}
.mk-swB .mk-row{transform:translateX(-150px);background:#1B2144;margin:0 -20px;padding-left:20px;padding-right:20px;border-top:0!important}
.mk-pan{position:absolute;right:0;top:0;bottom:0;width:150px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:5px}
.mk-pan .mk-bars{margin:0;height:22px}.mk-pan .mk-bars i{width:3px}
.mk-pan b{font:600 15px Sora;color:#3DDC84}.mk-pan small{font:400 11.5px Sora;color:#B9D8D6}
.mk-vid{margin-top:6px;font:600 12.5px Sora;color:#E9EBFA;padding:6px 14px;border-radius:10px;box-shadow:inset 0 0 0 1.2px rgba(255,255,255,.35)}
`;
const CSS_B=`
.agenda.mk{border-top:0!important;padding:0 0 8px}
.mk-row{display:flex;gap:14px;align-items:stretch;padding:16px 0}
.mk-row+.mk-row{border-top:1px solid rgba(255,255,255,.14)}
.mk-bar{width:4px;border-radius:4px;background:var(--c);flex:none;box-shadow:0 0 14px 0 var(--c)}
.mk-l{flex:1;min-width:0}
.mk-top{display:flex;align-items:center;gap:8px;font:500 12.5px Sora;color:#A9B0D6}
.mk-top b{color:#3DDC84;font-weight:700;letter-spacing:.08em}
.mk-top b.t{color:#fff;letter-spacing:0;font-size:14px}
.mk-bars{display:inline-flex;align-items:center;gap:2.5px;height:14px}
.mk-bars i{width:2.5px;border-radius:2px;background:#3DDC84}
.mk-l h3{font:500 16.5px/1.3 Sora;color:#fff;margin:6px 0 0}
.mk-meta{margin-top:7px;font:400 14px Sora;color:#8F97C4;display:flex;align-items:center;gap:7px;white-space:nowrap}
.mk-meta i{width:8px;height:8px;border-radius:50%;background:var(--c);flex:none}
.mk-meta span{color:#E9EBFA}.mk-meta b{color:#C9CEEC;font-weight:500}
.mk-stack{display:flex;margin-top:10px;align-items:center}
.mk-stack .f{width:26px;height:26px;border-radius:50%;overflow:hidden;box-shadow:0 0 0 2px #1B2144;margin-left:-7px}
.mk-stack .f:first-child{margin-left:0}.mk-stack .f svg{width:100%;height:100%;display:block}
.mk-stack .f.sp{box-shadow:0 0 0 2px #1B2144,0 0 0 3.5px #3DDC84}
.mk-stack em{font:500 13px Sora;color:#19C2C9;font-style:normal;margin-left:10px}
.mk-r{display:flex;align-items:center;flex:none}
.mk-btn{font:600 15px Sora;border-radius:12px;padding:10px 22px;border:0;background:#19C2C9;color:#0B1030}
.mk-btn.ghost{background:transparent;color:#19C2C9;box-shadow:inset 0 0 0 1.5px #19C2C9}
.mk-btn.on{background:transparent;color:#F2C14E;box-shadow:inset 0 0 0 1.5px #19C2C9;padding:10px 14px}
`;
function build(variant){
  const BH=[7,14,9,16,11,5];
  const bars='<span class="mk-bars">'+BH.map(h=>`<i style="height:${h}px"></i>`).join('')+'</span>';
  // face slots for the cluster: [left, top, size]
  const SLOT=[[38,22,50],[4,6,34],[68,0,32],[6,50,30],[74,58,30]];
  document.querySelectorAll('.agenda').forEach(ag=>{
    ag.classList.add('mk');
    ag.querySelectorAll('.ev').forEach(e=>{
      const c=e.style.getPropertyValue('--c'), title=e.querySelector('h3').textContent.trim();
      const topic=e.querySelector('.topic').textContent.trim(), host=e.querySelector('.meta b').textContent.trim();
      const tm=e.querySelector('.tm'), live=tm.classList.contains('lv');
      const t1=tm.querySelector('b').textContent.trim(), t2=(tm.querySelector('span')||{}).textContent||'';
      const faces=[...e.querySelectorAll('.fc > span[data-u] svg')].map(s=>s.outerHTML);
      const cf=(e.querySelector('.cfn')||{}).textContent||'';
      const btns=[...e.querySelectorAll('.jbtn')].filter(b=>!b.classList.contains('lsn')); const b=btns[btns.length-1]||e.querySelector('.jbtn');
      let bt=b.textContent.replace(' table','').replace('Save a chair','Save chair').trim(); if(bt==='Listen in')bt='Listen';
      const bc=b.classList.contains('on')?'on':(b.classList.contains('go')?'':'ghost');
      const top=live?`<b><i></i>LIVE</b><span>${t2}</span>`:`<b class="t">${t1}</b><span>${t2}</span>`;
      const meta=`<div class="mk-meta"><i></i><span>${topic}</span>·<span style="color:#8F97C4">Host <b>${host}</b></span></div>`;
      const a=document.createElement('article'); a.style.setProperty('--c',c);
      if(variant==='A'){
        const n=Math.min(faces.length,4), extra=faces.length-n;
        let f=faces.slice(0,n).map((s,i)=>`<span class="f${live&&i===0?' sp':''}" style="left:${SLOT[i][0]}px;top:${SLOT[i][1]}px;width:${SLOT[i][2]}px;height:${SLOT[i][2]}px">${s}</span>`).join('');
        if(extra>0) f+=`<span class="more" style="left:${SLOT[4][0]}px;top:${SLOT[4][1]}px;width:30px;height:30px">+${extra}</span>`;
        a.className='mk-card';
        a.innerHTML=`<div class="mk-top">${top}${live?bars:''}</div><div class="mk-body"><div class="mk-l"><h3>${title}</h3>${meta}</div><div class="mk-faces">${f}</div></div><div class="mk-foot"><span class="mk-ch">${cf}</span><button class="mk-btn ${bc}">${bt}</button></div>`;
      }else{
        const f=faces.slice(0,4).map((s,i)=>`<span class="f${live&&i===0?' sp':''}">${s}</span>`).join('');
        a.className='mk-row';
        a.innerHTML=`<span class="mk-bar"></span><div class="mk-l"><div class="mk-top">${top}${live?bars:''}</div><h3>${title}</h3>${meta}<div class="mk-stack">${f}<em>${cf}</em></div></div><div class="mk-r"><button class="mk-btn ${bc}">${bt}</button></div>`;
      }
      e.replaceWith(a);
      if(live && title.startsWith('Who owns')){
        const w=document.createElement('div'); w.className='mk-sw mk-sw'+variant; a.replaceWith(w);
        w.innerHTML='<div class="mk-pan">'+bars+'<b>Listening</b><small>Swipe right to stop</small><span class="mk-vid">Video</span></div>'; w.prepend(a);
      }
    });
  });
}
(async()=>{const b=await chromium.launch();
for(const v of ['now','A','B']){
  const p=await b.newPage({viewport:{width:393,height:852},deviceScaleFactor:2,isMobile:true,hasTouch:true});
  await p.goto('http://localhost:8765/help/live-pages/agenda.html');await p.waitForTimeout(2500);
  await p.evaluate(()=>{document.querySelectorAll('[class*=tip]').forEach(x=>{if(/Swipe a live/.test(x.textContent)&&x.children.length<8)x.remove()})});
  if(v!=='now'){await p.addStyleTag({content:(v==='A'?CSS_A:CSS_B)+CSS_SW});await p.evaluate(build,v);}
  for(const [i,sel] of [[1,0],[2,1]]){
    const y=await p.evaluate(i=>{const e=document.querySelectorAll('.agenda')[i].previousElementSibling;return e.getBoundingClientRect().top+scrollY-(i?90:200)},sel);
    await p.evaluate(y=>scrollTo(0,y),y);await p.waitForTimeout(700);
    await p.screenshot({path:`shot-${v}-${i}.png`});
  }
  await p.close();
}
await b.close()})();
