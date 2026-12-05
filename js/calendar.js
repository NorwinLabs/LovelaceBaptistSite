/* Events calendar: renders data/events.json as a month view plus an upcoming list.
   One-off events:  { "title", "date": "YYYY-MM-DD", "end"?, "time"?, "location"?, "description"? }
   Weekly events:   { "title", "repeat": "weekly", "day": "Sunday", "time"?, "start"?, "until"?, "skip"?: [dates] } */
(function () {
  var root = document.getElementById('calendar');
  if (!root) return;

  var DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  var MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  var events = [];
  var today = new Date(); today.setHours(0, 0, 0, 0);
  var view = new Date(today.getFullYear(), today.getMonth(), 1);
  var selected = null;

  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function key(d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }
  function parseDate(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || '').trim());
    return m ? new Date(+m[1], +m[2] - 1, +m[3]) : null;
  }
  function minutes(t) {
    var m = /(\d{1,2})(?::(\d{2}))?\s*([ap])?/i.exec(t || '');
    if (!m) return 0;
    var h = +m[1] % 12;
    if (m[3] && m[3].toLowerCase() === 'p') h += 12;
    return h * 60 + (+m[2] || 0);
  }
  function addDays(d, n) { var x = new Date(d); x.setDate(x.getDate() + n); return x; }
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }

  // All occurrences between two dates (inclusive), sorted by date then time.
  function between(from, to) {
    var out = [];
    events.forEach(function (ev) {
      if (!ev || !ev.title) return;
      if (String(ev.repeat).toLowerCase() === 'weekly') {
        var dow = DAYS.map(function (d) { return d.toLowerCase(); }).indexOf(String(ev.day || '').toLowerCase());
        if (dow < 0) return;
        var start = parseDate(ev.start), until = parseDate(ev.until), skip = ev.skip || [];
        for (var d = addDays(from, (dow - from.getDay() + 7) % 7); d <= to; d = addDays(d, 7)) {
          if ((start && d < start) || (until && d > until) || skip.indexOf(key(d)) >= 0) continue;
          out.push({ date: d, ev: ev, weekly: true });
        }
      } else {
        var s = parseDate(ev.date);
        if (!s) return;
        var e = parseDate(ev.end) || s;
        for (var x = new Date(s); x <= e; x = addDays(x, 1)) {
          if (x >= from && x <= to) out.push({ date: new Date(x), ev: ev, weekly: false });
        }
      }
    });
    return out.sort(function (a, b) { return a.date - b.date || minutes(a.ev.time) - minutes(b.ev.time); });
  }

  function eventItem(o) {
    var li = el('li', 'ev' + (o.weekly ? '' : ' special'));
    var dateBox = el('div', 'ev-date');
    dateBox.appendChild(el('small', '', MONTHS[o.date.getMonth()].slice(0, 3)));
    dateBox.appendChild(el('b', '', o.date.getDate()));
    li.appendChild(dateBox);
    var body = el('div');
    body.appendChild(el('h4', '', o.ev.title));
    var meta = [DAYS[o.date.getDay()], o.ev.time, o.ev.location].filter(Boolean).join(' · ');
    body.appendChild(el('div', 'ev-meta', meta));
    if (o.ev.description) body.appendChild(el('p', '', o.ev.description));
    li.appendChild(body);
    return li;
  }

  var title, grid, sideTitle, sideList, sideReset, weeklyList;

  function build() {
    root.innerHTML = '';
    var cal = el('div', 'cal');
    var head = el('div', 'cal-head');
    title = el('h2', 'cal-title');
    title.setAttribute('aria-live', 'polite');
    var nav = el('div', 'cal-nav');
    var prev = el('button', 'cal-btn', '‹'); prev.setAttribute('aria-label', 'Previous month');
    var todayBtn = el('button', 'cal-today', 'Today');
    var next = el('button', 'cal-btn', '›'); next.setAttribute('aria-label', 'Next month');
    prev.onclick = function () { view = new Date(view.getFullYear(), view.getMonth() - 1, 1); drawMonth(); };
    next.onclick = function () { view = new Date(view.getFullYear(), view.getMonth() + 1, 1); drawMonth(); };
    todayBtn.onclick = function () { view = new Date(today.getFullYear(), today.getMonth(), 1); selected = null; drawMonth(); drawSide(); };
    nav.appendChild(prev); nav.appendChild(todayBtn); nav.appendChild(next);
    head.appendChild(title); head.appendChild(nav);
    cal.appendChild(head);
    var dow = el('div', 'cal-grid cal-dows');
    DAYS.forEach(function (d) { dow.appendChild(el('div', 'cal-dow', d.slice(0, 3))); });
    cal.appendChild(dow);
    grid = el('div', 'cal-grid');
    cal.appendChild(grid);
    var legend = el('div', 'cal-legend');
    legend.innerHTML = '<span><i class="dot"></i>Weekly gathering</span><span><i class="dot special"></i>Special event</span>';
    cal.appendChild(legend);

    var side = el('div', 'cal-side');
    var card = el('div', 'side-card');
    var sh = el('div', 'side-head');
    sideTitle = el('h3', '');
    sideReset = el('button', 'side-reset', 'Show upcoming');
    sideReset.onclick = function () { selected = null; drawMonth(); drawSide(); };
    sh.appendChild(sideTitle); sh.appendChild(sideReset);
    card.appendChild(sh);
    sideList = el('ul', 'ev-list');
    card.appendChild(sideList);
    side.appendChild(card);

    var wk = el('div', 'side-card');
    wk.appendChild(el('h3', '', 'Every Week'));
    weeklyList = el('ul', 'weekly-list');
    wk.appendChild(weeklyList);
    side.appendChild(wk);

    root.appendChild(cal);
    root.appendChild(side);
  }

  function drawMonth() {
    title.textContent = MONTHS[view.getMonth()] + ' ' + view.getFullYear();
    grid.innerHTML = '';
    var start = addDays(view, -view.getDay());
    var last = new Date(view.getFullYear(), view.getMonth() + 1, 0);
    var end = addDays(last, 6 - last.getDay());
    var occ = between(start, end);
    for (var d = new Date(start); d <= end; d = addDays(d, 1)) {
      (function (day) {
        var k = key(day);
        var todays = occ.filter(function (o) { return key(o.date) === k; });
        var cell = el('button', 'cal-day');
        if (day.getMonth() !== view.getMonth()) cell.classList.add('out');
        if (+day === +today) cell.classList.add('today');
        if (selected && +day === +selected) cell.classList.add('sel');
        if (todays.length) cell.classList.add('has');
        cell.setAttribute('aria-label', DAYS[day.getDay()] + ', ' + MONTHS[day.getMonth()] + ' ' + day.getDate() +
          (todays.length ? ', ' + todays.length + ' event' + (todays.length > 1 ? 's' : '') : ''));
        cell.appendChild(el('span', 'num', day.getDate()));
        var dots = el('span', 'dots');
        todays.forEach(function (o, i) {
          if (i < 3) {
            var chip = el('span', 'chip' + (o.weekly ? '' : ' special'), o.ev.title);
            cell.appendChild(chip);
          }
          if (i < 4) dots.appendChild(el('i', 'dot' + (o.weekly ? '' : ' special')));
        });
        if (todays.length > 3) cell.appendChild(el('span', 'more', '+' + (todays.length - 3) + ' more'));
        cell.appendChild(dots);
        cell.onclick = function () {
          selected = day;
          drawMonth();
          drawSide();
          if (window.innerWidth < 960) sideTitle.scrollIntoView({ behavior: 'smooth', block: 'start' });
        };
        grid.appendChild(cell);
      })(new Date(d));
    }
  }

  function drawSide() {
    sideList.innerHTML = '';
    var items;
    if (selected) {
      sideTitle.textContent = DAYS[selected.getDay()] + ', ' + MONTHS[selected.getMonth()] + ' ' + selected.getDate();
      sideReset.hidden = false;
      items = between(selected, selected);
      if (!items.length) sideList.appendChild(el('li', 'ev-empty', 'Nothing scheduled this day.'));
    } else {
      sideTitle.textContent = 'Upcoming Events';
      sideReset.hidden = true;
      items = between(today, addDays(today, 365)).filter(function (o) { return !o.weekly; }).slice(0, 6);
      if (!items.length) {
        var li = el('li', 'ev-empty', 'No special events are scheduled right now. Check back soon, or follow us on Facebook for announcements.');
        sideList.appendChild(li);
      }
    }
    items.forEach(function (o) { sideList.appendChild(eventItem(o)); });
  }

  function drawWeekly() {
    weeklyList.innerHTML = '';
    var weekly = events.filter(function (e) { return e && String(e.repeat).toLowerCase() === 'weekly'; });
    weekly.sort(function (a, b) {
      var da = DAYS.map(function (d) { return d.toLowerCase(); }).indexOf(String(a.day).toLowerCase());
      var db = DAYS.map(function (d) { return d.toLowerCase(); }).indexOf(String(b.day).toLowerCase());
      return da - db || minutes(a.time) - minutes(b.time);
    });
    weekly.forEach(function (e) {
      var li = el('li');
      li.appendChild(el('span', 'wk-day', String(e.day).slice(0, 3)));
      li.appendChild(el('span', 'wk-title', e.title));
      li.appendChild(el('span', 'wk-time', e.time || ''));
      weeklyList.appendChild(li);
    });
    weeklyList.parentNode.hidden = !weekly.length;
  }

  fetch('data/events.json', { cache: 'no-cache' })
    .then(function (r) { return r.json(); })
    .then(function (data) {
      events = Array.isArray(data) ? data : (data.events || []);
      build(); drawMonth(); drawSide(); drawWeekly();
    })
    .catch(function () {
      root.innerHTML = '';
      root.appendChild(el('p', 'ev-empty', 'The calendar could not be loaded right now. Please call the church office for event details.'));
    });
})();
