/* ==========================================================================
   Adin Elementor — scroll-linked hero
   Reads the visitor's scroll progress through the tall `.adin-hero` section
   and fades the editable hero beats in and out. Everything it animates is a
   normal Elementor widget, so texts, images and buttons stay editable.
   ========================================================================== */
(function () {
  "use strict";

  var hero = document.querySelector(".adin-hero");
  if (!hero) return;

  var beats = Array.prototype.slice.call(hero.querySelectorAll(".adin-hero-beat"));
  if (!beats.length) return;

  /* each beat: [fadeInStart, fullStart, fullEnd, fadeOutEnd] as a share of the hero scroll */
  var ranges = [[-1, -0.5, 0.18, 0.3], [0.26, 0.4, 0.56, 0.66], [0.6, 0.72, 1.4, 1.8]];
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var queued = false;

  function clamp01(value) {
    return Math.max(0, Math.min(1, value));
  }

  function paint() {
    queued = false;
    var distance = hero.offsetHeight - window.innerHeight;
    var progress = distance > 0 ? clamp01(-hero.getBoundingClientRect().top / distance) : 0;

    hero.style.setProperty("--hero-p", progress.toFixed(4));
    if (reduceMotion) return;

    beats.forEach(function (beat, index) {
      var range = ranges[index] || ranges[ranges.length - 1];
      var opacity;

      if (progress < range[1]) opacity = clamp01((progress - range[0]) / (range[1] - range[0]));
      else if (progress <= range[2]) opacity = 1;
      else opacity = 1 - clamp01((progress - range[2]) / (range[3] - range[2]));

      beat.style.opacity = opacity.toFixed(3);
      beat.style.transform = "translate3d(0," + ((1 - opacity) * (progress < range[1] ? 26 : -26)).toFixed(1) + "px,0)";
      beat.style.pointerEvents = opacity > 0.6 ? "auto" : "none";
    });
  }

  function requestPaint() {
    if (queued) return;
    queued = true;
    window.requestAnimationFrame(paint);
  }

  window.addEventListener("scroll", requestPaint, { passive: true });
  window.addEventListener("resize", requestPaint);
  paint();
})();
