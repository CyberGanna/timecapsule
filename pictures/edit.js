/* Edit table and Change picture: the picture can come from our own pictures of the table's topic
 * ("See all", the same list as on Host a table) or from the host ("Use my own"). */
(function () {
  "use strict";
  var sheet = document.getElementById("sheet");
  if (!sheet || !window.SDSPics || !window.SDSPicker) return;
  var cur = null, chosen = "";
  /* My tables: remember which table the pop-up is about (a past table shows no topic in the pop-up) */
  ["sheetEdit", "sheetPic"].forEach(function (n) {
    var f = window[n]; if (typeof f !== "function") return;
    window[n] = function (t) { cur = t; return f.apply(this, arguments); };
  });
  function topic() {
    var b = sheet.querySelector('[data-tag][aria-pressed="true"],[data-te-tag][aria-pressed="true"]');
    if (b) return b.dataset.tag || b.dataset.teTag;
    var l = sheet.querySelector(".et-lock .et-tp,.te-lock span");
    if (l && l.textContent.trim()) return l.textContent.trim();
    if (cur && (cur.theme || cur.topic)) return cur.theme || cur.topic;
    try { var t = typeof T === "function" && T(); if (t && t.topic) return t.topic; } catch (e) {}
    return "";
  }
  function pick(src) {
    var f = sheet.querySelector("#et-f,#te-f"); if (!f) return;
    fetch(src).then(function (r) { return r.blob(); }).then(function (b) {
      var dt = new DataTransfer(); dt.items.add(new File([b], "picture.webp", { type: b.type || "image/webp" }));
      f.files = dt.files; chosen = src; sheet.classList.add("pk-lib");
      f.dispatchEvent(new Event("change", { bubbles: true }));
    });
  }
  function run() {
    var side = sheet.querySelector(".et-side,.te-side"); if (!side) return;
    var lab = side.querySelector("label"), own = lab && lab.querySelector("span");
    if (!side.querySelector(".pk-all")) {
      chosen = ""; sheet.classList.remove("pk-lib");
      var row = document.createElement("div"); row.className = "pk-row";
      row.innerHTML = '<button type="button" class="pk-all" aria-expanded="false">See all</button>';
      side.insertBefore(row, side.firstChild); if (lab) row.appendChild(lab);
    }
    if (own && own.textContent !== "Use my own") own.textContent = "Use my own";
  }
  new MutationObserver(run).observe(sheet, { childList: true, subtree: true });
  sheet.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest(".pk-all"); if (!b) return;
    e.stopPropagation();
    var box = b.closest(".et-pic,.te-pic"), tp = topic(); if (!box || !tp) return;
    window.SDSPicker.gallery(b, box, tp, chosen, pick);
  });
  /* a new topic: the open list belongs to the old one */
  sheet.addEventListener("click", function (e) {
    if (!(e.target.closest && e.target.closest("[data-tag],[data-te-tag]"))) return;
    var g = sheet.querySelector(".gal"), b = sheet.querySelector(".pk-all");
    if (g) { g.remove(); if (b) b.setAttribute("aria-expanded", "false"); }
  }, true);
  /* drag and zoom are for the host's own picture only */
  sheet.addEventListener("change", function (e) {
    if (e.isTrusted && (e.target.id === "et-f" || e.target.id === "te-f")) { chosen = ""; sheet.classList.remove("pk-lib"); }
  }, true);
  run();
})();
