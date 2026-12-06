"""Universe map hint becomes a one-time tip (Karim 2026-12-06).
The permanent caption "Tap to open topic. Tap photo to see all." under the My universe map is hidden.
A small bubble (same look as the Tables swipe tip) says "Tap a planet to open it, or the photo to see
them all." (neutral: Books planets are topics, Films planets are genres) on the first 3 visits, and is gone for good once a planet or the photo is tapped
(or the bubble itself). Remembered per browser (localStorage tc-unitip-n / tc-unitip-done).
Prototype: add ?tip to the address to see it again. The visitor-only "· N you both read" link stays.
Idempotent. Usage: python3 universe-tip/patch.py [files...]  (default: Profile v2). Run before fouc/."""
import sys,re,pathlib
here=pathlib.Path(__file__).parent
files=sys.argv[1:] or [str(here.parent/'profile/timecapsule-profile-v2.html')]
block='<style id="tc-unitip">'+(here/'tip.css').read_text()+'</style><script id="tc-unitip-js">'+(here/'tip.js').read_text()+'</script>'
for f in files:
    s=open(f).read()
    s=re.sub(r'<style id="tc-unitip">.*?</style><script id="tc-unitip-js">.*?</script>','',s,flags=re.S)
    i=s.rfind('</body>')
    s=s[:i]+block+s[i:] if i>=0 else s+block
    open(f,'w').write(s);print('patched',f)
