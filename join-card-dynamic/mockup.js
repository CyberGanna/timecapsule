// Mock-up only: three ways to make the big Tables cards feel alive. Nothing here is built into the page.
// Run: node mockup.js <path to help/live-pages/agenda.html>
const {chromium}=require('playwright');const path=require('path');
const PAGE='file://'+path.resolve(process.argv[2]);
const BASE=`
.cc-seats{color:#17C3C8!important;font-weight:500}
html main .live article.tbl.cc .cc-foot button.jbtn.back{background:#17C3C8!important;color:#062A2C!important;box-shadow:none!important}
.cc-faces>em{border:1.5px dashed rgba(23,195,200,.75)!important;display:grid!important;place-items:center;color:#17C3C8;font:500 17px/1 Sora,sans-serif;font-style:normal}
.cc-faces>em.first{background:rgba(23,195,200,.12);box-shadow:0 0 0 5px rgba(23,195,200,.10)}
.mk-bars{display:inline-flex;align-items:flex-end;gap:2.5px;height:14px}
.mk-bars i{width:3px;border-radius:2px;background:#3DDC84}
.mk-ring{box-shadow:0 0 0 2px #20264A,0 0 0 4px #3DDC84;overflow:visible!important}
.mk-ring svg{border-radius:50%}
`;
const V={
A:{css:`
.mk-sp{display:flex;align-items:center;gap:10px;margin-top:20px;font-size:14px;color:#C9CFF0}
.mk-sp b{color:#EEF1FF;font-weight:500}
.mk-sp .f{width:30px;height:30px;border-radius:50%;flex:0 0 auto}.mk-sp .f svg{width:100%;height:100%;display:block;border-radius:50%}
`,js:`for(const c of cards){const f=sp(c);f.classList.add('mk-ring');const d=document.createElement('div');d.className='mk-sp';
 d.innerHTML='<span class="f mk-ring">'+f.innerHTML+'</span>'+bars()+'<span><b>'+name(f)+'</b> is speaking</span>';c.querySelector('.cc-host').after(d);plus(c)}`},
A2:{css:`
.mk-sp{display:flex;align-items:center;gap:10px;margin-top:20px;font-size:14px;color:#C9CFF0}
.mk-sp b{color:#EEF1FF;font-weight:500}
.cc-faces>span.mk-ring{transform:scale(1.15);z-index:2;position:relative}
.cc-faces>em{color:transparent!important}
`,js:`for(const c of cards){const f=sp(c);f.classList.add('mk-ring');const d=document.createElement('div');d.className='mk-sp';
 d.innerHTML=bars()+'<span><b>'+name(f)+'</b> is speaking</span>';c.querySelector('.cc-host').after(d);plus(c)}`},
B:{css:`
.cc-foot{margin-top:0!important;flex:1 1 auto;justify-content:flex-end}
.cc-seatrow{flex:1 1 auto;justify-content:center;gap:14px!important;padding-top:6px}
.cc-faces{justify-content:flex-start!important;align-items:center;gap:0!important}
.cc-faces>span{flex:0 0 40px!important;width:40px;margin-left:-8px;box-shadow:0 0 0 2.5px #20264A;position:relative}
.cc-faces>span:first-child{flex-basis:54px!important;width:54px;margin-left:0}
.cc-faces>span.mk-ring{box-shadow:0 0 0 2.5px #20264A,0 0 0 5px #3DDC84}
.cc-faces>em{flex:0 0 38px!important;width:38px;margin-left:6px}
.cc-seats{text-align:left!important;font-size:14px!important;color:#A9B0D6!important;font-weight:400!important;display:flex;align-items:center;gap:8px}
.cc-seats u{text-decoration:none;color:#17C3C8;font-weight:500}.cc-seats b{color:#EEF1FF;font-weight:500}
`,js:`for(const c of cards){const fs=[...c.querySelectorAll('.cc-faces>span')];fs.forEach((f,i)=>f.style.zIndex=20-i);const f=sp(c);f.classList.add('mk-ring');plus(c);
 const s=c.querySelector('.cc-seats');const n=c.querySelectorAll('.cc-faces>em').length;
 s.innerHTML=bars()+'<span><b>'+name(f)+'</b> is speaking · <u>'+n+(n==1?' chair':' chairs')+' left</u></span>'}`},
C:{css:`
.mk-act{margin-top:20px;display:flex;flex-direction:column;gap:9px;font-size:13.5px;color:#A9B0D6}
.mk-act div{display:flex;align-items:center;gap:9px}.mk-act b{color:#EEF1FF;font-weight:500}
.mk-act .f{width:22px;height:22px;border-radius:50%;overflow:hidden;flex:0 0 auto}.mk-act .f svg{width:100%;height:100%;display:block}
.mk-act svg.hp{width:18px;height:18px;margin:0 2px;fill:none;stroke:#A9B0D6;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round;flex:0 0 auto}
.cc-live{display:inline-flex;align-items:center;gap:7px}.cc-live>span{margin-left:0!important}
.cc-faces>em.first{position:relative;overflow:visible!important}
.cc-faces>em.first img{position:absolute;inset:3px;width:calc(100% - 6px);height:calc(100% - 6px);border-radius:50%;opacity:.38;object-fit:cover}
`,js:`const L=[14,9,21],T=['2 min ago','just now','5 min ago'];cards.forEach((c,k)=>{const fs=[...c.querySelectorAll('.cc-faces>span[data-u]')];const f=fs[fs.length-1];
 const d=document.createElement('div');d.className='mk-act';
 d.innerHTML='<div><span class="f">'+f.innerHTML+'</span><span><b>'+name(f)+'</b> pulled up a chair '+T[k]+'</span></div><div><svg class="hp" viewBox="0 0 24 24"><path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/></svg><span>'+L[k]+' listening in</span></div>';
 c.querySelector('.cc-host').after(d);c.querySelector('.cc-live').insertAdjacentHTML('afterbegin',bars());
 const e=c.querySelector('.cc-faces>em');if(e){e.classList.add('first');if(k>0)e.innerHTML='<img src="https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=128&h=128&fit=crop&crop=faces&q=80&auto=format">'}
 const s=c.querySelector('.cc-seats');const n=c.querySelectorAll('.cc-faces>em').length;s.textContent=k==0?'1 chair left':'A chair is waiting for you · '+n+' left'})`}
};
const HELP=`const cards=[...document.querySelectorAll('main .live article.tbl.cc')].slice(0,3);
const name=f=>f.querySelector('svg').getAttribute('aria-label');
const sp=c=>c.querySelectorAll('.cc-faces>span[data-u]')[c===cards[1]?0:1];
const bars=()=>'<span class="mk-bars"><i style="height:6px"></i><i style="height:13px"></i><i style="height:9px"></i><i style="height:4px"></i></span>';
const plus=c=>{c.querySelectorAll('.cc-faces>em').forEach((e,i)=>{e.textContent='+';if(!i)e.classList.add('first')});const s=c.querySelector('.cc-seats');s.textContent=s.textContent.replace('free','left')};`;
(async()=>{const b=await chromium.launch();
 for(const k of (process.argv[3]?[process.argv[3]]:['0','A','B','C'])){const p=await b.newPage({viewport:{width:1280,height:1100},deviceScaleFactor:2});
  await p.goto(PAGE);await p.waitForTimeout(2500);
  if(V[k]){await p.addStyleTag({content:BASE+V[k].css});await p.evaluate(HELP+V[k].js)}
  await p.waitForTimeout(1500);
  const r=await p.evaluate(()=>{const c=[...document.querySelectorAll('main .live article.tbl.cc')];const a=c[0].getBoundingClientRect(),z=c[2].getBoundingClientRect();return [a.left,a.top,z.right-a.left,a.height]});
  await p.screenshot({path:`/tmp/jc/v${k}.png`,clip:{x:r[0]-14,y:r[1]-10,width:r[2]+28,height:r[3]+16}});await p.close()}
 await b.close()})();
