/* HMK대부 · 공용 스크립트 */
(function () {
  'use strict';

  /* ---- 모바일 메뉴 ---- */
  var burger = document.querySelector('.burger');
  var mnav = document.querySelector('.mnav');
  var closeBtn = document.querySelector('.mnav__close');

  function openNav() {
    if (!mnav) return;
    mnav.classList.add('is-open');
    document.body.style.overflow = 'hidden';
    if (closeBtn) closeBtn.focus();
  }
  function closeNav() {
    if (!mnav) return;
    mnav.classList.remove('is-open');
    document.body.style.overflow = '';
    if (burger) burger.focus();
  }
  if (burger) burger.addEventListener('click', openNav);
  if (closeBtn) closeBtn.addEventListener('click', closeNav);
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && mnav && mnav.classList.contains('is-open')) closeNav();
  });

  /* ---- 아코디언(FAQ) ---- */
  document.querySelectorAll('.acc__q').forEach(function (q) {
    q.setAttribute('aria-expanded', 'false');
    q.addEventListener('click', function () {
      var item = q.closest('.acc__i');
      var open = item.classList.toggle('is-open');
      q.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });

  /* ---- 스크롤 리빌 ---- */
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var targets = document.querySelectorAll('.rv');
  if (reduce || !('IntersectionObserver' in window)) {
    targets.forEach(function (el) { el.classList.add('is-in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add('is-in');
          io.unobserve(en.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -8% 0px' });
    targets.forEach(function (el, i) {
      el.style.transitionDelay = (Math.min(i % 4, 3) * 70) + 'ms';
      io.observe(el);
    });
  }

  /* ---- 상담 신청 폼 ---- */
  var form = document.getElementById('consultForm');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var agree = form.querySelector('#agree');
      var msg = document.getElementById('formMsg');
      if (agree && !agree.checked) {
        msg.textContent = '개인정보 수집·이용에 동의해 주세요.';
        msg.style.color = '#C25517';
        agree.focus();
        return;
      }
      /* 실제 접수 연동 전 임시 안내입니다. 폼 전송 방식이 정해지면 이 부분을 교체하세요. */
      msg.textContent = '상담 신청이 접수되었습니다. 영업일 기준 1일 이내에 연락드리겠습니다.';
      msg.style.color = '#1C2A4F';
      form.reset();
    });
  }

  /* ---- 현재 연도 ---- */
  document.querySelectorAll('[data-year]').forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });
})();
