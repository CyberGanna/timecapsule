(function(){
const C={Philosophy:'#F28BC0',History:'#F2A65A',Energy:'#5AA9F5',Craft:'#F28C6B',Travel:'#E6E34E',"Science & Tech":'#7DD87D',Religion:'#B79CF5'};
const live=[['41','Is free will an illusion?','Philosophy','Gregory',1],['33','Who owns the past? Museums and stolen objects','History','Omar',3],['24','Green technology versus nuclear: what should power our future?','Energy','Lena',0]];
const soon=[['00:55','in 13 min','Learning a craft as an adult','Craft','Ana',5],['01:05','in 23 min','Does travel still change us?','Travel','Priya',4],['01:15','in 33 min','Is happiness a skill?','Philosophy','Mia',3]];
const later=[['02:17','','How do minds make decisions?','Science & Tech','David',1],['03:15','','What do rituals give us, even without belief?','Religion','Elif',5],['04:45','','Slow travel: is it a privilege?','Travel','Sofia',4]];
const left=n=>n+(n==1?' chair left':' chairs left');
const meta=(t,h)=>`<div class="m"><i style="background:${C[t]}"></i>${t} · Host <b>${h}</b></div>`;
const lr=r=>`<div class="row"><div><div class="lv">LIVE</div><div class="t2">${r[0]} min in</div></div><div><div class="q">${r[1]}</div>${meta(r[2],r[3])}</div><div class="act">${r[4]?`<div class="btn j">Join</div><div class="left">${left(r[4])}</div>`:`<div class="btn s lt">Listen in</div><div class="left full">Table full</div>`}</div></div>`;
const ur=r=>`<div class="row"><div><div class="t1">${r[0]}</div>${r[1]?`<div class="t2 soon">${r[1]}</div>`:''}</div><div><div class="q">${r[2]}</div>${meta(r[3],r[4])}</div><div class="act"><div class="btn s">Save chair</div><div class="left">${left(r[5])}</div></div></div>`;
const bars='<span class="bars">'+[10,18,8,22,14,6].map((h,i)=>`<i style="height:${h}px;animation-delay:${i*.12}s"></i>`).join('')+'</span>';
const sw=h=>h.replace('<div class="row">','<div class="row swr"><div class="li">'+bars+'<b>Listening</b><small>Swipe right to stop</small></div><div class="inner">').replace(/<\/div>$/,'</div></div>');
const tg='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg>';
const d=document.createElement('div');d.id='mk';
d.innerHTML=`<section class="hero2"><h1>Pull up a chair</h1><p>No feeds, no algorithms. Just people, live. Talk, discuss, brainstorm and engage in real conversations.</p><p class="inv"><a href="#">Host your table today</a>, or <a href="#">suggest a table</a>.</p></section>
<div class="pills"><span class="pill on">All</span><span class="pill"><span class="g"></span>Live now</span><span class="pill">Today</span><span class="pill">Tomorrow</span><span class="pill">This week</span><span class="pill">My tables</span><span class="sep"></span><span class="pill">All topics <span class="v">▾</span></span><span class="pill">Any language <span class="v">▾</span></span></div>
<div class="sh2"><h2>Happening now</h2><span class="c">6 live</span><span class="tg">${tg}</span></div>${window.MKTIP?'<div class="tip">'+bars.replace('class="bars"','class="bars sm"')+'<span>Swipe a live table left to listen in</span><em>←</em></div>':''}${live.map((r,i)=>i==0&&!window.MKTIP?sw(lr(r)):lr(r)).join('')}<a class="more" href="#">See all 6 live tables</a>
<div class="sh2"><h2>Starting soon</h2><span class="c">within the hour</span></div>${soon.map(ur).join('')}<a class="more" href="#">See all 6 starting soon</a>
<div class="sh2"><h2>Later today</h2><span class="c">3 tables</span></div>${later.map(ur).join('')}
<a class="more2" href="#">Tomorrow and this week<span>14 tables →</span></a>`;
const m=document.getElementById('main');m.parentNode.insertBefore(d,m.previousElementSibling&&m.previousElementSibling.classList.contains('nav')?m.previousElementSibling:m);
})();
