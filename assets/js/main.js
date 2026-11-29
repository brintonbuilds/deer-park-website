// Deer Park–Vineland Road — light progressive enhancement. The site works without JS.
(function () {
  // Notice bar: hide expired notices; collapse the whole area if none remain.
  var today = new Date().toISOString().slice(0, 10);
  document.querySelectorAll('.notice-bar[data-expires]').forEach(function (n) { if (n.dataset.expires < today) n.remove(); });
  var area = document.querySelector('.notices');
  if (area && !area.children.length) area.remove();
  // Design preview: add ?preview=urgent | important | info to the URL to see each notice state.
  var pv = new URLSearchParams(location.search).get('preview');
  var samples = {
    urgent: ['alert', 'Urgent', 'Sample urgent alert.', 'Example of a notice that needs immediate attention.'],
    important: ['alert', 'Important', 'Sample announcement.', 'Example of an active community announcement.'],
    info: ['info', 'Notice', 'Sample reference notice.', 'Example of general information or a standing policy.']
  };
  if (pv && samples[pv] && document.querySelector('.site-header')) {
    var s = samples[pv], d = document.createElement('section');
    d.className = 'notices'; d.setAttribute('aria-label', 'Community notices');
    d.innerHTML = '<div class="notice-bar preview ' + pv + '"' + (pv === 'urgent' ? ' role="alert"' : '') + '><div class="wrap"><svg class="icon" aria-hidden="true"><use href="#i-' + s[0] + '"/></svg><span class="nb-label">' + s[1] + '</span><span class="nb-text"><strong>' + s[2] + '</strong> ' + s[3] + ' <a href="#">Details →</a></span><span class="nb-date">not a real notice</span></div></div>';
    document.querySelector('.site-header').after(d);
  }

  // Mobile navigation
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('site-nav');
  if (btn && nav) {
    var setOpen = function (open) {
      // sit the panel directly under the header, even when the alert strip is above it
      nav.style.top = document.querySelector('.site-header').getBoundingClientRect().bottom + 'px';
      nav.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', open);
      btn.querySelector('.label').textContent = open ? 'Close' : 'Menu';
      document.body.style.overflow = open ? 'hidden' : '';
    };
    btn.addEventListener('click', function () { setOpen(!nav.classList.contains('open')); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('open')) { setOpen(false); btn.focus(); } });
    window.matchMedia('(min-width:1101px)').addEventListener('change', function () { setOpen(false); });
  }

  // Category filter on the updates feed
  var filters = document.querySelectorAll('[data-filter]');
  if (filters.length) {
    var posts = document.querySelectorAll('.post[data-cat]');
    var status = document.getElementById('filter-status');
    filters.forEach(function (b) {
      b.addEventListener('click', function () {
        filters.forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
        var f = b.dataset.filter, n = 0;
        posts.forEach(function (p) {
          var show = f === 'all' || p.dataset.cat.split(' ').indexOf(f) > -1;
          p.hidden = !show; if (show) n++;
        });
        if (status) status.textContent = n + ' update' + (n === 1 ? '' : 's') + ' shown';
      });
    });
  }

  // Minutes / document search
  var q = document.getElementById('doc-search');
  if (q) {
    var years = document.querySelectorAll('details.year');
    var s = document.getElementById('search-status');
    q.addEventListener('input', function () {
      var term = q.value.trim().toLowerCase(), total = 0;
      years.forEach(function (y) {
        var rows = y.querySelectorAll('.docrow'), shown = 0;
        rows.forEach(function (r) {
          var hit = !term || r.textContent.toLowerCase().indexOf(term) > -1;
          r.hidden = !hit; if (hit) shown++;
        });
        y.hidden = shown === 0; total += shown;
        if (term && shown) y.open = true;
      });
      s.textContent = term ? total + ' document' + (total === 1 ? '' : 's') + ' found' : '';
    });
  }

  // Prototype forms: show a representative success state (no backend yet)
  document.querySelectorAll('form[data-demo]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!f.checkValidity()) { f.reportValidity(); return; }
      var ok = f.parentElement.querySelector('.form-ok');
      f.hidden = true; ok.classList.add('show'); ok.setAttribute('tabindex', '-1'); ok.focus();
    });
  });
  document.querySelectorAll('[data-reset]').forEach(function (b) {
    b.addEventListener('click', function () {
      var box = b.closest('.form-ok'); box.classList.remove('show');
      var f = box.parentElement.querySelector('form'); f.hidden = false; f.reset();
    });
  });

  // Highlight current section in the "on this page" bar
  var toc = document.querySelectorAll('.toc a[href^="#"]');
  if (toc.length && 'IntersectionObserver' in window) {
    var map = {};
    toc.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { toc.forEach(function (a) { a.classList.remove('on'); }); map[en.target.id].classList.add('on'); }
      });
    }, { rootMargin: '-30% 0px -60% 0px' });
    Object.keys(map).forEach(function (id) { var el = document.getElementById(id); if (el) io.observe(el); });
  }
})();
