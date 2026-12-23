/* MoneyFlows site: header edge, hero entrance, pinned product tour,
   mobile download dock. No dependencies.
   Everything is readable without this file; it only adds motion and the dock. */
(function () {
  var d = document, w = window;
  var mm = function (q) { return w.matchMedia ? w.matchMedia(q) : { matches: false, addEventListener: function () {} }; };
  var reduceQ = mm("(prefers-reduced-motion: reduce)");
  var reduce = reduceQ.matches;
  var hasIO = "IntersectionObserver" in w;
  var $ = function (s, r) { return (r || d).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };

  // Header: scroll-edge fade appears only once content runs under the glass.
  var nav = $("header.nav");
  var hero = $(".hero"), cta = $("#get"), dock = $("#dock");
  var dockOff = false;
  try { dockOff = sessionStorage.getItem("mf-dock") === "off"; } catch (e) {}
  var ticking = false;
  function frame() {
    ticking = false;
    if (nav) nav.classList.toggle("scrolled", w.scrollY > 8);
    if (dock && hero && cta) {
      var vh = w.innerHeight;
      var show = !dockOff && hero.getBoundingClientRect().bottom < 0 && cta.getBoundingClientRect().top > vh - 40;
      dock.classList.toggle("show", show);
    }
  }
  function onScroll() { if (!ticking) { ticking = true; w.requestAnimationFrame(frame); } }
  frame();
  w.addEventListener("scroll", onScroll, { passive: true });
  w.addEventListener("resize", onScroll, { passive: true });
  if (dock) {
    $(".dock-x", dock).addEventListener("click", function () {
      dockOff = true;
      try { sessionStorage.setItem("mf-dock", "off"); } catch (e) {}
      dock.classList.remove("show");
    });
  }

  function turnOn(shot) { if (shot) shot.classList.add("on"); }

  // Hero: copy first, then the device.
  if (hero) {
    w.requestAnimationFrame(function () {
      hero.classList.add("in");
      var hs = $(".hero-shot");
      if (reduce) { turnOn(hs); return; }
      w.setTimeout(function () { turnOn(hs); }, 330);
    });
  }

  // Reveal on scroll.
  var reveals = $$(".reveal, .cta-band");
  if (!hasIO || reduce) {
    reveals.forEach(function (t) { t.classList.add("in"); });
  } else {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { threshold: 0.15, rootMargin: "0px 0px -5% 0px" });
    reveals.forEach(function (t) { io.observe(t); });
  }

  // Product tour. Wide screens: one pinned phone, the chapter crossing mid-viewport picks its screen.
  // Narrow screens: a stacked sequence, each screen animates once when it scrolls in.
  var chaps = $$(".chap"), shots = $$(".device .shot");
  var wideQ = mm("(min-width: 900px)");
  var current = -1;
  function activate(i) {
    if (i === current) return;
    current = i;
    chaps.forEach(function (c, k) { c.classList.toggle("on", k === i); });
    shots.forEach(function (s, k) {
      var on = k === i;
      s.classList.toggle("before", k < i);
      if (on) { turnOn(s); } else { s.classList.remove("on"); }
      if (on) { s.removeAttribute("aria-hidden"); } else { s.setAttribute("aria-hidden", "true"); }
    });
  }
  function setMode() {
    if (wideQ.matches) {
      var c = current; current = -1; activate(c < 0 ? 0 : c);
    } else {
      current = -1;
      chaps.forEach(function (c) { c.classList.remove("on"); });
      shots.forEach(function (s) { s.removeAttribute("aria-hidden"); s.classList.remove("before"); });
    }
  }
  if (shots.length) {
    if (!hasIO) {
      shots.forEach(turnOn);
    } else {
      var chapIO = new IntersectionObserver(function (es) {
        if (!wideQ.matches) return;
        es.forEach(function (e) { if (e.isIntersecting) activate(Number(e.target.getAttribute("data-i"))); });
      }, { rootMargin: "-45% 0px -45% 0px" });
      chaps.forEach(function (c) { chapIO.observe(c); });
      var shotIO = new IntersectionObserver(function (es) {
        if (wideQ.matches) return;
        es.forEach(function (e) { if (e.isIntersecting) turnOn(e.target); });
      }, { threshold: 0.3 });
      shots.forEach(function (s) { shotIO.observe(s); });
      setMode();
      if (wideQ.addEventListener) wideQ.addEventListener("change", setMode);
    }
  }
})();
