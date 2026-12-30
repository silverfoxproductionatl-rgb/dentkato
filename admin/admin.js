(function () {
  'use strict';
  var REPO = 'silverfoxproductionatl-rgb/dentkato', API = 'https://api.github.com/repos/' + REPO + '/contents/';
  var STORE = 'dentkato-admin';
  // Same rules as tools/apply.py. Keep them in step.
  var INLINE = ['br', 'b', 'strong', 'em', 'small', 'span', 'wbr'];
  var SKIP = ['a', 'button', 'nav', 'header', 'footer', 'script', 'style', 'svg', 'iframe', 'template'];
  var SKIP_CLASS = ['crumbs', 'news-strip', 'news', 'card-more', 'sub-cta'];
  var HAS_TEXT = /[0-9A-Za-z\u3040-\u30ff\u4e00-\u9fff]/;
  var $ = function (s) { return document.querySelector(s); };
  var token = '', news = [], blog = [], edits = [], editing = { news: null, blog: null }, changed = [];
  try { token = localStorage.getItem(STORE) || ''; } catch (e) {}

  function say(t, bad) { var m = $('#msg'); m.textContent = t; m.className = bad ? 'bad' : ''; m.hidden = !t; }
  function key(s) { return s.replace(/\s+/g, ''); }
  function today() { var d = new Date(); return new Date(d - d.getTimezoneOffset() * 60000).toISOString().slice(0, 10); }

  function gh(path, opt) {
    opt = opt || {};
    opt.cache = 'no-store';
    opt.headers = { Authorization: 'Bearer ' + token, Accept: 'application/vnd.github+json' };
    return fetch(API + path, opt).then(function (r) {
      if (!r.ok) { var e = new Error(String(r.status)); e.status = r.status; throw e; }
      return r.json();
    });
  }
  function b64(bytes) { var s = ''; for (var i = 0; i < bytes.length; i += 0x8000) s += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000)); return btoa(s); }
  function read(name) {
    return gh('data/' + name + '.json?ref=main').then(function (f) {
      var bin = atob(f.content.replace(/\n/g, ''));
      return { sha: f.sha, data: JSON.parse(new TextDecoder().decode(Uint8Array.from(bin, function (c) { return c.charCodeAt(0); }))) };
    });
  }
  function put(path, content, sha, message) {
    return gh(path, { method: 'PUT', body: JSON.stringify({ message: message, content: content, sha: sha, branch: 'main' }) });
  }
  // always re-read before writing so that a change made on another computer is kept
  function update(name, change) {
    return read(name).then(function (f) {
      var next = change(f.data);
      return put('data/' + name + '.json', b64(new TextEncoder().encode(JSON.stringify(next, null, 1) + '\n')), f.sha, 'admin: ' + name).then(function () { return next; });
    });
  }
  function fail(e) {
    say(e.status === 401 || e.status === 403 || e.status === 404
      ? '合言葉が使えません。ログアウトして入れ直すか、Silver Fox にご連絡ください。'
      : '保存できませんでした。インターネットの接続を確かめて、もう一度押してください。（' + e.message + '）', true);
  }
  function saved() { say('保存しました。ホームページに出るまで2〜3分かかります。'); }
  function busy(btn, p) { btn.disabled = true; say('保存しています…'); return p.then(saved).catch(fail).then(function () { btn.disabled = false; }); }

  function start() {
    say('読み込んでいます…');
    Promise.all([read('news'), read('blog'), read('edits')]).then(function (r) {
      news = r[0].data; blog = r[1].data; edits = r[2].data;
      try { localStorage.setItem(STORE, token); } catch (e) {}
      $('#login').hidden = true; $('#app').hidden = false; $('#logout').hidden = false; say('');
      drawNews(); drawBlog(); pageList();
    }).catch(fail);
  }
  $('#loginBtn').onclick = function () { token = $('#token').value.trim(); $('#token').value = ''; if (token) start(); };
  $('#logout').onclick = function () { try { localStorage.removeItem(STORE); } catch (e) {} location.reload(); };
  document.querySelectorAll('.tabs button').forEach(function (b) {
    b.onclick = function () {
      document.querySelectorAll('.tabs button').forEach(function (x) { x.classList.toggle('on', x === b); });
      document.querySelectorAll('.tab').forEach(function (s) { s.hidden = s.id !== 'tab-' + b.dataset.tab; });
      say('');
    };
  });

  function row(list, label, onEdit, onDelete) {
    var li = document.createElement('li'), s = document.createElement('span'); s.textContent = label; li.appendChild(s);
    [['なおす', onEdit], ['消す', onDelete]].forEach(function (x) { var b = document.createElement('button'); b.textContent = x[0]; b.onclick = function () { x[1](b); }; li.appendChild(b); });
    list.appendChild(li);
  }

  /* ---------- news ---------- */
  function resetNews() { editing.news = null; $('#nText').value = ''; $('#nDate').value = today(); $('#nUntil').value = ''; $('#nCancel').hidden = true; }
  function same(a, b) { return a.date === b.date && a.text === b.text; }
  function drawNews() {
    var list = $('#nList'); list.textContent = '';
    news.slice().sort(function (a, b) { return b.date.localeCompare(a.date); }).forEach(function (n) {
      row(list, n.date + '　' + n.text + (n.until ? '（' + n.until + 'まで）' : ''), function () {
        editing.news = n; $('#nDate').value = n.date; $('#nText').value = n.text; $('#nUntil').value = n.until || ''; $('#nCancel').hidden = false; scrollTo(0, 0);
      }, function (btn) {
        if (confirm('このお知らせを消しますか？')) busy(btn, update('news', function (d) { return d.filter(function (x) { return !same(x, n); }); }).then(function (d) { news = d; drawNews(); }));
      });
    });
  }
  $('#nCancel').onclick = resetNews;
  $('#nSave').onclick = function () {
    var item = { date: $('#nDate').value, text: $('#nText').value.trim() }, old = editing.news;
    if (!item.date || !item.text) return say('日付と内容を入れてください。', true);
    if ($('#nUntil').value) item.until = $('#nUntil').value;
    busy(this, update('news', function (d) { return [item].concat(d.filter(function (x) { return !old || !same(x, old); })); }).then(function (d) { news = d; resetNews(); drawNews(); }));
  };

  /* ---------- blog ---------- */
  function resetBlog() { editing.blog = null; $('#bTitle').value = ''; $('#bBody').value = ''; $('#bPhoto').value = ''; $('#bDate').value = today(); $('#bCancel').hidden = true; label(); }
  function label() { $('#bSave').textContent = $('#bDate').value > today() ? '予約する' : '公開する'; }
  function drawBlog() {
    var list = $('#bList'); list.textContent = '';
    blog.slice().sort(function (a, b) { return (b.date + b.id).localeCompare(a.date + a.id); }).forEach(function (p) {
      row(list, p.date + '　' + p.title + (p.date > today() ? '（予約中）' : ''), function () {
        editing.blog = p; $('#bDate').value = p.date; $('#bTitle').value = p.title; $('#bBody').value = p.body; $('#bPhoto').value = ''; $('#bCancel').hidden = false; label(); scrollTo(0, 0);
      }, function (btn) {
        if (confirm('「' + p.title + '」を消しますか？')) busy(btn, update('blog', function (d) { return d.filter(function (x) { return x.id !== p.id; }); }).then(function (d) { blog = d; drawBlog(); }));
      });
    });
  }
  function shrink(file) {
    return createImageBitmap(file, { imageOrientation: 'from-image' }).then(function (img) {
      var k = Math.min(1, 1600 / Math.max(img.width, img.height)), c = document.createElement('canvas');
      c.width = Math.round(img.width * k); c.height = Math.round(img.height * k);
      c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
      return c.toDataURL('image/jpeg', 0.82).split(',')[1];
    });
  }
  $('#bCancel').onclick = resetBlog;
  $('#bDate').oninput = label;
  $('#bSave').onclick = function () {
    var old = editing.blog, file = $('#bPhoto').files[0];
    var post = { id: old ? old.id : today() + '-' + Date.now().toString(36), date: $('#bDate').value, title: $('#bTitle').value.trim(), body: $('#bBody').value.trim(), image: old ? old.image || '' : '' };
    if (!post.date || !post.title || !post.body) return say('日付、題名、本文を入れてください。', true);
    var photo = Promise.resolve();
    if (file) {
      var path = 'images/blog/' + post.id + '-' + Date.now().toString(36) + '.jpg';
      photo = shrink(file).then(function (data) { return put(path, data, undefined, 'admin: photo'); }).then(function () { post.image = path; });
    }
    busy(this, photo.then(function () {
      return update('blog', function (d) { return [post].concat(d.filter(function (x) { return x.id !== post.id; })); });
    }).then(function (d) { blog = d; resetBlog(); drawBlog(); }).then(function () {
      if (post.date > today()) setTimeout(function () { say('予約しました。' + post.date + ' の朝に公開されます。'); });
    }));
  };

  /* ---------- rewrite text on the page ---------- */
  function has(list, v) { return list.indexOf(v) >= 0; }
  function blocks(el, out) {
    [].forEach.call(el.children, function (c) {
      var tag = c.tagName.toLowerCase();
      if (has(SKIP, tag) || SKIP_CLASS.some(function (x) { return c.classList.contains(x); })) return;
      var leaf = [].every.call(c.getElementsByTagName('*'), function (d) { return has(INLINE, d.tagName.toLowerCase()) && !d.classList.contains('hs'); });
      if (leaf) { if (HAS_TEXT.test(c.textContent)) out.push(c); } else blocks(c, out);
    });
    return out;
  }
  function toHtml(el) {
    var c = el.cloneNode(true);
    c.querySelectorAll('div').forEach(function (d) { d.before(document.createElement('br')); d.replaceWith.apply(d, d.childNodes); });
    return c.innerHTML.replace(/\n/g, '<br>').replace(/(<br>)+$/, '');
  }
  function pageList() {
    fetch('../sitemap.xml', { cache: 'no-store' }).then(function (r) { return r.text(); }).then(function (xml) {
      var paths = [].map.call(new DOMParser().parseFromString(xml, 'text/xml').querySelectorAll('loc'), function (l) { return new URL(l.textContent).pathname.replace(/^\//, ''); })
        .filter(function (p) { return p.indexOf('blog/') !== 0; });
      return Promise.all(paths.map(function (p) {
        return fetch('../' + p).then(function (r) { return r.text(); }).then(function (t) {
          var h = new DOMParser().parseFromString(t, 'text/html').querySelector('.page-head h1');
          return { path: p, name: p === '' ? 'トップページ' : h ? h.textContent : p };
        });
      }));
    }).then(function (pages) {
      var sel = $('#page'); sel.textContent = '';
      pages.sort(function (a, b) { return (a.path === '' ? -1 : 0) - (b.path === '' ? -1 : 0); }).forEach(function (p) { sel.add(new Option(p.name, p.path)); });
      load();
    });
  }
  function load() { changed = []; $('#view').src = '../' + $('#page').value + '?edit=' + Date.now(); }
  function dirty() { return changed.some(function (c) { return toHtml(c.el) !== c.before; }); }
  var current = '';
  $('#page').onchange = function () {
    if (dirty() && !confirm('保存していない直しがあります。捨てて、ほかのページを開きますか？')) { this.value = current; return; }
    load();
  };
  $('#tUndo').onclick = load;
  $('#view').onload = function () {
    var d = this.contentDocument; if (!d || !d.querySelector('main')) return;
    current = $('#page').value; changed = [];
    var css = d.createElement('style');
    css.textContent = '.intro{display:none!important}html,body{overflow:auto!important}.reveal{opacity:1!important;transform:none!important;animation:none!important}.card-detail{display:none}[data-edit]{outline:1px dashed #c0773f;outline-offset:2px;cursor:text}[data-edit]:focus{outline:2px solid #c0773f;background:#fff8ee}';
    d.head.appendChild(css);
    // no link or card opens while editing
    d.addEventListener('click', function (e) { e.preventDefault(); e.stopPropagation(); }, true);
    blocks(d.querySelector('main'), []).forEach(function (el) {
      var shown = key(el.textContent);
      var e = edits.filter(function (x) { var t = document.createElement('div'); t.innerHTML = x.n.replace(/<br>/g, ''); return x.o === shown || key(t.textContent) === shown; })[0];
      if (e) el.innerHTML = e.n;
      var item = { el: el, o: e ? e.o : shown, before: toHtml(el) };
      el.setAttribute('data-edit', '');
      el.setAttribute('contenteditable', 'plaintext-only');
      el.addEventListener('input', function () { if (!has(changed, item)) changed.push(item); });
    });
  };
  $('#tSave').onclick = function () {
    var list = changed.filter(function (c) { return toHtml(c.el) !== c.before; });
    if (!list.length) return say('直したところがありません。', true);
    if (list.some(function (c) { return !key(c.el.textContent); })) return say('文章を全部消すことはできません。「打ち直す前にもどす」を押してください。', true);
    busy(this, update('edits', function (d) {
      list.forEach(function (c) { d = d.filter(function (x) { return x.o !== c.o; }); d.push({ o: c.o, n: toHtml(c.el) }); });
      return d;
    }).then(function (d) { edits = d; list.forEach(function (c) { c.before = toHtml(c.el); }); }));
  };
  window.addEventListener('beforeunload', function (e) { if (dirty()) e.preventDefault(); });

  resetNews(); resetBlog();
  if (token) start();
})();
