/* mytables-tidy (Gabriele 2026-12-24: "Let's fix the My Tables view as well. It's a bit messy compared to Tables.
   Missing a line under the date for example."): My tables rows are drawn like the list rows of the Tables page.
   - second line of a row = topic (dot + name, no box) · Host <name>, as on Tables; your own tables say "You host"
   - the line by the faces says what Tables says: "2 chairs free" or "Table full"; a host keeps coming / free / invited
   - desktop: the table's picture in the square, as on Tables (phones keep no picture)
   The caps tags (CHAIR SAVED, YOU HOST, WAITLIST) are gone: the status is said once, in plain words. */
(function(){
if(typeof T==="undefined"||typeof render!=="function"||typeof row!=="function")return;
var D=window.TCI18N_DICT,N=__DICT__;if(D)for(var k in N)if(!(k in D))D[k]=N[k];
/* sample pictures: the same picture the Tables page shows for the same table */
var PIC={1:"1545987796-200677ee1011",2:"1505142468610-359e7d316be0",3:"1505664194779-8beaceb93744",4:"1473580044384-7ba9967e16a0",5:"1461360370896-922624d12aa1",
  11:"1519710164239-da123dc03ef4",12:"1465146344425-f00d5f5c8f07",13:"1532601224476-15c79f2f7a51",14:"1545671913-b89ac1b4ac10"};
var o={roleTag:roleTag,pplLine:pplLine,row:row};
var mine=function(t){return t.you==="host"};
roleTag=function(t){
  if(!t)return "";
  if(mine(t))return '<span class="mt-by"> · <span class="role host">'+(t.past?"You hosted":"You host")+'</span></span>';
  return t.host?'<span class="mt-by"> · <span>Host</span> <b>'+esc(t.host)+'</b></span>':"";
};
pplLine=function(t){
  if(!t)return "";
  var nth=function(n){return n===1?"1st":n===2?"2nd":n===3?"3rd":n+"th"};
  if(t.bk){
    if(t.wait||!t.host)return o.pplLine(t);
    if(t.past)return '<small><span>Your</span> '+t.bk+' <span>TimeCoins went to the host</span></small>';
    return '<small><span class="bk-coins">'+t.bk+' <span>TimeCoins on hold</span></span></small>';
  }
  if(mine(t))return o.pplLine(t);
  if(t.past){
    if(!t.rated){var d=Math.min(7,Math.max(1,7-Math.floor((Date.now()-(+t.at))/864e5)));
      return '<small>'+t.people.length+' <span>at the table</span> · <span class="unsv">'+(d===1?"1 day":d+" days")+' left to rate</span></small>'}
    return '<small>'+t.people.length+' <span>at the table</span></small>';
  }
  var left=t.seats-t.people.length;
  if(t.you==="wait")return '<small><span class="mt-full">Table full</span><span class="mt-wl"><span>Waitlist</span> · '+nth(t.waitPos)+'</span></small>';
  return left>0?'<small><span class="mt-free">'+left+' <span>'+(left===1?"chair free":"chairs free")+'</span></span></small>'
               :'<small><span class="mt-full">Table full</span></small>';
};
row=function(t){
  var h=o.row(t),p=t&&!t.bk&&PIC[t.id];
  if(p)h=h.replace(/(<div class="th"[^>]*>)<svg[\s\S]*?<\/svg>/,'$1<img src="https://images.unsplash.com/photo-'+p+'?w=160&h=160&fit=crop&q=70&auto=format" alt="" loading="lazy">');
  return h;
};
render();
})();
