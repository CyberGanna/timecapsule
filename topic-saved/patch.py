#!/usr/bin/env python3
"""My universe: books a member saved before the topic changes move to today's topics
(Energy, Science -> Science & Tech; Art -> Art & Design; Work & Tech -> Work & Money).
The list is kept in the browser, so changing the sample list alone never reached people who had saved.
Films keep their genres; topics people named themselves are untouched. Safe to run twice.
Run on help/live-pages/myuniverse.html after topic-rename/, before lang-dormant/ and fouc/."""
import re, pathlib
f = pathlib.Path(__file__).resolve().parent.parent / "help/live-pages/myuniverse.html"
s = f.read_text()
s = re.sub(r'/\*tc-topicsaved\*/.*?/\*end tc-topicsaved\*/\n', '', s, flags=re.S)
js = '''/*tc-topicsaved*/
(function(){var M={"energy":["Science & Tech","#8BE38B"],"science":["Science & Tech","#8BE38B"],"art":["Art & Design","#FF6F91"],"work & tech":["Work & Money","#A9B8D9"]},ch=false,out=[];
  R.forEach(function(t){var m=t&&!t.g&&M[String(t.n).toLowerCase()];if(m){t.n=m[0];t.c=m[1];ch=true}
    var same=t&&!t.g&&out.filter(function(o){return !o.g&&o.n===t.n})[0];
    if(same&&ch){(t.b||[]).forEach(function(b){if(!same.b.some(function(x){return x.t===b.t&&x.a===b.a&&(x.k||"book")===(b.k||"book")}))same.b.push(b)})}else out.push(t)});
  if(ch){R=out;try{localStorage.setItem(KEY,JSON.stringify(R))}catch(e){}}})();
/*end tc-topicsaved*/
'''
a = "if(!Array.isArray(R))R=seed();\n"
assert s.count(a) == 1
s = s.replace(a, a + js)

# Add book offers all 15 table topics in their usual order, then the person's own ones, then "New topic..."
ALL = '[["Philosophy","#F4A6D7"],["Religion","#C9A7FF"],["Home","#7FF0F2"],["Craft","#FF9E8A"],["Travel","#E9F27A"],["Science & Tech","#8BE38B"],["History","#E8B577"],["Society","#FFD166"],["Wellbeing","#9BE7C4"],["Books & Films","#FFA8A8"],["Work & Money","#A9B8D9"],["Languages","#E8E4D8"],["Sport","#FFA24C"],["Art & Design","#FF6F91"],["Music","#9FA8FF"]]'
if "/*tc-alltopics*/" not in s:
    def once(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    once("function fillTopics(sel){const f=kind===\"film\";const o=R.map((t,i)=>(!!t.g===f)?",
         "/*tc-alltopics*/const TALL=" + ALL + ";\n"
         "function fillTopics(sel){const f=kind===\"film\";const lab=n=>esc(window.TCI18N?TCI18N.t(n):n),std=n=>TALL.some(x=>x[0]===n);\n"
         "  const o=(f?\"\":TALL.map((x,j)=>{const i=R.findIndex(t=>!t.g&&t.n===x[0]);return `<option value=\"${i<0?\"all\"+j:i}\">${lab(x[0])}</option>`}).join(\"\"))+R.map((t,i)=>(!!t.g===f&&(f||!std(t.n)))?")
    once("ti=ex}else ti=+ti;",
         "ti=ex}else if(ti.slice(0,3)===\"all\"){const x=TALL[+ti.slice(3)];R.push({n:x[0],c:x[1],b:[]});ti=R.length-1}else ti=+ti;")
    # Italian and Spanish names the page does not have yet (languages are asleep, the words stay ready)
    once("/*tc-alltopics*/", """/*tc-alltopics*/(function(D,N){if(D)for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,{"Society":["Società","Sociedad"],"Wellbeing":["Benessere","Bienestar"],"Books & Films":["Libri e film","Libros y películas"],"Work & Money":["Lavoro e denaro","Trabajo y dinero"],"Languages":["Lingue","Idiomas"],"Sport":["Sport","Deporte"],"Art & Design":["Arte e design","Arte y diseño"]});\n""")
# A topic the person made up is offered only while it holds a book (a test word like "gjgjhg" goes away with its last book)
old, new = "(!!t.g===f&&(f||!std(t.n)))?", "(!!t.g===f&&(f||(!std(t.n)&&t.b.length)))?"
if new not in s:
    assert s.count(old) == 1
    s = s.replace(old, new)
f.write_text(s)
print("ok")
