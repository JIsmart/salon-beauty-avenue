// Salon Beauty Avenue - small enhancements. The page works fully without JS.
(function () {
  // Hours in salon time (America/New_York). [openHour, closeHour] in 24h, null = closed.
  // Keep in sync with the Hours table in index.html.
  var HOURS = {
    0: null,     // Sunday
    1: [9, 15],  // Monday
    2: [9, 15],  // Tuesday
    3: [9, 15],  // Wednesday
    4: [9, 15],  // Thursday
    5: [9, 15],  // Friday
    6: [9, 17]   // Saturday
  };
  var DAY_NAMES = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];

  function salonNow() {
    var parts = new Intl.DateTimeFormat("en-US", {
      timeZone: "America/New_York", weekday: "short", hour: "numeric", minute: "numeric", hour12: false
    }).formatToParts(new Date());
    var map = {};
    parts.forEach(function (p) { map[p.type] = p.value; });
    var day = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"].indexOf(map.weekday);
    var hour = parseInt(map.hour, 10) % 24;
    return { day: day, mins: hour * 60 + parseInt(map.minute, 10) };
  }

  function fmt(h) {
    var suffix = h >= 12 ? "PM" : "AM";
    var h12 = h % 12 === 0 ? 12 : h % 12;
    return h12 + ":00 " + suffix;
  }

  function nextOpening(day, mins) {
    for (var i = 0; i < 8; i++) {
      var d = (day + i) % 7;
      var h = HOURS[d];
      if (!h) continue;
      if (i === 0 && mins >= h[0] * 60) continue;
      var when = i === 0 ? "today" : i === 1 ? "tomorrow" : DAY_NAMES[d];
      return when + " at " + fmt(h[0]);
    }
    return null;
  }

  try {
    var now = salonNow();
    var today = HOURS[now.day];
    var el = document.getElementById("open-status");
    var isOpen = today && now.mins >= today[0] * 60 && now.mins < today[1] * 60;
    if (el) {
      if (isOpen) {
        el.innerHTML = '<span class="dot open" aria-hidden="true"></span>Open now until ' + fmt(today[1]);
      } else {
        var next = nextOpening(now.day, now.mins);
        el.innerHTML = '<span class="dot closed" aria-hidden="true"></span>Closed now' + (next ? " &middot; opens " + next : "");
      }
    }
    var row = document.querySelector('.hours tr[data-day="' + now.day + '"]');
    if (row) row.classList.add("today");
  } catch (e) { /* status line is optional */ }

  // Highlight the category chip for the section on screen
  var chips = Array.prototype.slice.call(document.querySelectorAll(".tabs a"));
  if ("IntersectionObserver" in window && chips.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        chips.forEach(function (c) { c.classList.toggle("active", c.getAttribute("href") === "#" + e.target.id); });
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    chips.forEach(function (c) { var t = document.querySelector(c.getAttribute("href")); if (t) io.observe(t); });
  }

  // Service photo carousels: dots follow the scroll position, arrows step one photo (wrapping)
  Array.prototype.forEach.call(document.querySelectorAll(".svc-media"), function (m) {
    var track = m.querySelector(".slides");
    var dots = m.querySelectorAll(".dots i");
    if (!track || dots.length < 2) return;
    function idx() { return Math.round(track.scrollLeft / track.clientWidth); }
    function paint() { var k = idx(); Array.prototype.forEach.call(dots, function (d, n) { d.classList.toggle("on", n === k); }); }
    function go(step) {
      var n = dots.length, k = (idx() + step + n) % n;
      var smooth = !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      track.scrollTo({ left: k * track.clientWidth, behavior: smooth ? "smooth" : "auto" });
    }
    track.addEventListener("scroll", function () { window.requestAnimationFrame(paint); }, { passive: true });
    m.querySelector(".prev").addEventListener("click", function () { go(-1); });
    m.querySelector(".next").addEventListener("click", function () { go(1); });
    track.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") { e.preventDefault(); go(1); }
      if (e.key === "ArrowLeft") { e.preventDefault(); go(-1); }
    });
    paint();
  });

  var y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();
})();
