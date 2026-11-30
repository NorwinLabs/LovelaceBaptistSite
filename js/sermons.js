/* Sermons page: renders data/sermons.json (built from the church's YouTube feed). */
(function () {
  var root = document.getElementById('sermons');
  if (!root) return;

  var PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z" fill="currentColor"/></svg>';

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text) e.textContent = text;
    return e;
  }
  function fmtDate(iso) {
    var d = new Date(iso);
    return isNaN(d) ? '' : d.toLocaleDateString('en-US', { month: 'long', day: 'numeric', year: 'numeric' });
  }
  function thumb(id, size) { return 'https://i.ytimg.com/vi/' + id + '/' + size + '.jpg'; }

  function empty(data) {
    root.innerHTML = '';
    var box = el('div', 'empty-state');
    box.appendChild(el('span', 'eyebrow', 'Sermons'));
    box.appendChild(el('h2', '', data && data.configured ? 'Watch on YouTube' : 'Sermons are coming soon'));
    box.appendChild(el('p', 'lead', data && data.configured
      ? 'Our latest messages are on our YouTube channel.'
      : 'We’re getting our sermon videos ready. In the meantime, join us in person on Sunday or follow along on Facebook.'));
    var row = el('div', 'btn-row');
    row.style.justifyContent = 'center';
    row.style.marginTop = '26px';
    if (data && data.channelUrl) {
      var yt = el('a', 'btn btn-primary', 'Visit our YouTube channel');
      yt.href = data.channelUrl;
      row.appendChild(yt);
    } else {
      var fb = el('a', 'btn btn-primary', 'Follow on Facebook');
      fb.href = root.getAttribute('data-facebook');
      row.appendChild(fb);
      var v = el('a', 'btn btn-outline', 'Plan a Visit');
      v.href = 'visit.html';
      row.appendChild(v);
    }
    box.appendChild(row);
    root.appendChild(box);
  }

  function render(data) {
    var videos = (data.videos || []).filter(function (v) { return /^[\w-]{11}$/.test(v.id); });
    if (!videos.length) return empty(data);
    root.innerHTML = '';

    // Featured (latest) sermon
    var feat = el('div', 'featured reveal in');
    var player = el('div', 'player');
    var info = el('div', 'featured-info');
    feat.appendChild(player);
    feat.appendChild(info);
    root.appendChild(feat);

    function show(v, play) {
      player.innerHTML = '';
      if (play) {
        var f = document.createElement('iframe');
        f.src = 'https://www.youtube-nocookie.com/embed/' + v.id + '?autoplay=1&rel=0';
        f.title = v.title;
        f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
        f.allowFullscreen = true;
        player.appendChild(f);
      } else {
        var img = el('img');
        img.src = thumb(v.id, 'sddefault');
        img.onerror = function () { img.onerror = null; img.src = thumb(v.id, 'hqdefault'); };
        img.alt = '';
        var b = el('button', 'play');
        b.setAttribute('aria-label', 'Play ' + v.title);
        b.innerHTML = '<span class="play-badge">' + PLAY + '</span>';
        b.onclick = function () { show(v, true); };
        player.appendChild(img);
        player.appendChild(b);
      }
      info.innerHTML = '';
      info.appendChild(el('span', 'eyebrow', v === videos[0] ? 'Latest Message' : 'Now Showing'));
      info.appendChild(el('h2', '', v.title));
      info.appendChild(el('p', 'sermon-date', fmtDate(v.published)));
      if (v.description) {
        var desc = v.description.length > 220 ? v.description.slice(0, 220).replace(/\s+\S*$/, '') + '…' : v.description;
        info.appendChild(el('p', 'muted', desc));
      }
      var row = el('div', 'btn-row');
      var w = el('a', 'btn btn-outline', 'Watch on YouTube');
      w.href = 'https://www.youtube.com/watch?v=' + v.id;
      w.target = '_blank';
      w.rel = 'noopener';
      row.appendChild(w);
      info.appendChild(row);
    }
    show(videos[0], false);

    // Recent sermons grid
    if (videos.length > 1) {
      var head = el('div', 'section-head');
      head.style.margin = '90px 0 40px';
      head.appendChild(el('span', 'eyebrow', 'Recent Messages'));
      head.appendChild(el('h2', '', 'Catch up on recent sermons'));
      root.appendChild(head);
      var grid = el('div', 'sermon-grid');
      videos.slice(1, 10).forEach(function (v) {
        var card = el('button', 'sermon');
        var t = el('div', 'thumb');
        var img = el('img');
        img.src = thumb(v.id, 'hqdefault');
        img.alt = '';
        img.loading = 'lazy';
        t.appendChild(img);
        var badge = el('span', 'play-badge sm');
        badge.innerHTML = PLAY;
        t.appendChild(badge);
        var body = el('div', 'sermon-body');
        body.appendChild(el('h3', '', v.title));
        body.appendChild(el('p', 'sermon-date', fmtDate(v.published)));
        card.appendChild(t);
        card.appendChild(body);
        card.onclick = function () {
          show(v, true);
          feat.scrollIntoView({ behavior: 'smooth', block: 'center' });
        };
        grid.appendChild(card);
      });
      root.appendChild(grid);
    }
    if (data.channelUrl) {
      var more = el('div', 'btn-row');
      more.style.cssText = 'justify-content:center;margin-top:50px';
      var a = el('a', 'btn btn-primary', 'See all sermons on YouTube');
      a.href = data.channelUrl;
      a.target = '_blank';
      a.rel = 'noopener';
      more.appendChild(a);
      root.appendChild(more);
    }
  }

  fetch('data/sermons.json', { cache: 'no-cache' })
    .then(function (r) { return r.json(); })
    .then(render)
    .catch(function () { empty(null); });
})();
