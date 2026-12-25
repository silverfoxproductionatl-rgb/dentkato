/* Common card viewer + site behaviour
   Website designed by Silver Fox Production ATL, Inc.
   Every .card[data-group] on every page uses this one component. */
(function () {
  'use strict';
  var doc = document, root = doc.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var EN = root.lang === 'en';
  var L = EN ? { close: 'Close', prev: 'Previous', next: 'Next', of: ' / ' } : { close: '閉じる', prev: '前へ', next: '次へ', of: ' / ' };

  /* ---------- opening cover: slides up on its own after a moment, or at once on tap/scroll/key ---------- */
  var intro = doc.querySelector('.intro');
  if (intro && !root.classList.contains('intro-skip')) {
    root.classList.add('intro-lock');
    var opened = false;
    var openIntro = function () {
      if (opened) return; opened = true;
      try { sessionStorage.setItem('dk-intro', '1'); } catch (e) {}
      intro.classList.add('open'); root.classList.remove('intro-lock');
      setTimeout(function () { intro.classList.add('gone'); }, reduce ? 450 : 1050);
      ['wheel', 'touchmove', 'keydown'].forEach(function (ev) { window.removeEventListener(ev, openIntro); });
    };
    setTimeout(openIntro, reduce ? 900 : 2300);
    intro.addEventListener('click', openIntro);
    ['wheel', 'touchmove', 'keydown'].forEach(function (ev) { window.addEventListener(ev, openIntro, { passive: true }); });
  }

  /* ---------- header height → CSS var (no double offset) ---------- */
  var header = doc.querySelector('.site-header');
  function setH() { if (header) root.style.setProperty('--header-h', header.offsetHeight + 'px'); }
  setH(); window.addEventListener('resize', setH);

  /* ---------- mobile menu ---------- */
  var menuBtn = doc.querySelector('.menu-btn');
  if (menuBtn) {
    menuBtn.addEventListener('click', function () {
      var open = doc.body.classList.toggle('menu-open');
      menuBtn.setAttribute('aria-expanded', open);
    });
    doc.querySelectorAll('.drawer a').forEach(function (a) {
      a.addEventListener('click', function () { doc.body.classList.remove('menu-open'); menuBtn.setAttribute('aria-expanded', 'false'); });
    });
  }

  /* ---------- reveal on scroll ---------- */
  /* stagger index for the card sway inside each grid */
  doc.querySelectorAll('.grid').forEach(function (g) { [].forEach.call(g.children, function (c, i) { c.style.setProperty('--i', i); }); });
  /* idle hint: after a few quiet seconds, one visible card sways once */
  if (!reduce) {
    var idleT, lastSway = 0;
    var hint = function () {
      if (doc.body.classList.contains('viewer-lock') || Date.now() - lastSway < 6000) return;
      var vis = [].filter.call(doc.querySelectorAll('.card[data-group]'), function (c) {
        var r = c.getBoundingClientRect(); return r.top > 60 && r.bottom < window.innerHeight - 20;
      });
      if (!vis.length) return;
      var c = vis[Math.floor(Math.random() * vis.length)];
      c.classList.remove('sway'); void c.offsetWidth; c.classList.add('sway');
      setTimeout(function () { c.classList.remove('sway'); }, 1200);
      lastSway = Date.now();
    };
    var arm = function () { clearTimeout(idleT); idleT = setTimeout(hint, 3500); };
    window.addEventListener('scroll', arm, { passive: true }); arm();
    setInterval(function () { if (Date.now() - lastSway > 9000) hint(); }, 9000);
  }
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    doc.querySelectorAll('.reveal').forEach(function (el) { io.observe(el); });
  } else doc.querySelectorAll('.reveal').forEach(function (el) { el.classList.add('in'); });

  /* ---------- card viewer ---------- */
  var cards = [].slice.call(doc.querySelectorAll('.card[data-group]'));
  if (!cards.length) return;
  var groups = {};
  cards.forEach(function (c) {
    var g = c.dataset.group; (groups[g] = groups[g] || []).push(c);
    c.setAttribute('tabindex', '0'); c.setAttribute('role', 'button'); c.setAttribute('aria-haspopup', 'dialog');
    c.querySelectorAll('img').forEach(function (i) { i.setAttribute('draggable', 'false'); });
    c.addEventListener('click', function () { open(c); });
    c.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(c); } });
  });

  var ICON_X = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>';
  var ICON_L = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>';
  var ICON_R = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg>';

  var v = doc.createElement('div');
  v.className = 'viewer';
  v.innerHTML = '<div class="viewer-backdrop"></div><div class="viewer-stage">' +
    '<button class="nav-arrow prev" type="button" aria-label="' + L.prev + '">' + ICON_L + '</button>' +
    '<div class="sheet drag-hint" role="dialog" aria-modal="true"></div>' +
    '<button class="nav-arrow next" type="button" aria-label="' + L.next + '">' + ICON_R + '</button></div>' +
    '<div class="viewer-count" aria-live="polite"></div>';
  doc.body.appendChild(v);
  var backdrop = v.querySelector('.viewer-backdrop'), sheet = v.querySelector('.sheet'),
      prevB = v.querySelector('.prev'), nextB = v.querySelector('.next'), count = v.querySelector('.viewer-count');

  var state = { group: null, i: 0, scrollY: 0, card: null, open: false, busy: false };

  function build(card) {
    var d = card.querySelector('.card-detail');
    var img = card.dataset.img, fit = card.dataset.fit === 'contain' ? ' contain' : '';
    var hero;
    if (img) {
      hero = '<div class="sheet-hero' + fit + '"><img src="' + img + '" alt="' + (card.dataset.alt || '') + '" draggable="false"' + (card.dataset.pos ? ' style="object-position:' + card.dataset.pos + '"' : '') + '>' +
        '<button class="close-x" type="button" aria-label="' + L.close + '">' + ICON_X + '</button></div>';
    } else {
      var num = (card.querySelector('.num') || {}).textContent || '';
      hero = '<div class="sheet-hero band" style="aspect-ratio:auto;min-height:64px"><span class="num">' + num + '</span>' +
        '<button class="close-x" type="button" aria-label="' + L.close + '">' + ICON_X + '</button></div>';
    }
    var kicker = (card.querySelector('.card-kicker') || {}).textContent || '';
    var title = (card.querySelector('.card-title') || {}).textContent || '';
    var id = 'vt-' + Math.random().toString(36).slice(2, 8);
    sheet.setAttribute('aria-labelledby', id);
    sheet.innerHTML = '<div class="sheet-scroll">' + hero + '<div class="sheet-content">' +
      (kicker ? '<div class="card-kicker">' + kicker + '</div>' : '') +
      '<h3 id="' + id + '">' + title + '</h3>' + (d ? d.innerHTML : '') + '</div></div>';
    sheet.querySelectorAll('iframe[data-src]').forEach(function (f) { f.src = f.dataset.src; });
    sheet.querySelectorAll('img').forEach(function (i) { i.setAttribute('draggable', 'false'); });
    sheet.querySelector('.close-x').addEventListener('click', close);
    var list = groups[state.group];
    var multi = list.length > 1;
    prevB.hidden = nextB.hidden = !multi;
    count.textContent = multi ? (state.i + 1) + L.of + list.length : '';
  }

  function lock() {
    state.scrollY = window.scrollY;
    doc.body.style.position = 'fixed'; doc.body.style.top = -state.scrollY + 'px';
    doc.body.style.left = '0'; doc.body.style.right = '0';
    doc.body.classList.add('viewer-lock');
  }
  function unlock() {
    doc.body.style.position = doc.body.style.top = doc.body.style.left = doc.body.style.right = '';
    doc.body.classList.remove('viewer-lock');
    var se = root.style.scrollBehavior; root.style.scrollBehavior = 'auto';
    window.scrollTo(0, state.scrollY);
    root.style.scrollBehavior = se;
  }

  function open(card) {
    if (state.open) return;
    state.group = card.dataset.group; state.i = groups[state.group].indexOf(card); state.card = card;
    build(card); lock();
    v.classList.add('open'); state.open = true;
    requestAnimationFrame(function () { requestAnimationFrame(function () { v.classList.add('show'); }); });
    setTimeout(function () { var x = sheet.querySelector('.close-x'); x && x.focus({ preventScroll: true }); }, reduce ? 0 : 60);
  }

  function close() {
    if (!state.open) return;
    state.open = false;
    v.classList.remove('show');
    var done = function () {
      v.classList.remove('open'); sheet.innerHTML = ''; sheet.style.transform = ''; sheet.style.opacity = '';
      unlock();
      var c = groups[state.group][state.i];
      c && c.focus({ preventScroll: true });
    };
    reduce ? done() : setTimeout(done, 300);
  }

  function go(dir) {
    var list = groups[state.group];
    if (!state.open || state.busy || list.length < 2) return;
    state.busy = true;
    var n = (state.i + dir + list.length) % list.length;
    var w = Math.min(window.innerWidth, 800);
    var swap = function () {
      state.i = n; build(list[n]);
      sheet.style.transition = 'none';
      sheet.style.transform = 'translateX(' + (dir * w * 0.5) + 'px)'; sheet.style.opacity = '0';
      sheet.offsetWidth;
      sheet.style.transition = '';
      sheet.style.transform = ''; sheet.style.opacity = '';
      setTimeout(function () { state.busy = false; }, reduce ? 0 : 320);
      var x = sheet.querySelector('.close-x'); x && x.focus({ preventScroll: true });
    };
    if (reduce) { state.i = n; build(list[n]); state.busy = false; return; }
    sheet.style.transform = 'translateX(' + (-dir * w * 0.5) + 'px)'; sheet.style.opacity = '0';
    setTimeout(swap, 200);
  }

  backdrop.addEventListener('click', close);
  v.querySelector('.viewer-stage').addEventListener('click', function (e) { if (e.target === e.currentTarget) close(); });
  prevB.addEventListener('click', function () { go(-1); });
  nextB.addEventListener('click', function () { go(1); });

  doc.addEventListener('keydown', function (e) {
    if (!state.open) return;
    if (e.key === 'Escape') { e.preventDefault(); close(); }
    else if (e.key === 'ArrowLeft') { e.preventDefault(); go(-1); }
    else if (e.key === 'ArrowRight') { e.preventDefault(); go(1); }
    else if (e.key === 'Tab') {
      var f = [].slice.call(v.querySelectorAll('button:not([hidden]),a[href],iframe,[tabindex]:not([tabindex="-1"])')).filter(function (el) { return el.offsetParent !== null || el.tagName === 'IFRAME'; });
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && doc.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && doc.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });

  /* trackpad horizontal swipe */
  var wheelAcc = 0, wheelLock = 0;
  sheet.addEventListener('wheel', function (e) {
    if (Math.abs(e.deltaX) <= Math.abs(e.deltaY)) return;
    e.preventDefault();
    if (Date.now() < wheelLock) return;
    wheelAcc += e.deltaX;
    if (Math.abs(wheelAcc) > 70) { go(wheelAcc > 0 ? 1 : -1); wheelAcc = 0; wheelLock = Date.now() + 700; }
  }, { passive: false });

  /* drag / swipe: touch (horizontal switch, down to close) + mouse (horizontal switch) */
  var drag = null;
  function interactive(t) { return t.closest('a,button,input,textarea,select,iframe,.video'); }
  function start(x, y, type, target) {
    if (!state.open || state.busy || interactive(target)) return;
    var sc = sheet.querySelector('.sheet-scroll');
    drag = { x0: x, y0: y, dx: 0, dy: 0, axis: null, t0: Date.now(), type: type, atTop: !sc || sc.scrollTop <= 0 };
  }
  function move(x, y, e) {
    if (!drag) return;
    drag.dx = x - drag.x0; drag.dy = y - drag.y0;
    if (!drag.axis) {
      if (Math.abs(drag.dx) < 8 && Math.abs(drag.dy) < 8) return;
      if (Math.abs(drag.dx) > Math.abs(drag.dy) * 1.1) drag.axis = 'x';
      else if (drag.type === 'touch' && drag.dy > 0 && drag.atTop) drag.axis = 'y';
      else { drag = null; return; }
      sheet.classList.add('dragging');
      if (drag.type === 'mouse') { doc.body.classList.add('dragging-active'); var s = window.getSelection && window.getSelection(); s && s.removeAllRanges(); }
    }
    if (e.cancelable) e.preventDefault();
    if (drag.axis === 'x') {
      var single = groups[state.group].length < 2;
      var dx = single ? drag.dx * 0.25 : drag.dx;
      sheet.style.transform = 'translateX(' + dx + 'px) rotate(' + (dx / 60) + 'deg)';
    } else {
      sheet.style.transform = 'translateY(' + Math.max(0, drag.dy) + 'px)';
      backdrop.style.opacity = String(Math.max(0.2, 1 - drag.dy / 500));
    }
  }
  function end() {
    if (!drag) return;
    var d = drag; drag = null;
    sheet.classList.remove('dragging'); doc.body.classList.remove('dragging-active');
    backdrop.style.opacity = '';
    if (!d.axis) return;
    suppressClick = true; setTimeout(function () { suppressClick = false; }, 60);
    var fast = (Date.now() - d.t0) < 260;
    if (d.axis === 'x' && groups[state.group].length > 1 && (Math.abs(d.dx) > 90 || (fast && Math.abs(d.dx) > 40))) {
      go(d.dx < 0 ? 1 : -1);
    } else if (d.axis === 'y' && (d.dy > 120 || (fast && d.dy > 60))) {
      close();
    } else { sheet.style.transform = ''; }
  }
  var suppressClick = false;
  sheet.addEventListener('click', function (e) { if (suppressClick) { e.stopPropagation(); e.preventDefault(); } }, true);
  sheet.addEventListener('dragstart', function (e) { e.preventDefault(); });

  sheet.addEventListener('touchstart', function (e) { if (e.touches.length === 1) start(e.touches[0].clientX, e.touches[0].clientY, 'touch', e.target); }, { passive: true });
  sheet.addEventListener('touchmove', function (e) { if (drag) move(e.touches[0].clientX, e.touches[0].clientY, e); }, { passive: false });
  sheet.addEventListener('touchend', end); sheet.addEventListener('touchcancel', end);

  sheet.addEventListener('mousedown', function (e) { if (e.button === 0) start(e.clientX, e.clientY, 'mouse', e.target); });
  window.addEventListener('mousemove', function (e) { if (drag && drag.type === 'mouse') move(e.clientX, e.clientY, e); });
  window.addEventListener('mouseup', function () { if (drag && drag.type === 'mouse') end(); });
})();
