#!/usr/bin/env python3
"""Mock-up "Host a table": the table gets one of our pictures at once, with See all and Use my own
(the grid is in pictures/picker.js).
Safe to run again. Run it again after create.html is rebuilt."""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "tc-table-picture"
BLOCK = r"""<!--tc-table-picture--><style id="tc-table-picture">
#ntcover .pkw{display:block;width:100%;min-width:0}
#ntcover .pkimg{display:block;width:100%;max-width:320px;aspect-ratio:40/21;object-fit:cover;border-radius:14px}
#cpage #ntcover .pkw .cvimg{width:100%;max-width:320px;height:auto!important;aspect-ratio:40/21!important}
#ntcover .pkw .cvside{width:100%;max-width:320px;margin-top:8px}
.pkb{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.pkb button{border:0;border-radius:10px;padding:10px 16px;font:500 14px/1.2 inherit;font-family:inherit;color:#EEF1FF;background:rgba(238,241,255,.1);cursor:pointer}
.pkb button:hover{background:rgba(238,241,255,.17)}
#cpage .opt:has(.pkw){display:block}
#cpage .opt:has(.pkw) .optl{display:none}
#ntcover:has(.pkw){display:block;width:100%;margin-top:10px}
#ntcover .gal{display:grid;grid-template-columns:repeat(auto-fill,minmax(96px,1fr));gap:6px;max-height:264px;grid-auto-rows:max-content;align-content:start;overflow-y:auto;overscroll-behavior:contain;margin-top:10px;padding:2px}
/* phones: the pictures run down the page itself, so there is one scroll, not a box that scrolls inside the page */
@media (max-width:640px){#ntcover .gal{max-height:none;overflow:visible;grid-template-columns:repeat(3,minmax(0,1fr))}}
#ntcover .gal button{all:unset;cursor:pointer;border-radius:9px;overflow:hidden;aspect-ratio:3/2;display:block}
#ntcover .gal img{display:block;width:100%;height:100%;object-fit:cover}
#ntcover .gal button[aria-pressed="true"]{outline:2px solid #17C3C8;outline-offset:-2px}
#ntcover .gal button:focus-visible{outline:2px solid #fff;outline-offset:-2px}
.pknote{margin:0;font-size:14px;line-height:1.3;color:#A9B0D6;text-align:right}
#cpage .opt:has(.pk0){display:flex;align-items:baseline;justify-content:space-between;gap:12px}
#cpage .opt:has(.pk0) .l{margin:0!important;padding:0!important}
#cpage #ntcover:has(.pk0){display:block;width:auto;margin:0}
html.tchost #cpage .hb-topic{order:0}
#cpage .hb-topic .hb-v:empty::after{content:"Choose a topic";color:#17C3C8}
</style>
<script src="/pictures/list.js"></script>
<script src="/pictures/picker.js"></script>
<script>
(function () {
  if (!window.SDSPics || !window.SDSPicker) return;
  var drawCover = coverHTML, preview = ntPreview, take = setCover, slot = {};
  var box = function () { return document.getElementById("ntcover"); };
  var buttons = '<div class="pkb"><button type="button" data-pk="all" aria-expanded="false">See all</button><button type="button" data-pk="own">Use my own</button></div>';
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
    /* no topic yet: nothing of ours to show, the Picture box stays folded to one line */
    if (!src && !nt.theme) return '<div class="pkw pk0"><p class="pknote">After you choose a topic</p></div>';
    return '<div class="pkw">' + (src ? '<img class="pkimg" src="' + src + '" alt="Table picture">' : "") + buttons + "</div>";
  };
  setCover = function (file) { if (file && /^image\//.test(file.type)) nt.kind = "own"; take(file); };
  ntPreview = function () {
    /* no picture yet, their own removed, or the topic changed under one of ours: pick one for the topic */
    if (nt.theme && (nt.img == null || (nt.kind === "ours" && nt.ourTopic !== nt.theme))) { var s = SDSPics.random(nt.theme); if (s) use(s); }
    preview();
    if (box() && !box().querySelector(".pkw")) redraw();
    /* the form opens with no topic: the table needs one before it can be hosted */
    var b = document.getElementById("create"), h = document.getElementById("nthint");
    if (b && !nt.theme) {
      b.disabled = true;
      if (h && nt.title.trim().length >= 3) h.textContent = "Choose a topic to open the table.";
    }
  };
  /* phone: a tap on the greyed Host button says what is missing and opens the Topic row */
  var NEED = "Add what you want to discuss to open the table.";
  document.addEventListener("click", function (e) {
    if (!e.target.closest || !e.target.closest("#cpage .hb-foot")) return;
    var p = document.getElementById("cpage"), need = p.querySelector(".hs-need"), c = p.querySelector("#create");
    if (!need || !c || !c.disabled) return;
    var noTopic = !nt.theme && nt.title.trim().length >= 3;
    need.textContent = noTopic ? "Choose a topic to open the table." : NEED;
    if (!noTopic) return;
    e.stopPropagation(); need.hidden = false;
    var row = p.querySelector(".hb-topic"); if (row && !row.classList.contains("open")) row.querySelector(".hb-row").click();
  }, true);
  document.addEventListener("click", function (e) {
    if (e.target.closest && e.target.closest("#cpage [data-nth],#cpage [data-spark]")) setTimeout(function () { var n = document.querySelector("#cpage .hs-need"); if (n && nt.theme) n.hidden = true; }, 0);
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
    # the form opens with no topic chosen (it used to open on Philosophy, the first in the list)
    s = s.replace('theme:"Philosophy",whenK', 'theme:"",whenK')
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
