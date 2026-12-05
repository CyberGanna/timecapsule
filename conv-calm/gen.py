import json,html
d=json.load(open('data.json'))
chap=[("0:04","Arriving"),("3:57","What luck hands us"),("6:36","Freedom as a language"),("9:40","The biscuit"),("17:52","Moral luck"),("23:44","Children and fate"),("32:10","The library"),("36:40","Can freedom shrink?"),("40:03","Owning it"),("47:45","Other people's luck"),("54:56","What we take home")]
sec=lambda t:int(t.split(':')[0])*60+int(t.split(':')[1])
cs=[sec(c[0]) for c in chap]
tx=[];ci=-1
for L in d['lines']:
    s=sec(L['t'])
    while ci+1<len(cs) and s>=cs[ci+1]:
        ci+=1
        tx.append(f'<li class="chd" id="ch{ci}" data-i="{ci}"><span>{chap[ci][0]}</span><b>{html.escape(chap[ci][1])}</b></li>')
    who=html.escape(L['who'].replace(' (you)',''))+(' <i>(you)</i>' if L['you'] else '')
    host='<em>Host</em>' if L['host'] else ''
    tx.append(f'<li class="ln{" you" if L["you"] else ""}"><span class="av" style="--a:{L["col"]}">{L["av"]}</span><div><div class="who"><b>{who}</b>{host}<small>{L["t"]}</small></div><p>{html.escape(L["p"])}</p></div></li>')
chl=''.join(f'<li><button data-i="{i}"><span>{t}</span>{html.escape(n)}</button></li>' for i,(t,n) in enumerate(chap))
fonts=open('fonts.css').read()
tpl=open('tpl.html').read()
out=tpl.replace('/*FONTS*/',fonts).replace('<!--TX-->',''.join(tx)).replace('<!--CHL-->',chl)
open('/mnt/project-files/conv-calm/mockup.html','w').write(out)
print(len(out))
