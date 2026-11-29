/* Physics Atlas — navigation, search, KaTeX */
(function () {
  'use strict';
  var VIEWS = ['top', 'branches', 'deep', 'sims', 'links', 'quiz', 'glossary', 'books'];
  var current = 'top';

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $all(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  function showView(name, scroll) {
    if (VIEWS.indexOf(name) < 0) name = 'top';
    current = name;
    $all('.view').forEach(function (v) { v.classList.toggle('on', v.id === 'view-' + name); });
    $all('.tab').forEach(function (t) { t.classList.toggle('on', t.getAttribute('data-view') === name); });
    $all('.side-link[data-view]').forEach(function (a) { a.classList.toggle('cur', a.getAttribute('data-view') === name); });
    if (scroll !== false) window.scrollTo({ top: 0, behavior: 'auto' });
    if (name === 'sims' && window.__atlasSims) window.__atlasSims.resumeAll();
  }

  function scrollToId(id) {
    var el = document.getElementById(id);
    if (!el) return;
    var y = el.getBoundingClientRect().top + window.pageYOffset - 76;
    window.scrollTo({ top: y, behavior: 'instant' });
    /* correct after KaTeX/font layout settles */
    setTimeout(function () {
      var e2 = document.getElementById(id);
      if (!e2) return;
      var y2 = e2.getBoundingClientRect().top + window.pageYOffset - 76;
      if (Math.abs(y2 - window.pageYOffset) > 4) window.scrollTo({ top: y2, behavior: 'instant' });
    }, 420);
  }

  function route(hash) {
    hash = (hash || '').replace(/^#/, '');
    if (!hash) { showView('top'); return; }
    if (/^b\d\d(n\d\d)?$/.test(hash)) {
      showView('branches', false);
      scrollToId(hash);
      return;
    }
    if (/^deep-b\d\d$/.test(hash)) {
      showView('branches', false);
      scrollToId(hash);
      return;
    }
    if (hash.indexOf('sim-') === 0) {
      showView('sims', false);
      scrollToId(hash);
      return;
    }
    if (VIEWS.indexOf(hash) >= 0) { showView(hash); return; }
    showView('top');
  }

  document.addEventListener('click', function (e) {
    var tab = e.target.closest('.tab');
    if (tab) {
      var v = tab.getAttribute('data-view');
      history.replaceState(null, '', '#' + v);
      showView(v);
      return;
    }
    var goto = e.target.closest('[data-goto]');
    if (goto) {
      e.preventDefault();
      var id = goto.getAttribute('data-goto');
      history.replaceState(null, '', '#' + id);
      showView('branches', false);
      setTimeout(function () { scrollToId(id); }, 100);
      return;
    }
    var sv = e.target.closest('[data-view]');
    if (sv && sv.classList.contains('side-link')) {
      e.preventDefault();
      var name = sv.getAttribute('data-view');
      history.replaceState(null, '', '#' + name);
      showView(name);
      return;
    }
    var simtag = e.target.closest('[data-sim]');
    if (simtag) {
      var sid = simtag.getAttribute('data-sim');
      history.replaceState(null, '', '#sim-' + sid);
      showView('sims', false);
      scrollToId('sim-' + sid);
    }
  });

  /* search */
  var search = $('#search');
  var status = $('#searchStatus');
  function runSearch() {
    var q = (search.value || '').trim().toLowerCase();
    if (current !== 'branches') showView('branches');
    var nodes = $all('.node');
    var shown = 0;
    nodes.forEach(function (n) {
      var hit = !q || (n.getAttribute('data-text') || '').indexOf(q) >= 0;
      n.classList.toggle('hide', !hit);
      if (hit) shown++;
    });
    $all('.branch').forEach(function (b) {
      var any = b.querySelector('.node:not(.hide)');
      b.style.display = any ? '' : 'none';
    });
    if (status) {
      status.textContent = q ? ('「' + q + '」命中 ' + shown + ' / ' + nodes.length + ' 个知识点') : '';
    }
  }
  if (search) {
    search.addEventListener('input', runSearch);
    search.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { search.value = ''; runSearch(); search.blur(); }
    });
  }

  /* progress + scroll spy */
  var progress = $('#progress');
  var branchLinks = {};
  $all('.br-link').forEach(function (a) { branchLinks[a.getAttribute('data-goto')] = a; });
  function onScroll() {
    var h = document.documentElement;
    var max = h.scrollHeight - h.clientHeight;
    var pct = max > 0 ? (h.scrollTop / max) * 100 : 0;
    if (progress) progress.style.width = pct + '%';
    if (current !== 'branches') return;
    var best = null, bestD = Infinity;
    $all('.branch').forEach(function (b) {
      var r = b.getBoundingClientRect();
      if (r.top <= 90 && r.bottom > 90) { best = b; bestD = -1; return; }
      if (bestD === -1) return;
      var d = Math.abs(r.top - 90);
      if (d < bestD) { bestD = d; best = b; }
    });
    if (best) {
      $all('.br-link').forEach(function (a) { a.classList.remove('cur'); });
      var link = branchLinks[best.id];
      if (link) link.classList.add('cur');
    }
  }
  window.addEventListener('scroll', onScroll, { passive: true });

  /* KaTeX */
  function renderMath() {
    if (typeof renderMathInElement === 'function') {
      renderMathInElement(document.body, {
        delimiters: [
          { left: '$$', right: '$$', display: true },
          { left: '\\[', right: '\\]', display: true },
          { left: '$', right: '$', display: false },
          { left: '\\(', right: '\\)', display: false }
        ],
        throwOnError: false,
        ignoredTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code']
      });
    }
  }

  window.addEventListener('hashchange', function () { route(location.hash); });
  document.addEventListener('DOMContentLoaded', function () {
    renderMath();
    route(location.hash);
    onScroll();
  });
  if (document.readyState !== 'loading') {
    renderMath();
    route(location.hash);
  }
})();
