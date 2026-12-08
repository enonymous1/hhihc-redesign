// Reveal-on-scroll, progressive enhancement only: content is fully
// visible without JS, and nothing animates for reduced-motion users.
(function () {
  "use strict";
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var pending = [];
  document
    .querySelectorAll("main section, main .card, main figure, main h2:not(summary h2)")
    .forEach(function (el) {
      // Only hide what starts below the fold; above-fold never flashes.
      if (el.getBoundingClientRect().top > window.innerHeight * 0.9) {
        el.classList.add("reveal");
        pending.push(el);
      }
    });
  if (!pending.length) return;
  var ticking = false;
  function sweep() {
    ticking = false;
    pending = pending.filter(function (el) {
      if (el.getBoundingClientRect().top < window.innerHeight * 0.92) {
        el.classList.add("revealed");
        return false;
      }
      return true;
    });
    if (!pending.length) window.removeEventListener("scroll", onScroll);
  }
  function onScroll() {
    if (!ticking) {
      ticking = true;
      window.requestAnimationFrame(sweep);
    }
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  sweep();
})();
