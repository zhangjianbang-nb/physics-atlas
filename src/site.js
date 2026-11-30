/* Physics Atlas — navigation, search, KaTeX */
(function () {
  'use strict';
  var VIEWS = ['top', 'branches', 'deep', 'sims', 'links', 'quiz', 'glossary', 'books'];
  var current = 'top';

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $all(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function topOffset() {
    var tb = $('.topbar');
    return (tb ? tb.offsetHeight : 62) + 12;
  }

  function showView(name, scroll) {
    if (VIEWS.indexOf(name) < 0) name = 'top';
    var prev = current;
    current = name;
    if (name !== 'branches' && search && search.value) resetFilter();
    document.body.setAttribute('data-view', name);
    $all('.view').forEach(function (v) {
      v.classList.toggle('on', v.id === 'view-' + name);
      v.setAttribute('aria-hidden', v.id === 'view-' + name ? 'false' : 'true');
    });
    $all('.tab').forEach(function (t) {
      var on = t.getAttribute('data-view') === name;
      t.classList.toggle('on', on);
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.tabIndex = on ? 0 : -1;
    });
    $all('.side-link[data-view]').forEach(function (a) { a.classList.toggle('cur', a.getAttribute('data-view') === name); });
    var skip = $('.skip');
    if (skip) skip.setAttribute('href', '#view-' + name);
    if (scroll !== false) window.scrollTo({ top: 0, behavior: 'instant' });
    if (name === 'sims' && window.__atlasSims) {
      window.__atlasSims.resumeAll();
      setTimeout(function () { if (window.__atlasSims.centerMobile) window.__atlasSims.centerMobile(); }, 80);
    } else if (prev === 'sims' && window.__atlasSims) window.__atlasSims.pauseForView();
  }

  function scrollToId(id) {
    var el = document.getElementById(id);
    if (!el) return;
    var off = topOffset();
    var y = el.getBoundingClientRect().top + window.pageYOffset - off;
    window.scrollTo({ top: y, behavior: 'instant' });
    /* correct after KaTeX/font layout settles */
    var settle = setTimeout(function () {
      var e2 = document.getElementById(id);
      if (!e2) return;
      var y2 = e2.getBoundingClientRect().top + window.pageYOffset - topOffset();
      if (Math.abs(y2 - window.pageYOffset) > 4) window.scrollTo({ top: y2, behavior: 'instant' });
    }, 420);
    /* a user scroll cancels the correction */
    function cancel() { clearTimeout(settle); window.removeEventListener('wheel', cancel); window.removeEventListener('touchstart', cancel); }
    window.addEventListener('wheel', cancel, { passive: true });
    window.addEventListener('touchstart', cancel, { passive: true });
  }

  function focusHeading(el) {
    if (!el) return;
    var h = el.querySelector('h1,h2,h3');
    var t = h || el;
    t.setAttribute('tabindex', '-1');
    try { t.focus({ preventScroll: true }); } catch (err) { t.focus(); }
  }

  function go(hash, view, id) {
    history.pushState(null, '', '#' + hash);
    showView(view, !id);
    if (id) setTimeout(function () { scrollToId(id); focusHeading(document.getElementById(id)); }, 100);
  }

  function route(hash) {
    hash = (hash || '').replace(/^#/, '');
    if (!hash) { showView('top'); return; }
    if (/^b\d\d(n\d\d)?$/.test(hash)) {
      resetFilter();
      showView('branches', false);
      scrollToId(hash);
      return;
    }
    if (/^deep-b\d\d$/.test(hash)) {
      resetFilter();
      showView('deep', false);
      scrollToId(hash);
      return;
    }
    if (hash.indexOf('sim-') === 0) {
      resetFilter();
      showView('sims', false);
      scrollToId(hash);
      return;
    }
    if (VIEWS.indexOf(hash) >= 0) { showView(hash); return; }
    var vm = /^view-(\w+)$/.exec(hash);
    if (vm && VIEWS.indexOf(vm[1]) >= 0) { showView(vm[1]); return; }
    history.replaceState(null, '', '#top');
    showView('top');
  }

  document.addEventListener('click', function (e) {
    var tab = e.target.closest('.tab');
    if (tab) {
      var v = tab.getAttribute('data-view');
      go(v, v);
      return;
    }
    var goto = e.target.closest('[data-goto]');
    if (goto) {
      e.preventDefault();
      var id = goto.getAttribute('data-goto');
      var view = id.indexOf('deep-') === 0 ? 'deep' : 'branches';
      resetFilter();
      go(id, view, id);
      setToc(false);
      return;
    }
    var sv = e.target.closest('[data-view]');
    if (sv && sv.classList.contains('side-link')) {
      e.preventDefault();
      var name = sv.getAttribute('data-view');
      go(name, name);
      return;
    }
    var simtag = e.target.closest('[data-sim]');
    if (simtag) {
      var sid = simtag.getAttribute('data-sim');
      go('sim-' + sid, 'sims', 'sim-' + sid);
      return;
    }
    var cp = e.target.closest('[data-copy]');
    if (cp) {
      var val = cp.getAttribute('data-copy');
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(val).catch(function () {});
      toast('已复制 ' + val);
    }
  });

  /* mobile branch drawer */
  var tocBtn = $('#mobileToc'), tocDrawer = $('#tocDrawer'), tocMask = $('#tocMask'), tocClose = $('#tocClose');
  if (tocDrawer) tocDrawer.setAttribute('inert', '');
  function setToc(open) {
    if (!tocDrawer || !tocBtn) return;
    tocDrawer.classList.toggle('on', open);
    if (tocMask) tocMask.classList.toggle('on', open);
    tocBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    tocDrawer.setAttribute('aria-hidden', open ? 'false' : 'true');
    document.body.classList.toggle('toc-open', open);
    if (open) {
      tocDrawer.removeAttribute('inert');
      setTimeout(function () { if (tocClose) tocClose.focus(); }, 40);
    } else {
      if (tocDrawer.contains(document.activeElement)) tocBtn.focus();
      tocDrawer.setAttribute('inert', '');
    }
  }
  if (tocBtn) tocBtn.addEventListener('click', function () { setToc(!tocDrawer.classList.contains('on')); });
  if (tocClose) tocClose.addEventListener('click', function () { setToc(false); tocBtn.focus(); });
  if (tocMask) tocMask.addEventListener('click', function () { setToc(false); });

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') setToc(false);
    if (tocDrawer && tocDrawer.classList.contains('on') && e.key === 'Tab') {
      var f = $all('a[href],button:not([disabled])', tocDrawer);
      if (f.length) {
        var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    }
    var tab = e.target.closest('.tab');
    if (tab) {
      var list = $all('.tab'), idx = list.indexOf(tab), next = -1;
      if (e.key === 'ArrowRight') next = (idx + 1) % list.length;
      else if (e.key === 'ArrowLeft') next = (idx - 1 + list.length) % list.length;
      else if (e.key === 'Home') next = 0;
      else if (e.key === 'End') next = list.length - 1;
      if (next >= 0) {
        e.preventDefault();
        list[next].focus();
        list[next].click();
        return;
      }
    }
    var st = e.target.closest('[data-sim][role="button"]');
    if (st && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); st.click(); }
  });

  var toastTimer = null;
  function toast(msg) {
    var t = $('#toast');
    if (!t) {
      t = document.createElement('div'); t.id = 'toast'; t.setAttribute('role', 'status'); t.setAttribute('aria-live', 'polite'); t.setAttribute('aria-hidden', 'true');
      document.body.appendChild(t);
    }
    t.textContent = msg; t.setAttribute('aria-hidden', 'false'); t.classList.add('on');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { t.classList.remove('on'); t.setAttribute('aria-hidden', 'true'); }, 1600);
  }

  /* search */
  var search = $('#search');
  var status = $('#searchStatus');
  var clearBtn = $('#searchClear');
  function runSearch() {
    var q = (search.value || '').trim().toLowerCase();
    if (current !== 'branches') {
      showView('branches');
      history.replaceState(null, '', '#branches');
    }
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
    if (clearBtn) clearBtn.classList.toggle('show', !!q);
    if (status) {
      if (!q) status.textContent = '';
      else if (!shown) status.textContent = '没有匹配「' + (search.value || '').trim() + '」的知识点；试试更短的关键词，或到术语页查定义。';
      else status.textContent = '「' + (search.value || '').trim() + '」命中 ' + shown + ' / ' + nodes.length + ' 个知识点';
    }
  }
  function resetFilter() {
    if (!search || !search.value) return;
    search.value = '';
    $all('.node').forEach(function (n) { n.classList.remove('hide'); });
    $all('.branch').forEach(function (b) { b.style.display = ''; });
    if (clearBtn) clearBtn.classList.remove('show');
    if (status) status.textContent = '';
  }
  if (search) {
    search.addEventListener('input', runSearch);
    search.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { search.value = ''; runSearch(); search.blur(); }
    });
  }
  if (clearBtn) {
    clearBtn.addEventListener('click', function () { search.value = ''; runSearch(); search.focus(); });
  }

  /* glossary filter */
  var glossSearch = $('#glossSearch');
  if (glossSearch) {
    glossSearch.addEventListener('input', function () {
      var q = (glossSearch.value || '').trim().toLowerCase();
      var items = $all('#view-glossary .gloss');
      var shown = 0;
      items.forEach(function (it) {
        var hit = !q || (it.textContent || '').toLowerCase().indexOf(q) >= 0;
        it.style.display = hit ? '' : 'none';
        if (hit) shown++;
      });
      var cnt = $('#glossCount');
      if (cnt) cnt.textContent = q ? ('「' + glossSearch.value.trim() + '」命中 ' + shown + ' / ' + items.length + ' 条') : '';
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
    var line = topOffset() + 4;
    var best = null, bestD = Infinity;
    $all('.branch').forEach(function (b) {
      var r = b.getBoundingClientRect();
      if (r.top <= line && r.bottom > line) { best = b; bestD = -1; return; }
      if (bestD === -1) return;
      var d = Math.abs(r.top - line);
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

  function boot() {
    var b = $('#boot');
    if (b) {
      b.classList.add('gone');
      b.setAttribute('aria-hidden', 'true');
      b.removeAttribute('role');
      setTimeout(function () { if (b.parentNode) b.parentNode.removeChild(b); }, 500);
    }
    $all('.tab').forEach(function (t) { t.id = 'tab-' + t.getAttribute('data-view'); });
    $all('.view').forEach(function (v) {
      var n = v.id.replace('view-', '');
      v.setAttribute('tabindex', '-1');
      v.setAttribute('role', 'tabpanel');
      v.setAttribute('aria-labelledby', 'tab-' + n);
    });
    var skip = $('.skip');
    if (skip) skip.addEventListener('click', function (e) {
      e.preventDefault();
      focusHeading(document.getElementById('view-' + current));
    });
    renderMath();
    route(location.hash);
    setTimeout(function () {
      if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches && window.__atlasSims) {
        window.__atlasSims.pauseAll();
      }
    }, 600);
    onScroll();
  }

  window.addEventListener('hashchange', function () { route(location.hash); });
  window.addEventListener('popstate', function () { route(location.hash); });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
