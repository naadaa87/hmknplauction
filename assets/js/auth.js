/* =====================================================================
   HMK대부 — 회원 기능 (회원가입 / 로그인 / 마이페이지 / 상담폼 연동)
   모든 페이지에서 불러도 안전합니다. 해당 요소가 없으면 그냥 넘어갑니다.
   ===================================================================== */
(function () {
'use strict';

var $ = function (s, r) { return (r || document).querySelector(s); };
var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

function esc(s) {
  return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
    return ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c];
  });
}

/* ── 통신 ──────────────────────────────────────────────────── */
function api(path, opts) {
  var o = opts || {};
  o.headers = { 'content-type': 'application/json' };
  o.credentials = 'same-origin';
  if (o.body && typeof o.body !== 'string') o.body = JSON.stringify(o.body);
  return fetch('/api' + path, o)
    .then(function (r) { return r.json().catch(function () { return { ok: false, message: '서버 응답을 읽지 못했습니다.' }; }); })
    .catch(function () { return { ok: false, message: '연결에 실패했습니다. 잠시 후 다시 시도해 주세요.' }; });
}

function say(sel, text, kind) {
  var n = $(sel); if (!n) return;
  n.textContent = text;
  n.className = 'msg on ' + (kind || 'err');
  n.scrollIntoView({ block: 'center', behavior: 'smooth' });
  if (kind === 'ok') setTimeout(function () { n.className = 'msg'; }, 3500);
}

function busy(btn, on, label) {
  if (!btn) return;
  btn.disabled = on;
  if (on) { btn.dataset.t = btn.textContent; btn.textContent = label || '처리 중…'; }
  else if (btn.dataset.t) btn.textContent = btn.dataset.t;
}

/* ── 공통 표기 ─────────────────────────────────────────────── */
var STAT = {
  new: ['접수됨', 's-new'], contacted: ['연락 완료', 's-contacted'],
  reviewing: ['검토 중', 's-reviewing'], proposed: ['조건 안내', 's-proposed'],
  executed: ['실행 완료', 's-executed'], rejected: ['검토 종료', 's-rejected'],
  dropped: ['중단', 's-dropped'],
};
function ymd(s) {
  if (!s) return '-';
  var d = new Date(String(s).replace(' ', 'T') + (String(s).indexOf('Z') > -1 ? '' : 'Z'));
  if (isNaN(d)) return esc(s);
  var k = new Date(d.getTime() + 9 * 3600000);
  var p = function (n) { return ('0' + n).slice(-2); };
  return k.getUTCFullYear() + '.' + p(k.getUTCMonth() + 1) + '.' + p(k.getUTCDate());
}
var phoneOK = function (v) { return /^0\d{1,2}-?\d{3,4}-?\d{4}$/.test(String(v).replace(/\s/g, '')); };
var mailOK = function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v); };

/* 연락처 자동 하이픈 */
$$('input[type=tel]').forEach(function (el) {
  el.addEventListener('input', function () {
    var v = el.value.replace(/\D/g, '').slice(0, 11);
    if (v.length > 7) el.value = v.slice(0, 3) + '-' + v.slice(3, v.length - 4) + '-' + v.slice(-4);
    else if (v.length > 3) el.value = v.slice(0, 3) + '-' + v.slice(3);
    else el.value = v;
  });
});

/* ── 머리말 로그인 상태 ────────────────────────────────────── */
var ME = null;
function paintHeader() {
  var pc = $('#hdAuth');
  if (pc) {
    pc.innerHTML = ME
      ? '<a href="mypage.html" class="me">' + esc(ME.name) + ' 님</a><button type="button" id="hdOut">로그아웃</button>'
      : '<a href="login.html">로그인</a><a href="signup.html">회원가입</a>';
  }
  var mb = $('#mnavAuth');
  if (mb) {
    mb.innerHTML = ME
      ? '<a href="mypage.html" class="pri">마이페이지</a><button type="button" id="mnOut">로그아웃</button>'
      : '<a href="login.html">로그인</a><a href="signup.html" class="pri">회원가입</a>';
  }
  var out = function () {
    api('/auth/logout', { method: 'POST' }).then(function () {
      location.href = /mypage/.test(location.pathname) ? 'index.html' : location.pathname;
    });
  };
  if ($('#hdOut')) $('#hdOut').onclick = out;
  if ($('#mnOut')) $('#mnOut').onclick = out;
}

/* ── 방문 기록 (KPI 유입 분석) ─────────────────────────────── */
function visitorId() {
  try {
    var m = document.cookie.match(/(?:^|;\s*)hmk_v=([^;]+)/);
    if (m) return m[1];
    var id = (Date.now().toString(36) + Math.random().toString(36).slice(2, 8));
    document.cookie = 'hmk_v=' + id + '; path=/; max-age=31536000; SameSite=Lax';
    return id;
  } catch (e) { return ''; }
}
function track(kind, meta) {
  api('/track', { method: 'POST', body: {
    kind: kind, path: location.pathname, referrer: document.referrer,
    visitor: visitorId(), meta: meta || '',
  } });
}

/* ── 회원가입 ──────────────────────────────────────────────── */
var suForm = $('#signupForm');
if (suForm) {
  /* 법인 선택 시 추가 입력 */
  $$('input[name=mtype]').forEach(function (r) {
    r.addEventListener('change', function () {
      $('#corpBox').hidden = ($$('input[name=mtype]').filter(function (x) { return x.checked; })[0].value !== 'corporate');
    });
  });

  /* 전체 동의 */
  var ags = ['#agPrivacy', '#agTerms', '#agMkt'];
  $('#agAll').addEventListener('change', function () {
    ags.forEach(function (s) { $(s).checked = $('#agAll').checked; });
  });
  ags.forEach(function (s) {
    $(s).addEventListener('change', function () {
      $('#agAll').checked = ags.every(function (x) { return $(x).checked; });
    });
  });

  /* 비밀번호 확인 */
  function pwCheck() {
    var a = $('#suPw').value, b = $('#suPw2').value, h = $('#pw2Hint');
    if (!b) { h.textContent = ''; h.className = 'hint'; $('#suPw2').className = ''; return; }
    if (a === b) { h.textContent = '비밀번호가 일치합니다.'; h.className = 'hint good'; $('#suPw2').className = 'good'; }
    else { h.textContent = '비밀번호가 일치하지 않습니다.'; h.className = 'hint bad'; $('#suPw2').className = 'bad'; }
  }
  $('#suPw').addEventListener('input', pwCheck);
  $('#suPw2').addEventListener('input', pwCheck);
  $('#suPw').addEventListener('input', function () {
    var v = $('#suPw').value, h = $('#pwHint');
    if (!v) { h.textContent = '영문·숫자를 섞어 8자 이상으로 설정해 주세요.'; h.className = 'hint'; return; }
    if (v.length < 8) { h.textContent = '8자 이상이어야 합니다.'; h.className = 'hint bad'; }
    else if (!/[a-zA-Z]/.test(v) || !/\d/.test(v)) { h.textContent = '영문과 숫자를 함께 쓰시면 더 안전합니다.'; h.className = 'hint'; }
    else { h.textContent = '사용하실 수 있습니다.'; h.className = 'hint good'; }
  });

  suForm.addEventListener('submit', function (e) {
    e.preventDefault();
    var name = $('#suName').value.trim(), phone = $('#suPhone').value.trim();
    var email = $('#suEmail').value.trim(), pw = $('#suPw').value, pw2 = $('#suPw2').value;

    if (!name) return say('#suMsg', '성함을 입력해 주세요.');
    if (!phoneOK(phone)) return say('#suMsg', '연락처 형식을 확인해 주세요. 예) 010-0000-0000');
    if (!mailOK(email)) return say('#suMsg', '이메일 형식을 확인해 주세요.');
    if (pw.length < 8) return say('#suMsg', '비밀번호는 8자 이상으로 설정해 주세요.');
    if (pw !== pw2) return say('#suMsg', '비밀번호가 일치하지 않습니다.');
    if (!$('#agPrivacy').checked) return say('#suMsg', '개인정보 수집·이용에 동의해 주셔야 가입이 가능합니다.');
    if (!$('#agTerms').checked) return say('#suMsg', '이용약관에 동의해 주셔야 가입이 가능합니다.');

    var mtype = $$('input[name=mtype]').filter(function (x) { return x.checked; })[0].value;
    busy($('#suBtn'), true, '가입 처리 중…');
    api('/auth/signup', { method: 'POST', body: {
      name: name, phone: phone, email: email, password: pw,
      member_type: mtype,
      company: mtype === 'corporate' ? $('#suCo').value.trim() : '',
      biz_no: mtype === 'corporate' ? $('#suBiz').value.trim() : '',
      interest: $$('input[name=interest]:checked').map(function (x) { return x.value; }),
      region: $('#suRegion').value, experience: $('#suExp').value,
      referrer: document.referrer,
      agree_privacy: true, agree_marketing: $('#agMkt').checked,
    } }).then(function (r) {
      busy($('#suBtn'), false);
      if (r.ok) {
        say('#suMsg', '가입이 완료되었습니다. 마이페이지로 이동합니다.', 'ok');
        setTimeout(function () { location.href = 'mypage.html'; }, 900);
      } else say('#suMsg', r.message || '가입에 실패했습니다.');
    });
  });
}

/* ── 로그인 ────────────────────────────────────────────────── */
var liForm = $('#loginForm');
if (liForm) {
  liForm.addEventListener('submit', function (e) {
    e.preventDefault();
    var email = $('#liEmail').value.trim(), pw = $('#liPw').value;
    if (!mailOK(email)) return say('#liMsg', '이메일 형식을 확인해 주세요.');
    if (!pw) return say('#liMsg', '비밀번호를 입력해 주세요.');
    busy($('#liBtn'), true, '확인 중…');
    api('/auth/login', { method: 'POST', body: { email: email, password: pw } }).then(function (r) {
      busy($('#liBtn'), false);
      if (r.ok) {
        var back = new URLSearchParams(location.search).get('next');
        location.href = back && /^[a-z0-9\-]+\.html$/.test(back) ? back : 'mypage.html';
      } else say('#liMsg', r.message || '로그인에 실패했습니다.');
    });
  });
}

/* ── 마이페이지 ────────────────────────────────────────────── */
function initMypage() {
  if (!$('#mpBody')) return;
  if (!ME) { $('#mpGate').style.display = ''; return; }
  $('#mpBody').style.display = '';
  $('#mpName').textContent = ME.name;
  $('#mpMeta').textContent = ME.email + ' · ' + ME.phone +
    ' · ' + ymd(ME.created_at) + ' 가입' + (ME.company ? ' · ' + ME.company : '');
  $('#mpF1').value = ME.name;
  $('#mpF2').value = ME.phone;

  api('/auth/consults').then(function (r) {
    var box = $('#mpList');
    if (!r.ok) { box.innerHTML = '<p class="formnote">내역을 불러오지 못했습니다.</p>'; return; }
    if (!r.items.length) {
      box.innerHTML = '<div class="callout"><h4>아직 신청하신 상담이 없습니다</h4>' +
        '<p>물건 자료를 보내 주시면 검토 가능 여부부터 알려드립니다.</p>' +
        '<div class="btn-row mt-s"><a class="btn btn--primary" href="contact.html">상담 신청하기</a></div></div>';
      return;
    }
    box.innerHTML = r.items.map(function (c) {
      var s = STAT[c.status] || ['진행 중', 's-dropped'];
      return '<div class="mpitem"><div class="mpitem__t">' +
        '<b>' + esc(c.type) + '</b>' +
        '<span class="stat ' + s[1] + '">' + s[0] + '</span>' +
        '<time>' + ymd(c.created_at) + '</time></div>' +
        '<dl>' +
        '<dt>사건번호</dt><dd>' + esc(c.case_no || '-') + '</dd>' +
        '<dt>소재지</dt><dd>' + esc(c.property_addr || '-') + '</dd>' +
        '</dl></div>';
    }).join('');
  });

  $('#mpForm').addEventListener('submit', function (e) {
    e.preventDefault();
    var ph = $('#mpF2').value.trim();
    if (ph && !phoneOK(ph)) return say('#mpMsg', '연락처 형식을 확인해 주세요.');
    api('/auth/profile', { method: 'POST', body: {
      name: $('#mpF1').value.trim(), phone: ph, region: $('#mpF3').value,
      agree_marketing: $('#mpMkt').checked,
    } }).then(function (r) {
      if (r.ok) say('#mpMsg', '저장했습니다.', 'ok');
      else say('#mpMsg', r.message);
    });
  });

  $('#pwForm').addEventListener('submit', function (e) {
    e.preventDefault();
    if ($('#pwB').value.length < 8) return say('#pwMsg', '새 비밀번호는 8자 이상으로 설정해 주세요.');
    api('/auth/password', { method: 'POST', body: { current: $('#pwA').value, next: $('#pwB').value } })
      .then(function (r) {
        if (r.ok) { $('#pwForm').reset(); say('#pwMsg', '비밀번호를 변경했습니다.', 'ok'); }
        else say('#pwMsg', r.message);
      });
  });

  $('#mpOut').onclick = function () {
    api('/auth/logout', { method: 'POST' }).then(function () { location.href = 'index.html'; });
  };
}

/* ── 상담 신청 폼 (contact.html) ───────────────────────────── */
var cForm = $('#consultForm');
if (cForm) {
  var started = false;
  cForm.addEventListener('input', function () {
    if (!started) { started = true; track('form_start'); }
  }, { once: false });

  cForm.addEventListener('submit', function (e) {
    e.preventDefault();
    var btn = cForm.querySelector('button[type=submit]');
    var name = $('#name').value.trim(), phone = $('#phone').value.trim(), type = $('#type').value;

    if (!name) return say('#formMsg', '성함을 입력해 주세요.');
    if (!phoneOK(phone)) return say('#formMsg', '연락처 형식을 확인해 주세요. 예) 010-0000-0000');
    if (!type) return say('#formMsg', '문의 유형을 선택해 주세요.');
    if (!$('#agree').checked) return say('#formMsg', '개인정보 수집·이용에 동의해 주세요.');

    busy(btn, true, '접수 중…');
    api('/consult', { method: 'POST', body: {
      name: name, phone: phone, type: type,
      case_no: $('#case') ? $('#case').value.trim() : '',
      property_addr: $('#addr') ? $('#addr').value.trim() : '',
      message: $('#msg') ? $('#msg').value.trim() : '',
      website: $('#website') ? $('#website').value : '',
      agree: true, referrer: document.referrer, landing_page: location.pathname,
    } }).then(function (r) {
      busy(btn, false);
      if (r.ok) {
        track('form_submit', type);
        cForm.reset();
        say('#formMsg', ME
          ? '상담 신청이 접수되었습니다. 영업일 기준 1일 이내에 연락드리겠습니다. 진행 상황은 마이페이지에서 확인하실 수 있습니다.'
          : '상담 신청이 접수되었습니다. 영업일 기준 1일 이내에 연락드리겠습니다.', 'ok');
      } else say('#formMsg', r.message || '접수에 실패했습니다. 대표전화로 연락 주시기 바랍니다.');
    });
  });
}

/* ── 공지사항 (관리자에서 등록한 내용) ────────────────────── */
var noticeBox = $('#noticeList');
if (noticeBox) {
  api('/notices').then(function (r) {
    if (!r || !r.ok || !r.items || !r.items.length) return;   // 없으면 기존 목록 유지
    noticeBox.innerHTML = r.items.map(function (n) {
      var tag = n.category === '중요' ? '<span class="tag">중요</span>'
                                      : '<span class="tag tag--navy">공지</span>';
      return '<li><div><b>' + tag + esc(n.title) + '</b>' +
        (n.body ? '<p>' + esc(n.body) + '</p>' : '') +
        '</div><time>' + esc(String(n.posted_at || '').slice(0, 10)) + '</time></li>';
    }).join('');
  });
}

/* ── 시작 ──────────────────────────────────────────────────── */
api('/auth/me').then(function (r) {
  ME = (r && r.ok && r.member) ? r.member : null;
  paintHeader();
  initMypage();
  /* 로그인 상태면 상담 폼을 미리 채워 둡니다 */
  if (ME && cForm) {
    if ($('#name') && !$('#name').value) $('#name').value = ME.name;
    if ($('#phone') && !$('#phone').value) $('#phone').value = ME.phone;
  }
});
track('pageview');
})();
