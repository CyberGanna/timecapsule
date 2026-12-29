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
f.write_text(s.replace(a, a + js))
print("ok")
