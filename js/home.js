/* 인터튜터 프리미엄 홈페이지 스크립트 (index.html 전용) */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* 모바일 메뉴 */
  var nav = $('#nav');
  $$('#nav a').forEach(function (a) { a.addEventListener('click', function () { nav.classList.remove('open'); }); });

  /* 국가·지역 모두 펼치기/접기 */
  var toggle = $('#toggle-regions');
  var groups = $$('.region-group');
  if (toggle && groups.length) {
    toggle.addEventListener('click', function () {
      var expand = groups.some(function (g) { return !g.open; });
      groups.forEach(function (g) { g.open = expand; });
      toggle.textContent = expand ? '모두 접기 −' : '모두 펼치기 +';
    });
    groups.forEach(function (g) {
      g.addEventListener('toggle', function () {
        toggle.textContent = groups.every(function (x) { return x.open; }) ? '모두 접기 −' : '모두 펼치기 +';
      });
    });
  }

  /* 수업료 계산기: 값은 #tuition[data-tuition] (data/tuition.json 에서 빌드 시 주입) */
  var root = $('#tuition');
  if (root) {
    var cfg = JSON.parse(root.getAttribute('data-tuition'));
    var fmt = function (n) { return n.toLocaleString('ko-KR'); };
    var calc = function () {
      var f = +$('[name="tuition-frequency"]:checked', root).value;
      var d = +$('[name="tuition-duration"]:checked', root).value;
      $$('.plan', root).forEach(function (p) {
        var m = +p.getAttribute('data-months');
        var plan = cfg.plans.filter(function (x) { return x.months === m; })[0];
        var base = f * d * cfg.rate_per_minute * cfg.weeks_per_month * m;
        var price = Math.round(base * (1 - plan.discount));
        $('[data-sessions]', p).textContent = f * cfg.weeks_per_month * m;
        $('[data-original]', p).textContent = plan.discount ? fmt(base) + '원' : '';
        $('[data-price]', p).textContent = fmt(price);
        $('[data-saving]', p).textContent = plan.discount
          ? Math.round(plan.discount * 100) + '% 할인 · ' + fmt(base - price) + '원 절약' : '기본 수업료';
      });
    };
    root.addEventListener('change', calc);
    calc();
    window.__tuitionCalc = calc;

    /* 선택한 과정을 상담폼의 숨은 필드로 전달 */
    var pick = $('#plan-pick');
    $$('[data-plan-select]', root).forEach(function (a) {
      a.addEventListener('click', function () {
        if (!pick) return;
        var m = a.getAttribute('data-plan-select');
        var f = $('[name="tuition-frequency"]:checked', root).value;
        var d = $('[name="tuition-duration"]:checked', root).value;
        pick.value = m + '개월 과정 · 주 ' + f + '회 ' + d + '분 (상담 희망 구성, 확정 아님)';
      });
    });
  }

  /* 상담폼: 전송 중 중복 클릭 방지 (전송 자체는 form action=FormSubmit 기본 동작) */
  var form = $('#consult-form');
  if (form) {
    form.addEventListener('submit', function () {
      var b = $('button[type="submit"]', form);
      if (b) { b.disabled = true; b.textContent = '전송 중…'; }
    });
  }
})();
