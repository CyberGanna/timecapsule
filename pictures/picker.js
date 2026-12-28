/* The picture chooser of "Host a table": Shuffle (the topic's pictures run past and stop on one)
 * and See all (every picture of the topic, tap one). Needs pictures/list.js. */
window.SDSPicker = (function () {
  "use strict";
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  /* like a slot machine: the topic's pictures run past, slow down and stop on one; done(src) gets it */
  function spin(img, topic, from, done) {
    var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var reel = [], last = from;
    for (var i = 0; i < (still ? 1 : 12); i++) reel.push(last = window.SDSPics.random(topic, last));
    if (!reel[0]) return;
    var loading = reel.map(function (src) { return new Promise(function (ok) { var p = new Image(); p.onload = p.onerror = ok; p.src = src; }); });
    var started = false, start = function () {
      if (started) return; started = true;
      var k = 0;
      (function step() {
        if (img) { img.hidden = false; img.src = reel[k]; if (!still && img.animate) img.animate([{ transform: "translateY(-35%)", opacity: .4 }, { transform: "none", opacity: 1 }], { duration: 60 + k * 8, easing: "ease-out" }); }
        if (++k < reel.length) setTimeout(step, 60 + k * k * 1.6); else setTimeout(function () { done(reel[reel.length - 1]); }, 220);
      })();
    };
    Promise.all(loading).then(start); setTimeout(start, 1500); /* a slow line: don't keep the person waiting */
  }
  /* every picture of the topic, opened in place under "after"; a tap picks one. A second tap on "See all" closes it */
  function gallery(btn, after, topic, current, pick) {
    var old = after.nextElementSibling;
    if (old && old.classList.contains("gal")) { old.remove(); btn.setAttribute("aria-expanded", "false"); return; }
    var box = document.createElement("div"); box.className = "gal"; box.setAttribute("role", "group"); box.setAttribute("aria-label", "Pictures for " + topic);
    /* mixed afresh each time, so look-alike pictures don't sit together; the chosen one comes first */
    var list = window.SDSPics.all(topic).slice();
    for (var n = list.length - 1; n > 0; n--) { var r = Math.floor(Math.random() * (n + 1)), t = list[n]; list[n] = list[r]; list[r] = t; }
    var at = list.indexOf(current); if (at > 0) { list.splice(at, 1); list.unshift(current); }
    box.innerHTML = list.map(function (src, i) {
      return '<button type="button" data-gp="' + esc(src) + '" aria-label="Picture ' + (i + 1) + '" aria-pressed="' + (src === current) + '"><img src="' + esc(src) + '" alt="" loading="lazy"></button>';
    }).join("");
    box.addEventListener("click", function (e) {
      var b = e.target.closest("[data-gp]"); if (!b) return;
      e.stopPropagation(); box.remove(); btn.setAttribute("aria-expanded", "false"); pick(b.dataset.gp);
      /* the long list is gone: bring the chosen picture back into view */
      if (after.getBoundingClientRect().top < 0 && after.parentNode.scrollIntoView) after.parentNode.scrollIntoView({ block: "center" });
    });
    after.insertAdjacentElement("afterend", box); btn.setAttribute("aria-expanded", "true");
  }
  return { spin: spin, gallery: gallery };
})();
