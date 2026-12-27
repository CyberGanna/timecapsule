list.className='lf-grid';/*tc-soon*/
    if(!render.q){render.q=window.matchMedia('(max-width:640px)');render.q.addEventListener('change',function(){render()});
      setInterval(function(){[].forEach.call(list.querySelectorAll('[data-at]'),function(e){var t=+e.getAttribute('data-at');e.textContent=inMin(t);e.classList.toggle('rw-soon',t-Date.now()<9e5)})},15000)}
    function inMin(t){return 'in '+Math.max(1,Math.ceil((t-Date.now())/6e4))+' min'}
    /* a sample table that starts within the hour, as a row of the Tables page; row() gives the table to remember at sign-up */
    function soon(r,i){var st=3e5,t=Math.ceil((Date.now()+[10,20,35,45][i%4]*6e4)/st)*st,d=new Date(t),hm=('0'+d.getHours()).slice(-2)+':'+('0'+d.getMinutes()).slice(-2),
        h=row([r[0],hm,'Today',r[3],r[4],r[5]],i),n=+(r[5].match(/^(\d+)/)||[0,0])[1];
      return h.slice(0,h.indexOf('>')+1).replace('class="lf-cc"','class="lf-cc lf-rw"')+
        '<div class="rw-t"><b data-noi18n>'+hm+'</b><span data-at="'+t+'"'+(t-Date.now()<9e5?' class="rw-soon"':'')+'>'+inMin(t)+'</span></div>'+
        '<div class="rw-m"><h4 data-noi18n>'+esc(r[3])+'</h4><div class="rw-h"><i></i><span class="rw-c">'+cur+'</span><span> · </span><span>Host</span> <b data-noi18n>'+r[4][0]+'</b></div></div>'+
        '<div class="cc-btns">'+h.match(/<a class="cc-sv"[^>]*>/)[0]+'Save</a><span class="rw-f">'+n+' '+(n===1?'chair':'chairs')+' free</span></div></article>'}
    var ph=render.q.matches;list.parentNode.classList.toggle('lf-nolv',!lv.length);
    list.innerHTML=ph?lv.map(function(r,i){return row(r,i)}).join('')+(up.length?'<div class="lf-soon"><h3>Starting soon</h3><span>within the next hour</span></div>'+up.map(soon).join(''):''):
      lv.concat(up).map(function(r,i){return row(r,i)}).join('');
