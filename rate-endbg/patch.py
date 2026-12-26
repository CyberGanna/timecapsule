"""Rate & tip page backdrop: today's Live Table (no Transcript panel, Chat & notes closed, ENDED pill)
instead of the old screenshot with the live transcript (Karim 2026-12-08). Re-run after rebuilding the page."""
import base64, re, os
D = os.path.dirname(os.path.abspath(__file__))
F = "rate-tip/timecapsule-rate-tip.html"
b = lambda n: base64.b64encode(open(os.path.join(D, n), "rb").read()).decode()
s = open(F, encoding="utf-8").read()
s, a = re.subn(r'(\.endbg\{position:fixed;inset:0;background:#1B2144 url\(data:image/jpeg;base64,)[^)]*', lambda m: m.group(1) + b("desk.jpg"), s, count=1)
s, c = re.subn(r'(@media \(max-width:600px\)\{\.endbg\{background-image:url\(data:image/jpeg;base64,)[^)]*', lambda m: m.group(1) + b("phone.jpg"), s, count=1)
assert a == 1 and c == 1, (a, c)
open(F, "w", encoding="utf-8").write(s)
print("rate-endbg:", F)
