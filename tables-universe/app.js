const THEMES={Philosophy:"#F29BD0",Religion:"#B99BFF",Home:"#5FE0DE",Craft:"#FF9478",Travel:"#D9E35F","Science & Tech":"#8BE38B",History:"#E8B577",Society:"#FFD166",Wellbeing:"#9BE7C4","Books & Films":"#FFA8A8","Work & Money":"#A9B8D9",Languages:"#E8E4D8",Sport:"#FFA24C","Art & Design":"#FF6F91",Music:"#9FA8FF"};
/* each planet is a small globe drawn like the home page globe: dark sphere, darker land, a thin glowing rim
   in the topic colour, and one light on it per table (teal = coming up, green = talking now) */
function planet(n,i){const c=THEMES[n],id="p"+i,ts=by[n];let s=i*7919+13;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;
 const blob=(cx,cy,R)=>{const k=7+Math.floor(rnd()*3),P=[];for(let q=0;q<k;q++){const a=q/k*6.283+rnd()*.4,r=R*(.55+rnd()*.6);P.push([cx+Math.cos(a)*r*1.25,cy+Math.sin(a)*r])}
  let d="";for(let q=0;q<k;q++){const p=P[q],nx=P[(q+1)%k],m=[(p[0]+nx[0])/2,(p[1]+nx[1])/2];d+=(q?"":`M${((P[k-1][0]+p[0])/2).toFixed(1)} ${((P[k-1][1]+p[1])/2).toFixed(1)}`)+`Q${p[0].toFixed(1)} ${p[1].toFixed(1)} ${m[0].toFixed(1)} ${m[1].toFixed(1)}`}return `<path d="${d}Z"/>`};
 let land="";for(let q=0;q<5;q++)land+=blob(8+rnd()*84,8+rnd()*84,9+rnd()*13);
 const pts=ts.map((t,q)=>{const a=q/ts.length*6.283+rnd()*1.2,r=ts.length===1?rnd()*10:14+rnd()*20;return[50+Math.cos(a)*r,56+Math.sin(a)*r*.7,t.live]});
 const hub=pts.find(p=>p[2]);let arcs="",dots="";
 if(hub)pts.forEach(p=>{if(p===hub)return;const mx=(hub[0]+p[0])/2,my=Math.min(hub[1],p[1])-10-Math.abs(hub[0]-p[0])*.25;arcs+=`<path d="M${hub[0].toFixed(1)} ${hub[1].toFixed(1)}Q${mx.toFixed(1)} ${my.toFixed(1)} ${p[0].toFixed(1)} ${p[1].toFixed(1)}"/>`});
 pts.forEach(p=>{const col=p[2]?"#3DDC84":"#17C3C8";dots+=`<circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="4.2" fill="${col}" opacity=".22"${p[2]?' class="lv"':""}/><circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="1.7" fill="${col}"/>`});
 return `<svg class="orb" viewBox="0 0 100 100" aria-hidden="true"><defs>
 <radialGradient id="${id}o" cx="38%" cy="30%" r="80%"><stop offset="0" stop-color="#2C346E"/><stop offset=".6" stop-color="#1E2450"/><stop offset="1" stop-color="#121634"/></radialGradient>
 <radialGradient id="${id}r" cx="50%" cy="50%" r="50%"><stop offset=".84" stop-color="${c}" stop-opacity="0"/><stop offset=".97" stop-color="${c}" stop-opacity=".42"/><stop offset=".99" stop-color="${c}" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity=".9"/></radialGradient>
 <linearGradient id="${id}f" x1="0" y1="0" x2=".35" y2="1"><stop offset=".45" stop-color="#05060F" stop-opacity="0"/><stop offset="1" stop-color="#05060F" stop-opacity=".8"/></linearGradient>
 <clipPath id="${id}c"><circle cx="50" cy="50" r="50"/></clipPath></defs>
 <g clip-path="url(#${id}c)"><rect width="100" height="100" fill="url(#${id}o)"/><g fill="#0A0C20" opacity=".9">${land}</g><rect width="100" height="100" fill="url(#${id}f)"/>
 <g class="lights"><g fill="none" stroke="#3DDC84" stroke-width=".7" stroke-opacity=".75">${arcs}</g>${dots}</g><rect width="100" height="100" fill="url(#${id}r)"/><rect class="veil" width="100" height="100" fill="#05060F" fill-opacity=".3"/></g></svg>`}
function stars(id,n,seed){const c=document.getElementById(id),d=Math.min(devicePixelRatio||1,2),w=innerWidth,h=innerHeight;c.width=w*d;c.height=h*d;const x=c.getContext("2d");x.scale(d,d);
 let s=seed;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;x.fillStyle="#fff";
 for(let i=0;i<n;i++){x.globalAlpha=.2+rnd()*.55;x.beginPath();x.arc(rnd()*w,rnd()*h,.35+rnd()*.6,0,7);x.fill()}}
function sky2(){const n=Math.round(innerWidth*innerHeight/5200);stars("stars",n,11);stars("stars2",Math.round(n/4),97)} /* topic -> picture number, chosen by eye */
const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const sky=document.getElementById("sky"),inn=document.getElementById("in");
const names=Object.keys(THEMES);
const by={};names.forEach(n=>by[n]=[]);T.forEach(t=>by[t.theme]&&by[t.theme].push(t));
names.forEach(n=>by[n].sort((a,b)=>(a.live?0:1)-(b.live?0:1)||(a.live?b.live-a.live:a.at-b.at)));
const order=names.slice().sort((a,b)=>by[b].length-by[a].length);
const DAYN=["Sun","Mon","Tue","Wed","Thu","Fri","Sat"];
function clock(d){let h=d.getHours(),m=d.getMinutes(),p=h<12?"AM":"PM";h=h%12||12;return h+":"+String(m).padStart(2,"0")+" "+p}
function when(t){if(t.live)return["l","LIVE · "+t.live+" min in"];
 const min=Math.round((t.at-Date.now())/6e4);if(min<60)return["","In "+Math.max(min,1)+" min"];
 const a=new Date(t.at);a.setHours(0,0,0,0);const k=Math.round((a-new Date().setHours(0,0,0,0))/864e5);
 return["",(k===0?"Today":k===1?"Tomorrow":DAYN[t.at.getDay()])+" · "+clock(t.at)]}
function short(t){if(t.live)return'<span class="bars"><i></i><i></i><i></i><i></i></span>';
 const min=Math.round((t.at-Date.now())/6e4);if(min<60)return Math.max(min,1)+"<br>min";
 const a=new Date(t.at);a.setHours(0,0,0,0);const k=Math.round((a-new Date().setHours(0,0,0,0))/864e5);
 return k===0?clock(t.at).replace(" ","<br>"):k===1?"Tmrw":DAYN[t.at.getDay()]}

/* ----- lay the planets out: a small, steady packing ----- */
let W=0,H=0,pos={},cur="";
function layout(){
 W=sky.clientWidth;const ph=W<=640;H=ph?Math.max(520,Math.min(600,innerHeight-230)):Math.min(600,Math.max(500,innerHeight-240));
 const k=ph?Math.min(29,W/12.4):Math.min(50,W/21),lab=ph?20:22;document.body.classList.toggle('ph',W<900);
 const P=order.map((n,i)=>{const r=k*(1+.36*Math.sqrt(by[n].length-1||0)+(by[n].length?0:-.1)),a=i*2.39996,d=14*Math.sqrt(i)*(ph?1:1.5);
  return{n,r,lw:n.length*3.6+3,x:W/2+Math.cos(a)*d*(W/H),y:H/2+Math.sin(a)*d}});
 for(let it=0;it<900;it++){
  P.forEach(p=>{p.x+=(W/2-p.x)*.004;p.y+=(H/2-lab/2-p.y)*.004*(W/H)*(W/H)});
  for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){const a=P[i],b=P[j];let dx=b.x-a.x,dy=b.y-a.y;const gap=ph?10:34,dd=Math.hypot(dx,dy)||.01;
   let m=Math.max(0,a.r+b.r+gap-dd);
   [[a,b],[b,a]].forEach(([p,q])=>{const ly=p.y+p.r+6+lab/2,qx=Math.max(p.x-p.lw,Math.min(p.x+p.lw,q.x)),qy=Math.max(ly-lab/2,Math.min(ly+lab/2,q.y));
    m=Math.max(m,q.r+7-Math.hypot(q.x-qx,q.y-qy))});
   if(Math.abs(dx)<a.lw+b.lw+8&&Math.abs((a.y+a.r)-(b.y+b.r))<lab)m=Math.max(m,(a.lw+b.lw+8-Math.abs(dx))/2);
   if(m>0){m=m/2*.6;dx/=dd;dy/=dd;a.x-=dx*m;a.y-=dy*m;b.x+=dx*m;b.y+=dy*m}}
  P.forEach(p=>{const e=Math.max(p.r,p.lw)+6;p.x=Math.max(e,Math.min(W-e,p.x));p.y=Math.max(p.r+12,Math.min(H-p.r-lab-14,p.y))});
 }
 pos={};P.forEach(p=>pos[p.n]=p);
}
function build(){
 order.forEach((n,i)=>{const b=document.createElement("button");b.className="pl";b.dataset.n=n;
  const ts=by[n],live=ts.filter(t=>t.live).length;
  b.setAttribute("aria-label",n+", "+ts.length+(ts.length===1?" table":" tables")+(live?", "+live+" talking now":""));
  b.style.cssText=`--c:${THEMES[n]};--bt:${5+(i*1.7)%4}s;--bd:${-(i*1.3)%5}s;--st:${70+(i*13)%50}s`;
  b.innerHTML=`<span class="bob"><span class="halo"></span>${planet(n,i)}`+
   `<span class="big"><b>${esc(n)}</b><span>${ts.length} ${ts.length===1?"table":"tables"}${live?` · <em>${live} live</em>`:""}</span></span></span><span class="nm">${esc(n)}</span>`;
  b.onclick=()=>{location.hash="t="+encodeURIComponent(n)};
  sky.appendChild(b)});
}
function table(t,s,a){const n=t.seats,c=THEMES[t.theme];
 let h=`<span class="tb${t.live?" live":""}" style="--s:${s}px;--a:${a}px;--c:${c}"><span class="top">${short(t)}</span>`;
 for(let i=0;i<n;i++){const p=t.people[i];h+=`<span class="ch${p?"":" free"}" style="--g:${Math.round(360/n*i)}deg">${p?av(p):""}</span>`}
 return h+"</span>"}
function moon(t,cls,s,a){const w=when(t),left=t.seats-t.people.length;
 return `<a class="mn ${cls}" href="../help/live-pages/table.html">${table(t,s,a)}<span class="tx"><span class="st ${w[0]}">${w[1]}</span><span class="q">${esc(t.title)}</span><span class="h">Host ${esc(t.host)}${left>0?` · <b>${left} ${left===1?"chair":"chairs"} left</b>`:" · Full"}</span></span></a>`}
function hostMoon(n,cls,s,a){return `<a class="mn host ${cls}" href="../help/live-pages/create.html"><span class="tb" style="--s:${s}px;--a:${a}px"><span class="top"></span></span><span class="tx"><span class="q">Something missing in ${esc(n)}? <u>Host a table</u></span></span></a>`}

function place(){
 document.querySelectorAll(".pl").forEach(b=>{const p=pos[b.dataset.n];
  b.style.setProperty("--d",2*p.r+"px");b.style.setProperty("--x",(p.x-p.r)+"px");b.style.setProperty("--y",(p.y-p.r)+"px");b.classList.remove("on")});
 if(!cur){sky.style.height=H+"px";inn.innerHTML="";return}
 const b=document.querySelector(`.pl[data-n="${CSS.escape(cur)}"]`),ts=by[cur];b.classList.add("on");
 const orbit=W>=900&&ts.length<=7;let h="";
 if(orbit){ /* wide screen: tables sit on an orbit round the planet */
  const D=240,HH=660,cx=W/2,cy=HH/2,rx=Math.min(310,W*.28),ry=232,S=92,A=22,all=ts.map(t=>({t})).concat([{host:1}]);
  const R=all.filter((_,i)=>i%2===0),L=all.filter((_,i)=>i%2===1);
  const put=(arr,side)=>arr.forEach((o,i)=>{const span=arr.length>3?128:arr.length===3?104:arr.length===2?56:0,th=(arr.length>1?-span/2+span/(arr.length-1)*i:0)*Math.PI/180;
   const x=cx+side*rx*Math.cos(th),y=cy+ry*Math.sin(th)*1.02;
   const st=side>0?`left:${x-S/2}px`:`right:${W-x-S/2}px`;
   h+=(o.host?hostMoon(cur,side>0?"":"r",S,A):moon(o.t,side>0?"":"r",S,A)).replace('class="mn',`style="${st};top:${y-S/2}px;width:${S+14+250}px" class="mn`)});
  put(R,1);put(L,-1);
  h=`<svg class="path" width="${W}" height="${HH}"><ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}"/></svg>`+h;
  b.style.setProperty("--d",D+"px");b.style.setProperty("--x",(cx-D/2)+"px");b.style.setProperty("--y",(cy-D/2)+"px");sky.style.height=HH+"px";
 }else{ /* phone: the orbit winds down the page */
  const D=Math.max(560,W*1.5),vis=178,S=84,A=20,row=136,col=Math.min(W,520),x0=(W-col)/2,top=vis+44,all=ts.map(t=>({t})).concat([{host:1}]);
  const pts=[[W/2,vis]];
  all.forEach((o,i)=>{const r=i%2===1,y=top+i*row,cxm=r?x0+col-S/2-4:x0+S/2+4;pts.push([cxm,y+S/2]);
   h+=(o.host?hostMoon(cur,r?"r":"",S,A):moon(o.t,r?"r":"",S,A)).replace('class="mn',`style="left:${x0+4}px;top:${y}px;width:${col-8}px;min-height:${S}px" class="mn`)});
  let d=`M${pts[0][0]} ${pts[0][1]}`;for(let i=1;i<pts.length;i++){const a=pts[i-1],c=pts[i],my=(a[1]+c[1])/2;d+=` C${a[0]} ${my} ${c[0]} ${my} ${c[0]} ${c[1]}`}
  const HH=top+all.length*row;h=`<svg class="path" width="${W}" height="${HH}"><path d="${d}"/></svg>`+h;
  b.style.setProperty("--d",D+"px");b.style.setProperty("--x",(W/2-D/2)+"px");b.style.setProperty("--y",(vis-D)+"px");sky.style.height=HH+"px";
 }
 inn.innerHTML=h;
}
function route(){const m=/^#t=(.+)/.exec(location.hash),n=m?decodeURIComponent(m[1]):"";const was=cur;cur=by[n]?n:"";
 document.body.classList.toggle("in",!!cur);place();if(cur&&!was)scrollTo({top:0,behavior:"smooth"})}
sky2();layout();build();route();
addEventListener("hashchange",route);
addEventListener("keydown",e=>{if(e.key==="Escape"&&cur)location.hash=""});
let rw=innerWidth;addEventListener("resize",()=>{if(innerWidth===rw)return;rw=innerWidth;sky2();layout();place()});
