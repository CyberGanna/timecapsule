const THEMES={Philosophy:"#F29BD0",Religion:"#B99BFF",Home:"#5FE0DE",Craft:"#FF9478",Travel:"#D9E35F","Science & Tech":"#8BE38B",History:"#E8B577",Society:"#FFD166",Wellbeing:"#9BE7C4","Books & Films":"#FFA8A8","Work & Money":"#A9B8D9",Languages:"#E8E4D8",Sport:"#FFA24C","Art & Design":"#FF6F91",Music:"#9FA8FF"};
/* how each planet is drawn: [kind, ring?] ; kinds: gas = banded, rock = mottled, ice = soft swirls */
const KIND={"Science & Tech":["gas",1],Philosophy:["ice",0],Home:["rock",0],History:["gas",0],Craft:["rock",0],Travel:["ice",0],Religion:["gas",1],Society:["rock",0],Wellbeing:["ice",0],"Books & Films":["gas",0],"Work & Money":["rock",0],Languages:["ice",0],Sport:["gas",0],"Art & Design":["ice",1],Music:["gas",0]};
function planet(n,i){const c=THEMES[n],[k,ring]=KIND[n]||["rock",0],id="p"+i,tilt=[-14,9,-24,16,-6][i%5],L="#fff",D="#1B2144";
 const rg=(front)=>ring?`<g transform="rotate(${tilt-8} 50 50)" clip-path="url(#${id}${front?"f":"b"})"><ellipse cx="50" cy="50" rx="72" ry="15" fill="none" stroke="${c}" stroke-width="3.2"/><ellipse cx="50" cy="50" rx="72" ry="15" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="3.2"/></g>`:"";
 const pill=(x,y,w,h,col,o)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${h/2}" fill="${col}" fill-opacity="${o}"/>`;
 const art=k==="gas"?pill(-10,20,78,9,L,.3)+pill(38,36,80,7,D,.16)+pill(-6,52,60,10,L,.24)+pill(30,70,70,7,D,.16)+pill(8,84,50,6,L,.22)
  :k==="rock"?[[30,30,11],[62,24,6],[70,56,13],[36,66,8],[54,84,6],[16,50,5]].map(([x,y,r],q)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${q%2?L:D}" fill-opacity="${q%2?.26:.17}"/>`).join("")
  :`<path d="M-5 34C20 20 40 48 62 34S95 22 110 34" fill="none" stroke="${L}" stroke-opacity=".32" stroke-width="8" stroke-linecap="round"/><path d="M-5 62C18 50 38 74 60 62S92 50 110 62" fill="none" stroke="${D}" stroke-opacity=".16" stroke-width="7" stroke-linecap="round"/><path d="M10 84C28 76 44 90 62 82" fill="none" stroke="${L}" stroke-opacity=".26" stroke-width="6" stroke-linecap="round"/>`;
 return `<svg class="orb" viewBox="0 0 100 100" aria-hidden="true"><defs><clipPath id="${id}c"><circle cx="50" cy="50" r="50"/></clipPath><clipPath id="${id}b"><rect x="-40" y="-40" width="180" height="90"/></clipPath><clipPath id="${id}f"><rect x="-40" y="50" width="180" height="90"/></clipPath></defs>
 ${rg(0)}<g clip-path="url(#${id}c)"><rect width="100" height="100" fill="${c}"/><rect width="100" height="100" fill="${D}" fill-opacity=".3"/><circle cx="36" cy="36" r="56" fill="${c}"/><g transform="rotate(${tilt} 50 50)">${art}</g>
 <rect class="veil" width="100" height="100" fill="${D}" fill-opacity=".42"/></g>${rg(1)}</svg>`}
function stars(id,n,seed,spark){const c=document.getElementById(id),d=Math.min(devicePixelRatio||1,2),w=innerWidth,h=innerHeight;c.width=w*d;c.height=h*d;const x=c.getContext("2d");x.scale(d,d);
 let s=seed;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;x.fillStyle="#fff";
 for(let i=0;i<n;i++){x.globalAlpha=.25+rnd()*.5;x.beginPath();x.arc(rnd()*w,rnd()*h,.5+rnd()*.7,0,7);x.fill()}
 for(let i=0;i<spark;i++){const px=rnd()*w,py=rnd()*h,r=3.5+rnd()*3.5;x.globalAlpha=.55+rnd()*.35;x.beginPath(); /* four-point sparkle */
  x.moveTo(px,py-r);x.quadraticCurveTo(px,py,px+r,py);x.quadraticCurveTo(px,py,px,py+r);x.quadraticCurveTo(px,py,px-r,py);x.quadraticCurveTo(px,py,px,py-r);x.fill()}}
function sky2(){const n=Math.round(innerWidth*innerHeight/9000);stars("stars",n,11,0);stars("stars2",Math.round(n/4),97,Math.max(8,Math.round(n/9)))} /* topic -> picture number, chosen by eye */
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
  b.innerHTML=`<span class="bob"><span class="halo"></span>${planet(n,i)}<span class="orbit"></span><span class="ring">${ts.map((t,j)=>`<i class="${t.live?"l":""}" style="--a:${Math.round(360/Math.max(ts.length,3)*j+i*40)}deg"></i>`).join("")}</span>`+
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
