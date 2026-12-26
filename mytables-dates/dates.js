/* mytables-dates: date tile on every row, the when-line under the question, no day headings on Upcoming */
(function(){
if(window.__tcMtDates)return;window.__tcMtDates=1;
var o={timeCell:timeCell,row:row,render:render};
function ok(t){return t&&!t.bk&&(t.live||t.at)}
function when(t){
  if(t.live)return '<span class="lv"><i></i>Live</span> · '+t.live+' min in';
  var d=new Date(t.at),k=dayKey(t.at);
  if(!t.past&&k===0){var u=until(t.at);return 'Today · '+hhmm(d)+(u?' · <em>'+u+'</em>':"")}
  return (k===1&&!t.past?"Tomorrow":DAYN[d.getDay()]+" "+d.getDate()+" "+MON[d.getMonth()])+" · "+hhmm(d);
}
timeCell=function(t){
  if(!ok(t))return o.timeCell(t);
  var d=new Date(t.live?NOW:t.at),today=t.live||(!t.past&&dayKey(t.at)===0);
  return '<div class="tm mtd'+(today?" today":"")+(t.past?" gone":"")+'" aria-hidden="true"><small>'+MON[d.getMonth()]+"</small><b>"+d.getDate()+"</b></div>";
};
row=function(t){
  var h=o.row(t);
  return ok(t)?h.replace("</h3>",'</h3><div class="mtd-when">'+when(t)+"</div>"):h;
};
render=function(){
  o.render.apply(this,arguments);
  var m=document.getElementById("main");if(m)m.classList.toggle("mt-dates",S.tab==="up"&&S.role!=="backed");
};
render();
})();
