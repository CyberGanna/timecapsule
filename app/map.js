/* app/map.html = the Universe map of the mock-up's Profile page, alone. Everything else on that page is
   put away, and the page tells the profile around it how tall it is. */
(function () {
  "use strict";
  var sec = document.querySelector(".lbreads");
  if (!sec) return;
  for (var el = sec; el && el !== document.body; el = el.parentElement) {
    el.classList.add("sds-on");
    Array.prototype.forEach.call(el.parentElement.children, function (x) { if (x !== el && !/^(SCRIPT|STYLE|LINK)$/.test(x.tagName)) x.classList.add("sds-off"); });
  }
  // links in the sample page lead nowhere here
  document.addEventListener("click", function (e) { if (e.target.closest && e.target.closest("a[href]")) { e.preventDefault(); e.stopPropagation(); } }, true);
  var tell = function () { parent.postMessage({ sdsMap: Math.ceil(sec.getBoundingClientRect().height) + 4 }, location.origin); };
  if (window.ResizeObserver) new ResizeObserver(tell).observe(sec);
  addEventListener("load", tell); tell();
})();
