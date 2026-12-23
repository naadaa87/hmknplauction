# -*- coding: utf-8 -*-
"""
회원 페이지 생성 — 회원가입 / 로그인 / 마이페이지

기존 HTML(contact.html)에서 머리말·꼬리말을 그대로 떼어내 쓰기 때문에,
사이트 디자인이나 메뉴가 바뀌어도 이 스크립트를 다시 돌리면 자동으로 맞춰집니다.
(hmksite.py 의 build_*.py 와 달리 기존 페이지를 덮어쓰지 않습니다.)

    python3 build_auth.py
"""
import io, os, re

OUT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://hmknplauction.pages.dev"


def read(name):
    with io.open(os.path.join(OUT, name), encoding="utf-8") as f:
        return f.read()


src = read("contact.html")
HEADER = src[src.index("<body>") + len("<body>"):src.index('<main id="main">')]
FOOTER = src[src.index("</main>") + len("</main>"):]

# contact.html 에서 떼어 왔으므로 '상담문의' 메뉴가 활성 상태로 남아 있습니다. 해제합니다.
HEADER = HEADER.replace('<li class="nav__i is-on">', '<li class="nav__i">')

# 머리말에 로그인/회원가입 링크 넣기 (patch_site.py 가 전 페이지에 적용하는 것과 동일)
AUTH_PC = (
    '<div class="hd__auth" id="hdAuth">'
    '<a href="login.html">로그인</a><a href="signup.html">회원가입</a></div>'
)


def head(title, desc, page, noindex=False):
    robots = '<meta name="robots" content="noindex, nofollow">' if noindex \
        else '<meta name="robots" content="index, follow">'
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | HMK대부 · 에이치엠케이엠엔엘대부(주)</title>
<meta name="description" content="{desc}">
<meta name="author" content="에이치엠케이엠엔엘대부 주식회사">
{robots}
<meta property="og:type" content="website">
<meta property="og:site_name" content="HMK대부">
<meta property="og:title" content="{title} | HMK대부">
<meta property="og:description" content="{desc}">
<meta property="og:locale" content="ko_KR">
<meta property="og:url" content="{SITE}/{page}">
<link rel="canonical" href="{SITE}/{page}">
<link rel="icon" href="assets/img/hmk-mark.png">
<link rel="stylesheet" href="assets/css/style.css">
<link rel="stylesheet" href="assets/css/auth.css?v=20261223a">
</head>
<body>
<a class="skip" href="#main" style="position:absolute;left:-9999px">본문 바로가기</a>
"""


def page_hero(crumb, title, desc):
    return f"""
<section class="ph">
  <div class="wrap">
    <p class="crumb"><a href="index.html">HOME</a> <span>/</span> {crumb}</p>
    <h1>{title}</h1>
    <p>{desc}</p>
  </div>
</section>
"""


def build(filename, title, desc, body, noindex=False):
    html = head(title, desc, filename, noindex) + HEADER + '<main id="main">' + body + "</main>" + FOOTER
    html = html.replace("<!--AUTH-SLOT-->", AUTH_PC)
    with io.open(os.path.join(OUT, filename), "w", encoding="utf-8") as f:
        f.write(html)
    print("  ✓", filename)


# ════════════════════════════════════════════════════════════════
#  회원가입
# ════════════════════════════════════════════════════════════════
INTERESTS = ["부동산 경매", "공매", "NPL 부실채권", "특수물건 권리분석",
             "담보대출", "경락잔금대출", "채권 매각"]
chk = "".join(
    f'<label class="chk"><input type="checkbox" name="interest" value="{t}"><span>{t}</span></label>'
    for t in INTERESTS)

body = page_hero("회원가입", "회원가입", """물건 검토 요청과 상담 진행 상황을 한자리에서 확인하실 수 있습니다.
    가입은 무료이며, 가입만으로 대출이 신청되지는 않습니다.""") + f"""
<section class="sec">
 <div class="wrap authwrap">
  <div class="authmain">
    <form class="form" id="signupForm" novalidate>
      <h2 class="h3" style="margin-bottom:6px">회원 정보 입력</h2>
      <p style="font-size:15px;color:var(--muted);margin-bottom:26px">* 표시는 필수 입력 항목입니다.</p>
      <div class="msg" id="suMsg" role="status" aria-live="polite"></div>

      <div class="field">
        <label class="lbl">회원 유형 <i>*</i></label>
        <div class="radios">
          <label class="rad"><input type="radio" name="mtype" value="individual" checked><span>개인</span></label>
          <label class="rad"><input type="radio" name="mtype" value="corporate"><span>법인 · 사업자</span></label>
        </div>
      </div>

      <div class="field--row">
        <div class="field"><label class="lbl" for="suName">성함 <i>*</i></label>
          <input id="suName" name="name" type="text" required autocomplete="name"></div>
        <div class="field"><label class="lbl" for="suPhone">연락처 <i>*</i></label>
          <input id="suPhone" name="phone" type="tel" required placeholder="010-0000-0000" autocomplete="tel"></div>
      </div>

      <div class="corp" id="corpBox" hidden>
        <div class="field--row">
          <div class="field"><label class="lbl" for="suCo">법인명 · 상호</label>
            <input id="suCo" type="text" autocomplete="organization"></div>
          <div class="field"><label class="lbl" for="suBiz">사업자등록번호</label>
            <input id="suBiz" type="text" placeholder="000-00-00000"></div>
        </div>
      </div>

      <div class="field"><label class="lbl" for="suEmail">이메일 <i>*</i></label>
        <input id="suEmail" name="email" type="email" required autocomplete="username"
               placeholder="로그인 아이디로 사용됩니다"></div>

      <div class="field--row">
        <div class="field"><label class="lbl" for="suPw">비밀번호 <i>*</i></label>
          <input id="suPw" type="password" required minlength="8" autocomplete="new-password"
                 placeholder="8자 이상">
          <p class="hint" id="pwHint">영문·숫자를 섞어 8자 이상으로 설정해 주세요.</p></div>
        <div class="field"><label class="lbl" for="suPw2">비밀번호 확인 <i>*</i></label>
          <input id="suPw2" type="password" required autocomplete="new-password">
          <p class="hint" id="pw2Hint"></p></div>
      </div>

      <div class="field">
        <label class="lbl">관심 분야 <span class="opt">(복수 선택 가능)</span></label>
        <div class="chks">{chk}</div>
      </div>

      <div class="field--row">
        <div class="field"><label class="lbl" for="suRegion">주요 활동 지역</label>
          <select id="suRegion">
            <option value="">선택 안 함</option>
            <option>서울</option><option>경기</option><option>인천</option><option>강원</option>
            <option>대전·충청</option><option>대구·경북</option><option>부산·울산·경남</option>
            <option>광주·전라</option><option>제주</option><option>전국</option>
          </select></div>
        <div class="field"><label class="lbl" for="suExp">경매·NPL 경험</label>
          <select id="suExp">
            <option value="">선택 안 함</option>
            <option value="none">경험 없음</option>
            <option value="under1">1년 미만</option>
            <option value="1to3">1~3년</option>
            <option value="over3">3년 이상</option>
          </select></div>
      </div>

      <div class="agreebox">
        <label class="agree">
          <input type="checkbox" id="agAll">
          <span><b>아래 내용에 모두 동의합니다.</b></span>
        </label>
        <hr class="agreeline">
        <label class="agree">
          <input type="checkbox" id="agPrivacy" required>
          <span><b>[필수]</b> 개인정보 수집·이용에 동의합니다.
          수집 항목은 성함·연락처·이메일·관심분야이며, 회원 관리와 상담 응대 목적으로만 사용합니다.
          보유 기간은 회원 탈퇴 시까지이고, 관계 법령에 따라 보존이 필요한 경우 그 기간을 따릅니다.
          동의를 거부하실 수 있으나 이 경우 회원가입이 제한됩니다.
          자세한 내용은 <a href="privacy.html" target="_blank">개인정보처리방침</a>을 확인해 주세요.</span>
        </label>
        <label class="agree">
          <input type="checkbox" id="agTerms" required>
          <span><b>[필수]</b> <a href="terms.html" target="_blank">이용약관</a>에 동의합니다.</span>
        </label>
        <label class="agree">
          <input type="checkbox" id="agMkt">
          <span><b>[선택]</b> 물건 정보와 공지 수신에 동의합니다. 동의하지 않으셔도 가입과 상담 이용에는
          제한이 없습니다.</span>
        </label>
      </div>

      <button class="btn btn--primary" type="submit" id="suBtn" style="width:100%">회원가입</button>
      <p class="formnote" style="text-align:center">
        이미 계정이 있으신가요? <a href="login.html" class="ulink">로그인</a></p>
    </form>
  </div>

  <aside class="authside">
    <div class="callout">
      <h4>가입하시면</h4>
      <ul class="ticks" style="margin-top:14px">
        <li>신청하신 상담의 진행 상태를 직접 확인하실 수 있습니다.</li>
        <li>상담 신청서에 성함·연락처가 자동으로 채워집니다.</li>
        <li>지난 문의 내역을 한자리에서 보실 수 있습니다.</li>
      </ul>
    </div>
    <div class="callout callout--warn" style="margin-top:16px">
      <h4>가입 전에 알아두실 점</h4>
      <p>회원가입은 대출 신청이 아니며, 가입만으로 심사가 진행되거나 승인이 결정되지 않습니다.
      실제 조건은 담보 평가와 상환 능력 심사 결과에 따라 정해집니다.</p>
      <p style="margin-top:10px">저희는 대출과 관련해 보증금·수수료·공증비 등 어떤 명목의 돈도
      먼저 받지 않습니다.</p>
    </div>
  </aside>
 </div>
</section>

"""
build("signup.html", "회원가입",
      "HMK대부 회원가입. 경매·공매·NPL 물건 상담 진행 상황을 직접 확인하실 수 있습니다.", body)


# ════════════════════════════════════════════════════════════════
#  로그인
# ════════════════════════════════════════════════════════════════
body = page_hero("로그인", "로그인", "가입하실 때 사용하신 이메일로 로그인해 주세요.") + """
<section class="sec">
 <div class="wrap">
  <div class="authnarrow">
    <form class="form" id="loginForm" novalidate>
      <h2 class="h3" style="margin-bottom:22px">로그인</h2>
      <div class="msg" id="liMsg" role="status" aria-live="polite"></div>
      <div class="field"><label class="lbl" for="liEmail">이메일</label>
        <input id="liEmail" type="email" required autocomplete="username"></div>
      <div class="field"><label class="lbl" for="liPw">비밀번호</label>
        <input id="liPw" type="password" required autocomplete="current-password"></div>
      <button class="btn btn--primary" type="submit" id="liBtn" style="width:100%">로그인</button>
      <p class="formnote" style="text-align:center">
        아직 회원이 아니신가요? <a href="signup.html" class="ulink">회원가입</a></p>
      <p class="formnote" style="border-top:1px solid var(--line-2);padding-top:14px">
        비밀번호가 기억나지 않으시면 대표전화 <b>1555-5335</b> 로 연락 주시기 바랍니다.
        본인 확인 후 재설정을 도와드립니다.</p>
    </form>
  </div>
 </div>
</section>

"""
build("login.html", "로그인", "HMK대부 회원 로그인 페이지입니다.", body)


# ════════════════════════════════════════════════════════════════
#  마이페이지
# ════════════════════════════════════════════════════════════════
body = page_hero("마이페이지", "마이페이지", "신청하신 상담의 진행 상황과 회원 정보를 확인하실 수 있습니다.") + """
<section class="sec">
 <div class="wrap">
  <div id="mpGate" class="authnarrow" style="display:none">
    <div class="callout">
      <h4>로그인이 필요합니다</h4>
      <p>마이페이지는 로그인 후 이용하실 수 있습니다.</p>
      <div class="btn-row mt-s">
        <a class="btn btn--primary" href="login.html">로그인</a>
        <a class="btn btn--ghost" href="signup.html">회원가입</a>
      </div>
    </div>
  </div>

  <div id="mpBody" style="display:none">
    <div class="mphead">
      <div>
        <p class="eyebrow">My page</p>
        <h2 class="h2"><span id="mpName">—</span> 님</h2>
        <p class="lead mt-s" id="mpMeta"></p>
      </div>
      <div class="btn-row">
        <a class="btn btn--primary" href="contact.html">새 상담 신청</a>
        <button class="btn btn--ghost" id="mpOut" type="button">로그아웃</button>
      </div>
    </div>

    <div class="mpgrid">
      <div>
        <div class="card">
          <h3 class="h3" style="margin-bottom:4px">상담 신청 내역</h3>
          <p style="font-size:15px;color:var(--muted);margin-bottom:18px">
            진행 상태는 담당자가 확인하는 대로 갱신됩니다.</p>
          <div id="mpList"><p class="formnote">불러오는 중…</p></div>
        </div>
      </div>

      <aside>
        <div class="card">
          <h3 class="h3" style="margin-bottom:18px">회원 정보 수정</h3>
          <div class="msg" id="mpMsg" role="status" aria-live="polite"></div>
          <form id="mpForm">
            <div class="field"><label class="lbl" for="mpF1">성함</label>
              <input id="mpF1" type="text"></div>
            <div class="field"><label class="lbl" for="mpF2">연락처</label>
              <input id="mpF2" type="tel" placeholder="010-0000-0000"></div>
            <div class="field"><label class="lbl" for="mpF3">주요 활동 지역</label>
              <select id="mpF3">
                <option value="">선택 안 함</option>
                <option>서울</option><option>경기</option><option>인천</option><option>강원</option>
                <option>대전·충청</option><option>대구·경북</option><option>부산·울산·경남</option>
                <option>광주·전라</option><option>제주</option><option>전국</option>
              </select></div>
            <label class="agree" style="margin-bottom:16px">
              <input type="checkbox" id="mpMkt">
              <span>물건 정보와 공지 수신에 동의합니다.</span></label>
            <button class="btn btn--navy" type="submit" style="width:100%">저장</button>
          </form>
        </div>

        <div class="card" style="margin-top:16px">
          <h3 class="h3" style="margin-bottom:18px">비밀번호 변경</h3>
          <div class="msg" id="pwMsg" role="status" aria-live="polite"></div>
          <form id="pwForm">
            <div class="field"><label class="lbl" for="pwA">현재 비밀번호</label>
              <input id="pwA" type="password" autocomplete="current-password"></div>
            <div class="field"><label class="lbl" for="pwB">새 비밀번호 (8자 이상)</label>
              <input id="pwB" type="password" minlength="8" autocomplete="new-password"></div>
            <button class="btn btn--ghost" type="submit" style="width:100%">변경</button>
          </form>
        </div>
      </aside>
    </div>
  </div>
 </div>
</section>

"""
build("mypage.html", "마이페이지", "HMK대부 회원 마이페이지입니다.", body, noindex=True)

print("\n회원 페이지 생성이 끝났습니다.")
