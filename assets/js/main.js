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

  /* ---- 상담 신청 폼 ----
     접수 처리는 assets/js/auth.js 가 맡습니다 (실제 서버로 전송).
     예전 임시 안내용 처리는 중복 실행되어 입력값을 지우는 문제가 있어 제거했습니다. */

  /* ---- 현재 연도 ---- */
  document.querySelectorAll('[data-year]').forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });
})();
