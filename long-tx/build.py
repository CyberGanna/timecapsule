import json, random
from transcript import L
from extra import X
L=[list(x) for x in L]
for anchor,ins in X:
    if not ins: continue
    sp,txt=anchor.split("\x00")
    idx=[i for i,x in enumerate(L) if x[0]==sp and x[1].startswith(txt)]
    assert len(idx)==1,anchor
    L[idx[0]+1:idx[0]+1]=ins
random.seed(7); t=4.0; out=[]
for sp,w in L:
    stamp="%d:%02d"%(int(t)//60,int(t)%60)
    if sp=="": out.append([stamp,"",stamp]); t+=w+random.uniform(2,5); continue
    out.append([stamp,sp,w])
    t+=len(w.split())/1.75+random.uniform(1.5,4.5)
words=sum(len(x[1].split()) for x in L if x[0])
print(len(out),"lines",words,"words, ends",out[-1][0])
json.dump(out,open("tx.json","w"),ensure_ascii=False)
