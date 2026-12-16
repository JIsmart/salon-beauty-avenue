// Salon Beauty Avenue - small enhancements. The page works fully without JS.
(function () {
  // Hours in salon time (America/New_York). [openHour, closeHour] in 24h, null = closed.
  // Keep in sync with the Hours table in index.html.
  var HOURS = {
    0: null,     // Sunday
    1: [9, 15],  // Monday
    2: [9, 15],  // Tuesday
    3: null,     // Wednesday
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

  // Service category tabs (ARIA tabs pattern with arrow-key support)
  var tabs = Array.prototype.slice.call(document.querySelectorAll('.tabs [role="tab"]'));
  function select(tab, focus) {
    tabs.forEach(function (t) {
      var on = t === tab;
      t.setAttribute("aria-selected", on ? "true" : "false");
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
    });
    if (focus) tab.focus();
  }
  tabs.forEach(function (tab, i) {
    tab.addEventListener("click", function () { select(tab, false); });
    tab.addEventListener("keydown", function (e) {
      var j = null;
      if (e.key === "ArrowRight") j = (i + 1) % tabs.length;
      if (e.key === "ArrowLeft") j = (i - 1 + tabs.length) % tabs.length;
      if (e.key === "Home") j = 0;
      if (e.key === "End") j = tabs.length - 1;
      if (j !== null) { e.preventDefault(); select(tabs[j], true); }
    });
  });
  if (tabs.length) select(tabs[0], false);

  var y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();
})();
