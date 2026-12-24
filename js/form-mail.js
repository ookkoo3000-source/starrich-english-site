/* 상담폼 메일 전송 (2026-12-24): 상담 신청을 Google Apps Script를 거쳐 ookkoo12@naver.com 으로 바로 보냅니다.
   페이지 이동 없이 1~2초 안에 접수 완료 문구를 보여 줍니다.
   Apps Script가 응답하지 않을 때만 기존 FormSubmit 전송으로 넘어갑니다. */
(function () {
  if (window.__fm) return;
  window.__fm = 1;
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
