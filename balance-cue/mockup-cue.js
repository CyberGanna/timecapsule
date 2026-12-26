const {chromium}=require('playwright');
(async()=>{
const b=await chromium.launch();
for(const v of ['A','B']){
const p=await b.newPage({viewport:{width:1440,height:900},deviceScaleFactor:2});
await p.goto('file:///mnt/project-files/live-table/timecapsule-live-table.html');
await p.waitForTimeout(1500);
await p.evaluate(()=>{document.querySelector('#roleSeg [data-role="mod"]').click()});
await p.waitForTimeout(300);
await p.evaluate(()=>{document.querySelector('[data-tab="pp"]').click()});
await p.waitForTimeout(500);
await p.evaluate((v)=>{
 const rows=[...document.querySelectorAll('#pp .pp')];
 const by=n=>rows.find(r=>r.querySelector('.i>div').textContent.trim().startsWith(n));
 const dot='<span style="display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--teal,#19C3C3);margin-right:7px;vertical-align:middle;position:relative;top:-1px"></span>';
 if(v==='A'){
  for(const n of ['Ana','Tom']){const s=by(n).querySelector('.i small');s.innerHTML=dot+"Hasn't spoken yet";s.style.color='var(--teal,#19C3C3)';}
  const s=by('Omar').querySelector('.i small');s.className='';s.textContent='Has spoken the most';
 }else{
  const h=document.querySelector('#p-pp .phead');
  const d=document.createElement('div');
  d.style.cssText='padding:2px 0 14px;font-size:14px;line-height:1.45;color:var(--teal,#19C3C3)';
  d.innerHTML=dot+"Ana and Tom haven't spoken yet.";
  h.after(d); d.style.fontSize=getComputedStyle(document.querySelector('#pp .i small')).fontSize; d.style.paddingLeft=getComputedStyle(h).paddingLeft; d.style.paddingRight=getComputedStyle(h).paddingRight;
 }
},v);
await p.waitForTimeout(200);
await (await p.$('.panel')).screenshot({path:`cue-${v}.png`});
await p.close();}
await b.close();})();
