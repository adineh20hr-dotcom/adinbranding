/* ==========================================================================
   ADIN BRANDING — main.js
   Header state · mobile navigation · scroll reveal · scrollspy ·
   testimonial slider · newsletter validation
   ========================================================================== */
(function () {
  "use strict";

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- 1. Header scroll state ---------- */
  var header = document.querySelector(".site-header");
  var onScrollHeader = function () {
    if (!header) return;
    header.classList.toggle("is-scrolled", window.scrollY > 12);
  };
  onScrollHeader();

  /* ---------- 2. Mobile navigation ---------- */
  var toggle = document.querySelector(".nav-toggle");
  var mobileNav = document.getElementById("mobile-nav");
  var body = document.body;

  function setMenu(open) {
    if (!toggle || !mobileNav) return;
    toggle.setAttribute("aria-expanded", String(open));
    toggle.setAttribute("aria-label", open ? "بستن منوی راهبری" : "باز کردن منوی راهبری");
    mobileNav.hidden = !open;
    body.classList.toggle("is-locked", open);
  }

  if (toggle && mobileNav) {
    toggle.addEventListener("click", function () {
      setMenu(toggle.getAttribute("aria-expanded") !== "true");
    });

    mobileNav.addEventListener("click", function (event) {
      if (event.target.closest("a")) setMenu(false);
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
        setMenu(false);
        toggle.focus();
      }
    });

    window.addEventListener("resize", function () {
      if (window.innerWidth > 1240) setMenu(false);
    });
  }

  /* ---------- 3. Scroll reveal ---------- */
  var revealItems = document.querySelectorAll(".reveal");

  if (reduceMotion || !("IntersectionObserver" in window)) {
    revealItems.forEach(function (el) { el.classList.add("is-visible"); });
  } else {
    var revealObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          revealObserver.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.12 });

    revealItems.forEach(function (el) { revealObserver.observe(el); });
  }

  /* ---------- 4. Scrollspy ---------- */
  var navLinks = Array.prototype.slice.call(document.querySelectorAll(".nav__link"));
  var spyTargets = navLinks
    .map(function (link) {
      var href = link.getAttribute("href") || "";
      if (href.charAt(0) !== "#" || href === "#top") return null;
      var el = document.querySelector(href);
      return el ? { link: link, el: el } : null;
    })
    .filter(Boolean);

  function setActive(link) {
    navLinks.forEach(function (item) {
      var active = item === link;
      item.classList.toggle("is-active", active);
      if (active) item.setAttribute("aria-current", "true");
      else item.removeAttribute("aria-current");
    });
  }

  function runSpy() {
    if (!spyTargets.length) return;
    var offset = window.scrollY + (header ? header.offsetHeight : 78) + 90;
    var current = null;

    spyTargets.forEach(function (target) {
      if (target.el.offsetTop <= offset) current = target;
    });

    if (window.scrollY < 120) {
      setActive(navLinks[0] || null);
    } else if (current) {
      setActive(current.link);
    }
  }

  /* ---------- 5. Testimonial slider ---------- */
  var slider = document.querySelector("[data-slider]");
  if (slider) {
    var slides = Array.prototype.slice.call(slider.querySelectorAll(".slider__slide"));
    var dots = Array.prototype.slice.call(slider.querySelectorAll(".slider__dot"));
    var index = 0;

    var goTo = function (next) {
      if (!slides.length) return;
      index = (next + slides.length) % slides.length;
      slides.forEach(function (slide, i) {
        var active = i === index;
        slide.classList.toggle("is-active", active);
        slide.setAttribute("aria-hidden", String(!active));
      });
      dots.forEach(function (dot, i) {
        var active = i === index;
        dot.classList.toggle("is-active", active);
        dot.setAttribute("aria-selected", String(active));
      });
    };

    slides.forEach(function (slide, i) {
      slide.setAttribute("aria-hidden", String(i !== 0));
    });

    var prevBtn = slider.querySelector("[data-slider-prev]");
    var nextBtn = slider.querySelector("[data-slider-next]");
    if (prevBtn) prevBtn.addEventListener("click", function () { goTo(index - 1); });
    if (nextBtn) nextBtn.addEventListener("click", function () { goTo(index + 1); });
    dots.forEach(function (dot, i) {
      dot.addEventListener("click", function () { goTo(i); });
    });

    slider.addEventListener("keydown", function (event) {
      if (event.key === "ArrowLeft") { goTo(index - 1); }
      if (event.key === "ArrowRight") { goTo(index + 1); }
    });

    /* touch swipe */
    var startX = null;
    slider.addEventListener("touchstart", function (event) {
      startX = event.touches[0].clientX;
    }, { passive: true });
    slider.addEventListener("touchend", function (event) {
      if (startX === null) return;
      var delta = event.changedTouches[0].clientX - startX;
      if (Math.abs(delta) > 45) goTo(index + (delta < 0 ? 1 : -1));
      startX = null;
    }, { passive: true });
  }

  /* ---------- 6. Newsletter ---------- */
  var form = document.getElementById("newsletter-form");
  if (form) {
    var input = form.querySelector("#newsletter-email");
    var message = form.querySelector(".newsletter__msg");
    var pattern = /^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i;

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var value = input.value.trim();
      message.classList.remove("is-error", "is-success");

      if (!pattern.test(value)) {
        input.setAttribute("aria-invalid", "true");
        message.textContent = "لطفاً یک نشانی ایمیل معتبر وارد کنید.";
        message.classList.add("is-error");
        input.focus();
        return;
      }

      input.removeAttribute("aria-invalid");
      message.textContent = "سپاسگزاریم — شما در فهرست هستید. منتظر نامه بعدی باشید.";
      message.classList.add("is-success");
      form.reset();
    });

    input.addEventListener("input", function () {
      if (input.getAttribute("aria-invalid") === "true" && pattern.test(input.value.trim())) {
        input.removeAttribute("aria-invalid");
        message.textContent = "";
        message.classList.remove("is-error");
      }
    });
  }

  /* ---------- 7. Hero scene scroll progress ---------- */
  var heroSection = document.querySelector(".hero");

  function onScrollHero() {
    if (!heroSection || reduceMotion) return;
    var height = heroSection.offsetHeight || 1;
    var progress = Math.min(1, Math.max(0, window.scrollY / height));
    heroSection.style.setProperty("--hero-p", progress.toFixed(3));
  }

  onScrollHero();

  /* ---------- 8. Single scroll listener ---------- */
  var ticking = false;
  window.addEventListener("scroll", function () {
    if (ticking) return;
    ticking = true;
    window.requestAnimationFrame(function () {
      onScrollHeader();
      runSpy();
      onScrollHero();
      ticking = false;
    });
  }, { passive: true });

  runSpy();
})();
