/* 학교 찾기 자동완성 (2026-12-29 사용자 요청): 홈 검색창에 "상"만 쳐도 상하이(도시)·중국(국가)·학교명이 아래에 바로 뜹니다.
   목록은 빌드 때 만든 js/search-index.json(국가·도시·학교)을 처음 입력할 때 한 번만 불러옵니다.
   항목을 누르거나 ↑↓ 후 Enter를 누르면 그 페이지로 이동하고, 고르지 않고 Enter를 누르면 기존처럼 전체 학교 목록에서 검색합니다. */
(function () {
  'use strict';
  if (window.__finderAC) return;
  window.__finderAC = 1;

  var me = document.currentScript;
  var ver = '';
  try { ver = (me && me.src.match(/[?&]i=([\w-]+)/) || [])[1] || ''; } catch (e) {}
  var base = (me && me.getAttribute('src') || 'js/finder.js').replace(/js\/finder\.js.*$/, '');
  var INDEX_URL = base + 'js/search-index.json' + (ver ? '?v=' + ver : '');
  var MAX = 8;
  var data = null, loading = null;

  /* 한글 초성: "ㅅㅎ" → 상하이 */
  var CHO = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ';
  function cho(s) {
    var out = '';
    for (var i = 0; i < s.length; i++) {
      var c = s.charCodeAt(i) - 0xac00;
      out += (c >= 0 && c <= 11171) ? CHO.charAt(Math.floor(c / 588)) : s.charAt(i);
    }
    return out;
  }
  function norm(s) { return (s || '').toLowerCase().replace(/[\s·().,'’\-_/]+/g, ''); }
  function isCho(q) { return /^[ㄱ-ㅎ]+$/.test(q); }

  function prep(list) {
    for (var i = 0; i < list.length; i++) {
      var it = list[i];
      it._n = norm(it.n);
      it._s = (it.n || '').toLowerCase().replace(/[·().,'’\-_/]+/g, ' ').replace(/\s+/g, ' ');
      it._e = norm(it.e);
      it._c = cho(it._n);
      it._w = (it.n || '').toLowerCase().split(/[\s()·]+/).filter(Boolean).map(norm);
      it._ew = (it.e || '').toLowerCase().split(/[\s()·\-]+/).filter(Boolean).map(norm);
      it._p = norm(it.p);
    }
    return list;
  }
  function load() {
    if (data) return Promise.resolve(data);
    if (loading) return loading;
    loading = fetch(INDEX_URL).then(function (r) { return r.json(); }).then(function (j) {
      data = prep(j.items || []);
      return data;
    }).catch(function () { loading = null; return []; });
    return loading;
  }

  var TYPE_RANK = { c: 0, t: 1, s: 2 };
  function score(it, q, qc, qs) {
    if (qc) {
      if (it._c.indexOf(q) === 0) return 0;
      return it._c.indexOf(q) > 0 ? 3 : -1;
    }
    if (it._n.indexOf(q) === 0) return 0;
    var i;
    for (i = 0; i < it._w.length; i++) if (it._w[i].indexOf(q) === 0) return 1;
    for (i = 0; i < it._ew.length; i++) if (it._ew[i].indexOf(q) === 0) return 2;
    if (qs && it._s.indexOf(qs) > 0) return 3;
    if (q.length >= 3 && it._n.indexOf(q) > 0) return 3; /* 띄어쓰기 없이 친 긴 검색어 */
    if (it._e.indexOf(q) >= 0) return 4;
    if (it.t === 's' && it._p.indexOf(q) >= 0) return 5; /* 도시·국가 이름으로 그 지역 학교도 보여 줌 */
    return -1;
  }
  function search(qRaw) {
    var q = norm(qRaw);
    if (!q || !data) return [];
    var qc = isCho(q);
    var qs = (qRaw || '').toLowerCase().replace(/[·().,'’\-_/]+/g, ' ').replace(/\s+/g, ' ').trim();
    var hits = [];
    for (var i = 0; i < data.length; i++) {
      var sc = score(data[i], q, qc, qs);
      if (sc >= 0) hits.push([sc, TYPE_RANK[data[i].t], -(data[i].k || 0), i]);
    }
    hits.sort(function (a, b) { return a[0] - b[0] || a[1] - b[1] || a[2] - b[2] || a[3] - b[3]; });
    return hits.slice(0, MAX).map(function (h) { return data[h[3]]; });
  }

  function esc(s) { return String(s || '').replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function mark(text, qRaw) {
    var t = String(text || ''), q = (qRaw || '').trim();
    if (!q || isCho(norm(q))) return esc(t);
    var i = t.toLowerCase().indexOf(q.toLowerCase());
    if (i < 0) return esc(t);
    return esc(t.slice(0, i)) + '<b>' + esc(t.slice(i, i + q.length)) + '</b>' + esc(t.slice(i + q.length));
  }
  var LABEL = { c: '국가', t: '도시', s: '학교' };
  function sub(it) {
    if (it.t === 'c') return '학교 ' + it.k + '곳';
    if (it.t === 't') return it.p + ' · 학교 ' + it.k + '곳';
    return it.p + (it.e ? ' · ' + it.e : '');
  }

  var css = '.fac{position:absolute;left:-1px;right:-1px;top:100%;z-index:60;margin:0;padding:6px 0;list-style:none;background:#fff;border:1px solid #b5a58b;border-top:0;box-shadow:0 14px 30px rgba(16,28,37,.16);max-height:min(60vh,430px);overflow-y:auto;text-align:left}' +
    '.fac li{margin:0}.fac a{display:flex;gap:12px;align-items:center;padding:10px 18px;color:#101c25;text-decoration:none;line-height:1.45}' +
    '.fac a:hover,.fac a.on{background:#f5f2eb}.fac .ft{flex:none;font-size:11px;font-weight:600;letter-spacing:.02em;color:#866b40;border:1px solid #d5ccbd;padding:1px 7px;border-radius:999px}' +
    '.fac .fx{min-width:0}.fac .fn{display:block;font-size:15px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.fac .fn b{color:#866b40}' +
    '.fac .fs{display:block;font-size:12px;color:#52606a;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}' +
    '.fac .fall{justify-content:center;font-size:13px;color:#52606a;border-top:1px solid #eae4d8;margin-top:4px}';
  var st = document.createElement('style');
  st.textContent = css;
  document.head.appendChild(st);

  var uid = 0;
  function attach(form) {
    var input = form.querySelector('input[name="q"]');
    if (!input || input.__fac) return;
    input.__fac = 1;
    if (getComputedStyle(form).position === 'static') form.style.position = 'relative';
    var id = 'fac-' + (++uid);
    var ul = document.createElement('ul');
    ul.className = 'fac';
    ul.id = id;
    ul.setAttribute('role', 'listbox');
    ul.hidden = true;
    form.appendChild(ul);
    input.setAttribute('autocomplete', 'off');
    input.setAttribute('role', 'combobox');
    input.setAttribute('aria-autocomplete', 'list');
    input.setAttribute('aria-controls', id);
    input.setAttribute('aria-expanded', 'false');

    var items = [], active = -1;
    function close() { ul.hidden = true; active = -1; input.setAttribute('aria-expanded', 'false'); input.removeAttribute('aria-activedescendant'); }
    function setActive(n) {
      var links = ul.querySelectorAll('a[data-i]');
      for (var i = 0; i < links.length; i++) links[i].classList.toggle('on', i === n);
      active = n;
      if (n >= 0 && links[n]) { input.setAttribute('aria-activedescendant', links[n].id); links[n].scrollIntoView({ block: 'nearest' }); }
      else input.removeAttribute('aria-activedescendant');
    }
    function render() {
      var q = input.value;
      items = search(q);
      if (!q.trim() || !items.length) { close(); return; }
      var h = '';
      for (var i = 0; i < items.length; i++) {
        var it = items[i];
        h += '<li role="presentation"><a role="option" id="' + id + '-' + i + '" data-i="' + i + '" href="' + base + it.u + '">' +
          '<span class="ft">' + LABEL[it.t] + '</span><span class="fx"><span class="fn">' + mark(it.n, q) + '</span><span class="fs">' + esc(sub(it)) + '</span></span></a></li>';
      }
      h += '<li role="presentation"><a class="fall" href="' + base + 'schools.html#q=' + encodeURIComponent(q) + '">"' + esc(q) + '" 전체 학교 목록에서 찾기 →</a></li>';
      ul.innerHTML = h;
      ul.hidden = false;
      active = -1;
      input.setAttribute('aria-expanded', 'true');
    }
    function update() { load().then(render); }

    input.addEventListener('input', update);
    input.addEventListener('focus', function () { load(); if (input.value.trim()) update(); });
    input.addEventListener('keydown', function (e) {
      if (ul.hidden || !items.length) return;
      if (e.key === 'ArrowDown') { e.preventDefault(); setActive(active + 1 >= items.length ? 0 : active + 1); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); setActive(active <= 0 ? items.length - 1 : active - 1); }
      else if (e.key === 'Escape') { close(); }
      else if (e.key === 'Enter' && active >= 0 && !e.isComposing) { e.preventDefault(); location.href = base + items[active].u; }
    });
    ul.addEventListener('mousedown', function (e) { e.preventDefault(); }); /* 누르는 순간 입력창 blur로 목록이 닫히지 않게 */
    input.addEventListener('blur', function () { setTimeout(close, 150); });
    document.addEventListener('click', function (e) { if (!form.contains(e.target)) close(); });
  }

  function init() {
    var fs = document.querySelectorAll('form.finder');
    for (var i = 0; i < fs.length; i++) attach(fs[i]);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
