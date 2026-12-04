/* ==========================================================================
   Adin Elementor — scroll-linked hero + mobile navigation
   The hero holds an editable Elementor video widget. Its playback position
   follows the visitor's scroll through the tall `.adin-hero` section, while
   the three editable text beats fade in and out. Everything it drives is a
   normal Elementor widget, so texts, video and buttons stay editable.
   ========================================================================== */
(function () {
  "use strict";

  /* ---------- mobile navigation ----------------------------------------- */
  var nav = document.querySelector(".adin-nav");
  var navToggle = nav && nav.querySelector(".adin-nav-toggle .elementor-button");

  if (nav && navToggle) {
    navToggle.setAttribute("role", "button");
    navToggle.setAttribute("aria-expanded", "false");
    navToggle.setAttribute("aria-label", "منو");

    navToggle.addEventListener("click", function (event) {
      event.preventDefault();
      var open = nav.classList.toggle("is-open");
      navToggle.setAttribute("aria-expanded", open ? "true" : "false");
    });

    nav.addEventListener("click", function (event) {
      var link = event.target.closest ? event.target.closest(".adin-navlinks a") : null;
      if (!link || !nav.classList.contains("is-open")) return;
      nav.classList.remove("is-open");
      navToggle.setAttribute("aria-expanded", "false");
    });
  }

  /* ---------- scroll-linked hero ---------------------------------------- */
  var hero = document.querySelector(".adin-hero");
  if (!hero) return;

  var beats = Array.prototype.slice.call(hero.querySelectorAll(".adin-hero-beat"));
  var video = hero.querySelector(".adin-hero-video video");

  /* each beat: [fadeInStart, fullStart, fullEnd, fadeOutEnd] as a share of the hero scroll */
  var ranges = [[-1, -0.5, 0.18, 0.3], [0.26, 0.4, 0.56, 0.66], [0.6, 0.72, 1.4, 1.8]];
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var queued = false;

  if (video) {
    video.pause();
    video.muted = true;
    video.setAttribute("muted", "");
    video.setAttribute("playsinline", "");
    video.preload = "auto";
  }

  function clamp01(value) {
    return Math.max(0, Math.min(1, value));
  }

  /* Scroll position drives the film: 0 = first frame, 1 = last frame. */
  function scrub(progress) {
    if (!video || !isFinite(video.duration) || !video.duration) return;
    var time = Math.min(video.duration - 0.04, Math.max(0, progress * video.duration));
    if (Math.abs(video.currentTime - time) < 0.02) return;
    if (typeof video.fastSeek === "function") video.fastSeek(time);
    else video.currentTime = time;
  }

  function paint() {
    queued = false;
    var distance = hero.offsetHeight - window.innerHeight;
    var progress = distance > 0 ? clamp01(-hero.getBoundingClientRect().top / distance) : 0;

    hero.style.setProperty("--hero-p", progress.toFixed(4));
    if (reduceMotion) return;

    scrub(progress);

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

  if (video) {
    video.addEventListener("loadedmetadata", requestPaint);
    video.addEventListener("loadeddata", requestPaint);
  }

  window.addEventListener("scroll", requestPaint, { passive: true });
  window.addEventListener("resize", requestPaint);
  paint();
})();
