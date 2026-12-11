(function () {
  "use strict";
  document.documentElement.classList.add("js");
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---------- image fallback: local file -> Unsplash download URL -> styled placeholder ---------- */
  document.addEventListener("error", function (ev) {
    var im = ev.target;
    if (!im || im.tagName !== "IMG" || !im.classList.contains("ph")) return;
    var fb = im.getAttribute("data-fallback");
    if (fb && !im.dataset.tried) {
      im.dataset.tried = "1";
      im.removeAttribute("srcset");
      im.removeAttribute("sizes");
      im.src = fb;
      return;
    }
    var d = document.createElement("div");
    d.className = im.className.replace("ph", "ph-fallback");
    d.setAttribute("role", "img"); d.setAttribute("aria-label", im.alt || "");
    im.replaceWith(d);
  }, true);

  /* ---------- back to top ---------- */
  var up = $(".fab-up");
  function onScroll() {
    var y = window.scrollY || 0;
    if (up) up.classList.toggle("show", y > 600);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  if (up) up.addEventListener("click", function () { window.scrollTo({ top: 0, behavior: "smooth" }); });

  /* ---------- reveal on scroll + counters ---------- */
  function count(el) {
    var end = parseInt(el.getAttribute("data-count"), 10), t0 = null;
    if (isNaN(end)) { el.textContent = end; return; }
    function step(t) { if (!t0) t0 = t; var p = Math.min((t - t0) / 1200, 1); el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(step); }
    requestAnimationFrame(step);
  }
  var items = $$(".reveal");
  function revealElement(n) {
    if (!n || n.classList.contains("in")) return;
    n.classList.add("in");
    $$("[data-count]", n).forEach(count);
  }
  function revealInViewport() {
    var viewportBottom = window.innerHeight - 40;
    items.forEach(function (n) {
      var rect = n.getBoundingClientRect();
      if (rect.top < viewportBottom) revealElement(n);
    });
  }
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { revealElement(e.target); io.unobserve(e.target); }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    items.forEach(function (n) { io.observe(n); });
  } else {
    items.forEach(function (n) { n.classList.add("in"); $$("[data-count]", n).forEach(count); });
  }
  revealInViewport();
  var revealFrame = null;
  function scheduleReveal() {
    if (revealFrame) return;
    revealFrame = requestAnimationFrame(function () {
      revealInViewport();
      revealFrame = null;
    });
  }
  window.addEventListener("scroll", scheduleReveal, { passive: true });
  window.addEventListener("resize", scheduleReveal);

  /* ---------- trending rail arrows ---------- */
  var rail = $(".rail");
  if (rail) {
    var step = function () { return Math.max(rail.clientWidth * 0.7, 280); };
    var prev = $(".rail-prev"), next = $(".rail-next");
    if (prev) prev.addEventListener("click", function () { rail.scrollBy({ left: -step(), behavior: "smooth" }); });
    if (next) next.addEventListener("click", function () { rail.scrollBy({ left: step(), behavior: "smooth" }); });
  }

  /* ---------- home region tabs autoplay ---------- */
  var regionSection = $("#regions");
  if (regionSection) {
    var regionTabs = $$(".story-tab[data-bs-toggle='pill']", regionSection);
    if (regionTabs.length > 1) {
      var REGION_AUTOPLAY_DELAY = 5000;
      var regionTimer = null;
      function isRegionAutoplayPaused() {
        return document.hidden || regionTabs.some(function (tab) {
          return tab.matches(":hover, :focus-visible");
        });
      }
      function pauseRegionAutoplay() {
        window.clearTimeout(regionTimer);
        regionTimer = null;
      }
      function scheduleNextRegion() {
        pauseRegionAutoplay();
        if (isRegionAutoplayPaused()) return;
        regionTimer = window.setTimeout(function () {
          var bounds = regionSection.getBoundingClientRect();
          var isVisible = bounds.bottom > 0 && bounds.top < window.innerHeight;
          if (!isVisible) {
            scheduleNextRegion();
            return;
          }
          var activeIndex = regionTabs.findIndex(function (tab) { return tab.classList.contains("active"); });
          var nextTab = regionTabs[(activeIndex + 1) % regionTabs.length];
          window.bootstrap.Tab.getOrCreateInstance(nextTab).show();
        }, REGION_AUTOPLAY_DELAY);
      }
      regionTabs.forEach(function (tab) {
        tab.addEventListener("mouseenter", pauseRegionAutoplay);
        tab.addEventListener("mouseleave", scheduleNextRegion);
        tab.addEventListener("focusin", function () {
          if (tab.matches(":focus-visible")) pauseRegionAutoplay();
        });
        tab.addEventListener("focusout", function () { window.setTimeout(scheduleNextRegion, 0); });
        tab.addEventListener("shown.bs.tab", scheduleNextRegion);
      });
      document.addEventListener("visibilitychange", function () {
        if (document.hidden) pauseRegionAutoplay();
        else scheduleNextRegion();
      });
      scheduleNextRegion();
    }
  }

  /* ---------- destination region filter ---------- */
  $$(".chip-filter[data-filter]").forEach(function (b) {
    b.addEventListener("click", function () {
      $$(".chip-filter[data-filter]").forEach(function (x) { x.classList.toggle("active", x === b); });
      var f = b.getAttribute("data-filter");
      $$(".dest-item").forEach(function (c) { c.classList.toggle("is-hidden", f !== "All" && c.getAttribute("data-region") !== f); });
    });
  });

  /* ---------- tours filtering (desktop sidebar + mobile drawer stay in sync) ---------- */
  var grid = $("#tourGrid");
  if (grid) {
    var PAGE = 6, shown = PAGE, days = "all";
    var cards = $$(".tour-item", grid), more = $("#loadMore"), empty = $("#tourEmpty"), counter = $("#tourCount");
    var param = new URLSearchParams(location.search).get("days");
    if (param) days = param;
    function selected(group) {
      var set = {};
      $$('input[data-group="' + group + '"]:checked').forEach(function (i) { set[i.value] = 1; });
      return Object.keys(set);
    }
    function apply(resetPage) {
      if (resetPage) shown = PAGE;
      var ds = selected("dest"), ts = selected("theme"), n = 0, total = 0;
      cards.forEach(function (c) {
        var ok = (days === "all" || c.dataset.days === String(days)) &&
          (!ds.length || ds.some(function (d) { return c.dataset.dests.split("|").indexOf(d) > -1; })) &&
          (!ts.length || ts.some(function (t) { return c.dataset.themes.split("|").indexOf(t) > -1; }));
        if (ok) total++;
        var vis = ok && n < shown; if (ok) n++;
        c.classList.toggle("is-hidden", !vis);
      });
      empty.hidden = total > 0;
      more.parentNode.hidden = total <= shown;
      counter.textContent = "(" + total + ")";
      $$(".chip-filter[data-days]").forEach(function (b) { b.classList.toggle("active", b.dataset.days === String(days)); });
    }
    $$(".chip-filter[data-days]").forEach(function (b) { b.addEventListener("click", function () { days = b.dataset.days; apply(true); }); });
    $$('input[data-group]').forEach(function (i) {
      i.addEventListener("change", function () {
        $$('input[data-group="' + i.dataset.group + '"][value="' + i.value + '"]').forEach(function (o) { o.checked = i.checked; });
        apply(true);
      });
    });
    $$(".js-reset").forEach(function (b) { b.addEventListener("click", function () { days = "all"; $$("input[data-group]").forEach(function (i) { i.checked = false; }); apply(true); }); });
    more.addEventListener("click", function () { shown += PAGE; apply(false); });
    apply(true);
  }

  /* ---------- gallery filter + lightbox ---------- */
  var gg = $("#galGrid");
  if (gg) {
    var tiles = $$(".g-item", gg), cur = 0, lb = $("#lightbox");
    $$("#galFilters .chip-filter").forEach(function (b) {
      b.addEventListener("click", function () {
        $$("#galFilters .chip-filter").forEach(function (x) { x.classList.toggle("active", x === b); });
        var c = b.dataset.cat;
        tiles.forEach(function (t) { t.classList.toggle("is-hidden", c !== "all" && t.dataset.cat !== c); });
      });
    });
    var vis = function () { return tiles.filter(function (t) { return !t.classList.contains("is-hidden"); }); };
    function show(i) {
      var v = vis(); if (!v.length) return; cur = (i + v.length) % v.length;
      var im = $("img", v[cur]), cap = $("b", v[cur]), pl = $("small", v[cur]);
      var big = (im.getAttribute("data-fallback") && im.src) ? im.src : im.src;
      $("img", lb).src = big; $("img", lb).alt = im.alt;
      $("figcaption", lb).textContent = (cap ? cap.textContent : "") + (pl ? " · " + pl.textContent.trim() : "");
    }
    function open(t) { lb.hidden = false; document.body.style.overflow = "hidden"; show(vis().indexOf(t)); }
    function close() { lb.hidden = true; document.body.style.overflow = ""; }
    tiles.forEach(function (t) {
      t.addEventListener("click", function () { open(t); });
      t.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); open(t); } });
    });
    $(".lb-close", lb).addEventListener("click", close);
    $(".lb-prev", lb).addEventListener("click", function () { show(cur - 1); });
    $(".lb-next", lb).addEventListener("click", function () { show(cur + 1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) close(); });
    document.addEventListener("keydown", function (e) {
      if (lb.hidden) return;
      if (e.key === "Escape") close(); if (e.key === "ArrowLeft") show(cur - 1); if (e.key === "ArrowRight") show(cur + 1);
    });
  }

  /* ---------- quote forms (mini + full) ---------- */
  var cfg = window.SATH_CONFIG || {};
  function collect(form) {
    var data = [], seen = {};
    $$("input,select,textarea", form).forEach(function (el) {
      if (!el.name) return;
      if ((el.type === "checkbox" || el.type === "radio") && !el.checked) return;
      var v = (el.value || "").trim(); if (!v) return;
      if (seen[el.name] !== undefined) data[seen[el.name]][1] += ", " + v; else { seen[el.name] = data.length; data.push([el.name, v]); }
    });
    return data;
  }
  function text(data) { return data.map(function (d) { return d[0] + ": " + d[1]; }).join("\n"); }
  function validate(form) {
    var ok = true;
    $$("[required]", form).forEach(function (el) {
      var bad = !el.value.trim() || (el.type === "email" && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(el.value));
      el.classList.toggle("is-invalid", bad); if (bad) ok = false;
    });
    return ok;
  }
  $$(".js-quote").forEach(function (form) {
    var status = $(".form-status", form);
    function say(msg, ok) { status.textContent = msg; status.className = "form-status " + (ok ? "ok" : "err"); }
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!validate(form)) { say("Please complete the highlighted fields.", false); var f = $(".is-invalid", form); if (f) f.focus(); return; }
      var data = collect(form), body = "New quote request from the SATH Tours website\n\n" + text(data);
      var subject = "Quote request: " + (data.filter(function (d) { return d[0] === "Name"; })[0] || ["", "Website visitor"])[1];
      if (cfg.formEndpoint) {
        var fd = new FormData(); data.forEach(function (d) { fd.append(d[0], d[1]); }); fd.append("_subject", subject);
        fetch(cfg.formEndpoint, { method: "POST", body: fd, headers: { Accept: "application/json" } })
          .then(function (r) { if (!r.ok) throw 0; say("Thank you! Your enquiry has been sent. We will reply shortly.", true); form.reset(); })
          .catch(function () { say("Sorry, that did not send. Please WhatsApp us on +94 76 882 8699.", false); });
        return;
      }
      location.href = "mailto:" + cfg.quoteEmail + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
      say("Thank you! Your email app should open with your details. If it does not, use the WhatsApp button.", true);
    });
    $$("input,select,textarea", form).forEach(function (el) { el.addEventListener("input", function () { el.classList.remove("is-invalid"); }); });
    var wa = $(".js-wa", form);
    if (wa) wa.addEventListener("click", function () {
      var data = collect(form);
      window.open("https://wa.me/" + cfg.whatsapp + "?text=" + encodeURIComponent("Hello SATH Tours, I'd like a quote.\n\n" + text(data)), "_blank", "noopener");
    });
  });
})();
