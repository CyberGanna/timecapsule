#!/usr/bin/env python3
"""Mock-up "Host a table": the table gets one of our pictures at once, with Shuffle, See all
and Use my own, (the spin and the grid are in pictures/picker.js).
Safe to run again. Run it again after create.html is rebuilt."""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "tc-table-picture"
BLOCK = r"""<!--tc-table-picture--><style id="tc-table-picture">
#ntcover .pkw{display:block;width:100%;min-width:0}
#ntcover .pkimg{display:block;width:100%;max-width:320px;aspect-ratio:40/21;object-fit:cover;border-radius:14px}
#cpage #ntcover .pkw .cvimg{width:100%;max-width:320px;height:auto!important;aspect-ratio:40/21}
#ntcover .pkw .cvside{width:100%;max-width:320px;margin-top:8px}
.pkb{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.pkb button{border:0;border-radius:10px;padding:10px 16px;font:500 14px/1.2 inherit;font-family:inherit;color:#EEF1FF;background:rgba(238,241,255,.1);cursor:pointer}
.pkb button:hover{background:rgba(238,241,255,.17)}
#cpage .opt:has(.pkw){display:block}
#cpage .opt:has(.pkw) .optl{display:none}
#ntcover:has(.pkw){display:block;width:100%;margin-top:10px}
#ntcover .gal{display:grid;grid-template-columns:repeat(auto-fill,minmax(96px,1fr));gap:6px;max-height:264px;grid-auto-rows:max-content;align-content:start;overflow-y:auto;overscroll-behavior:contain;margin-top:10px;padding:2px}
#ntcover .gal button{all:unset;cursor:pointer;border-radius:9px;overflow:hidden;aspect-ratio:3/2;display:block}
#ntcover .gal img{display:block;width:100%;height:100%;object-fit:cover}
#ntcover .gal button[aria-pressed="true"]{outline:2px solid #17C3C8;outline-offset:-2px}
#ntcover .gal button:focus-visible{outline:2px solid #fff;outline-offset:-2px}
</style>
<script src="/pictures/list.js"></script>
<script src="/pictures/picker.js"></script>
<script>
(function () {
  if (!window.SDSPics || !window.SDSPicker) return;
  var drawCover = coverHTML, preview = ntPreview, take = setCover, slot = {};
  var box = function () { return document.getElementById("ntcover"); };
  var buttons = '<div class="pkb"><button type="button" data-pk="ours">Shuffle</button><button type="button" data-pk="all" aria-expanded="false">See all</button><button type="button" data-pk="own">Use my own</button></div>';
  function redraw() { if (box()) box().innerHTML = coverHTML(); }
  function use(src) {
    if (slot[src] == null) { IMGS.push(src); slot[src] = IMGS.length - 1; }
    if (window.tcSetPos) tcSetPos(); if (window.tcSetZoom) tcSetZoom(1);
    nt.img = slot[src]; nt.kind = "ours"; nt.ourTopic = nt.theme;
    redraw();
  }
  coverHTML = function () {
    if (nt.img != null && nt.kind === "own") return '<div class="pkw">' + drawCover() + buttons + "</div>";
    var src = nt.img != null ? IMGS[nt.img] : "";
    return '<div class="pkw">' + (src ? '<img class="pkimg" src="' + src + '" alt="Table picture">' : "") + buttons + "</div>";
  };
  setCover = function (file) { if (file && /^image\//.test(file.type)) nt.kind = "own"; take(file); };
  ntPreview = function () {
    /* no picture yet, their own removed, or the topic changed under one of ours: pick one for the topic */
    if (nt.img == null || (nt.kind === "ours" && nt.ourTopic !== nt.theme)) { var s = SDSPics.random(nt.theme); if (s) use(s); }
    preview();
  };
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("#ntcover [data-pk]"); if (!b) return;
    e.preventDefault(); e.stopPropagation();
    var kind = b.dataset.pk, now = nt.img != null ? IMGS[nt.img] : "";
    var done = function (src) { use(src); preview(); };
    if (kind === "own") document.getElementById("ntfile").click();
    else if (kind === "all") SDSPicker.gallery(b, b.parentNode, nt.theme, now, done);
    else {
      var img = box().querySelector(".pkimg");
      if (!img) { done(SDSPics.random(nt.theme, now)); return; }
      b.disabled = true; SDSPicker.spin(img, nt.theme, now, done);
    }
  }, true);
})();
</script>
<!--/tc-table-picture-->
"""
for name in ["help/live-pages/create.html", "invite/pages/create.html", "help/live-pages/agenda.html", "invite/pages/agenda.html"]:
    f = ROOT / name
    s = f.read_text(encoding="utf-8")
    start, stop = "<!--" + MARK + "-->", "<!--/" + MARK + "-->"
    if start in s:   # run again: swap the old block for the new one, where it is
        s = s[:s.index(start)] + BLOCK.strip("\n") + s[s.index(stop) + len(stop):]
    else:            # first time: at the very end, before the page's own last </body> if the file ends with one
        tail = s.rstrip()
        end = tail.rfind("</body>")
        if end >= 0 and tail[end:].replace(" ", "").replace("\n", "") in ("</body>", "</body></html>"):
            s = tail[:end] + BLOCK.strip("\n") + "\n" + tail[end:] + "\n"
        else:
            s = tail + "\n" + BLOCK.strip("\n") + "\n"
    f.write_text(s, encoding="utf-8")
    print("patched", name)
