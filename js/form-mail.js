/* 상담폼 메일 전송 (2026-12-24): 상담 신청을 Google Apps Script를 거쳐 ookkoo12@naver.com 으로 바로 보냅니다.
   페이지 이동 없이 1~2초 안에 접수 완료 문구를 보여 줍니다.
   Apps Script가 응답하지 않을 때만 기존 FormSubmit 전송으로 넘어갑니다. */
(function () {
  if (window.__fm) return;
  window.__fm = 1;

  /* 상담폼 칸 정리 (2026-12-24 사용자 요청): 이름 칸은 '학생 이름'만, 주소(시·구·동까지) 필수 칸을 연락처 바로 아래에 둡니다. */
  var ADDR_LABEL = '주소 (시·구·동까지)';
  var ADDR_PH = '예: 강남구 대치동 / 싱가포르';
  function setLabelText(label, text) {
    for (var i = 0; i < label.childNodes.length; i++) {
      var nd = label.childNodes[i];
      if (nd.nodeType === 3 && nd.nodeValue.trim()) { nd.nodeValue = text; return; }
    }
    label.insertBefore(document.createTextNode(text), label.firstChild);
  }
  function fieldBox(input) {
    var wrap = input.closest('label');
    if (wrap && wrap.contains(input)) return { el: wrap, wrapped: true };
    return { el: input.parentNode, wrapped: false };
  }
  function enhance(form) {
    if (form.__fmEnh) return;
    form.__fmEnh = 1;
    try {
      var n = form.querySelector('[name="이름"]');
      if (n) {
        n.name = '학생 이름';
        n.placeholder = '학생 이름';
        var nb = fieldBox(n);
        if (nb.wrapped) setLabelText(nb.el, '학생 이름');
        else { var nl = nb.el.querySelector('label'); if (nl) nl.textContent = '학생 이름'; }
      }
      var c = form.querySelector('[name="연락처"]');
      if (!c || form.querySelector('[name="주소"]')) return;
      var a = form.querySelector('[name="거주지"]');
      var cb = fieldBox(c);
      if (a) {
        var ab = fieldBox(a);
        a.name = '주소';
        a.placeholder = ADDR_PH;
        a.required = true;
        if (ab.wrapped) {
          setLabelText(ab.el, ADDR_LABEL);
          cb.el.parentNode.insertBefore(ab.el, cb.el.nextSibling);
        } else {
          var al = ab.el.querySelector('label');
          if (al) { al.textContent = ADDR_LABEL; al.className = 'req'; }
          var oldRow = ab.el.parentNode;
          var row = document.createElement('div');
          row.className = oldRow.className || 'row';
          ab.el.style.gridColumn = '1 / -1';
          row.appendChild(ab.el);
          var cRow = cb.el.parentNode;
          cRow.parentNode.insertBefore(row, cRow.nextSibling);
          for (var k = 0; k < oldRow.children.length; k++) oldRow.children[k].style.gridColumn = '1 / -1';
        }
      } else {
        var inp = document.createElement('input');
        inp.name = '주소'; inp.placeholder = ADDR_PH; inp.required = true;
        if (cb.wrapped) {
          var L = document.createElement('label');
          L.appendChild(document.createTextNode(ADDR_LABEL)); L.appendChild(inp);
          cb.el.parentNode.insertBefore(L, cb.el.nextSibling);
        } else {
          var r2 = document.createElement('div'); r2.className = 'row';
          var d2 = document.createElement('div'); d2.style.gridColumn = '1 / -1';
          var l2 = document.createElement('label'); l2.className = 'req'; l2.textContent = ADDR_LABEL;
          d2.appendChild(l2); d2.appendChild(inp); r2.appendChild(d2);
          var cr = cb.el.parentNode; cr.parentNode.insertBefore(r2, cr.nextSibling);
        }
      }
    } catch (err) {}
  }
  function enhanceAll() {
    var fs = document.querySelectorAll('form[action*="formsubmit.co"]');
    for (var i = 0; i < fs.length; i++) enhance(fs[i]);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', enhanceAll); else enhanceAll();

  /* 상담 전화번호 (2026-12-24 사용자 정정): 혹시 옛 번호가 남은 페이지가 있으면 화면에서 새 번호로 바꿉니다. */
  function fixPhone() {
    try {
      var OLD = /010-?3131-?5305/g, NEW_D = '010-2068-5776', NEW_T = '01020685776';
      var as = document.querySelectorAll('a[href^="tel:"], a[href^="sms:"]');
      for (var i = 0; i < as.length; i++) { var h = as[i].getAttribute('href'); if (/3131-?5305/.test(h)) as[i].setAttribute('href', h.replace(/(\+82-?10|0?10)-?3131-?5305/, NEW_T)); }
      var w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null), nd;
      while ((nd = w.nextNode())) if (/3131-?5305/.test(nd.nodeValue)) nd.nodeValue = nd.nodeValue.replace(OLD, NEW_D);
    } catch (e) {}
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', fixPhone); else fixPhone();

  var EP = 'https://script.google.com/macros/s/AKfycbwHKeh8SSMG_OVjsxUdVPVXlvIu8TEyXSfhIK3csPTvXHNQxGCIkFcRa98wDHmcVA/exec';

  function msg(form, text, ok) {
    var box = form.querySelector('.fm-msg');
    if (!box) {
      box = document.createElement('p');
      box.className = 'fm-msg';
      box.setAttribute('role', 'status');
      box.style.cssText = 'grid-column:1/-1;margin:12px 0 0;padding:12px 14px;border-radius:8px;font-size:15px;line-height:1.5';
      form.appendChild(box);
    }
    box.style.background = ok ? '#ecfdf3' : '#fff7ed';
    box.style.color = ok ? '#065f46' : '#9a3412';
    box.textContent = text;
  }

  document.addEventListener('submit', function (e) {
    var form = e.target;
    if (!form || !form.getAttribute) return;
    var act = form.getAttribute('action') || '';
    if (!/formsubmit\.co/i.test(act)) return;
    if (form.__fmFallback) return; /* 예비 경로(FormSubmit)로 보내는 중 */
    e.preventDefault();
    if (form.__fmBusy) return;
    form.__fmBusy = true;

    var btn = form.querySelector('button[type="submit"], button:not([type]), input[type="submit"]');
    var label = btn ? (btn.textContent || btn.value) : '';
    if (btn) { btn.disabled = true; if (btn.tagName === 'BUTTON') btn.textContent = '전송 중…'; }

    var data = {};
    var fd = new FormData(form);
    fd.forEach(function (v, k) {
      if (typeof v !== 'string') return;
      data[k] = data[k] ? data[k] + ', ' + v : v;
    });
    data._page = location.href;

    var done = false;
    function fallback() {
      if (done) return;
      done = true;
      form.__fmFallback = true;
      if (btn) btn.disabled = false;
      HTMLFormElement.prototype.submit.call(form);
    }
    var timer = setTimeout(fallback, 12000);

    fetch(EP, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(data) })
      .then(function (r) { return r.json(); })
      .then(function (j) {
        if (done) return;
        if (!j || !j.ok) { clearTimeout(timer); fallback(); return; }
        done = true;
        clearTimeout(timer);
        form.__fmBusy = false;
        form.reset();
        if (btn) { btn.disabled = false; if (btn.tagName === 'BUTTON') btn.textContent = '신청 완료'; }
        msg(form, '상담 신청이 접수되었습니다. 확인 후 남겨 주신 연락처로 연락드리겠습니다.', true);
        setTimeout(function () { if (btn && btn.tagName === 'BUTTON') btn.textContent = label; }, 5000);
      })
      .catch(function () { clearTimeout(timer); fallback(); });
  });
})();
