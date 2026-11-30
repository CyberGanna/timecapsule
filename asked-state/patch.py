"""Plan round N: people who asked for a seat are ticked on Create a table only if the
host pressed Invite for them on the Conversation page; otherwise they are listed
unticked. "Not this time" leaves them out. (Gabriele 2026-11-30)
Usage: python3 asked-state/patch.py"""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
f = root / "library/timecapsule-library.html"; s = f.read_text()
o = """try{var A=JSON.parse(sessionStorage.getItem("tc-asked")||'["Amara","Yuki"]').filter(function(x){return x!==n});if(ok)A.push(n);sessionStorage.setItem("tc-asked",JSON.stringify(A))}catch(x){}"""
n = """try{var A=JSON.parse(sessionStorage.getItem("tc-asked")||"[]").filter(function(x){return x!==n});if(ok)A.push(n);sessionStorage.setItem("tc-asked",JSON.stringify(A));/*tc-asked-no*/var N=JSON.parse(sessionStorage.getItem("tc-asked-no")||"[]").filter(function(x){return x!==n});if(!ok)N.push(n);sessionStorage.setItem("tc-asked-no",JSON.stringify(N))}catch(x){}"""
if o in s: f.write_text(s.replace(o, n)); print("library patched")
for rel in ["help/live-pages/create.html", "help/live-pages/agenda.html"]:
    f = root / rel; s = f.read_text(); s0 = s
    o1 = 'try{var a=sessionStorage.getItem("tc-asked");return a?JSON.parse(a):["Amara","Yuki"]}catch(x){return ["Amara","Yuki"]}'
    n1 = ('/*tc-asked-state*/try{var no=JSON.parse(sessionStorage.getItem("tc-asked-no")||"[]");return ["Amara","Yuki"].filter(function(x){return no.indexOf(x)<0})}catch(x){return ["Amara","Yuki"]}')
    s = s.replace(o1, n1)
    o2 = """'<label class="tca"><input type="checkbox" checked data-n="'"""
    n2 = """'<label class="tca"><input type="checkbox"'+((c.ppl||INV().indexOf(n)>=0)?' checked':'')+' data-n="'"""
    s = s.replace(o2, n2)
    if "function INV(" not in s and n2 in s:
        s = s.replace('function asked(){', 'function INV(){try{return JSON.parse(sessionStorage.getItem("tc-asked")||"[]")}catch(x){return []}}function asked(){', 1)
    if s != s0: f.write_text(s); print("patched", rel)
