# -*- coding: utf-8 -*-
"""
기존 페이지에 회원 기능 연동 — 되풀이해서 돌려도 안전합니다.

하는 일
  1) 모든 페이지 머리말에 로그인 / 회원가입 링크 자리 추가
  2) 모바일 메뉴에도 같은 링크 추가
  3) auth.css · auth.js 연결
  4) 상담 신청 폼에 스팸 차단용 숨김 항목 추가
  5) 공지사항 목록을 관리자에서 등록한 내용으로 바꾸도록 표시
  6) robots.txt 에 관리자·마이페이지 차단 규칙 추가
  7) sitemap.xml 에 회원가입·로그인 추가

    python3 patch_site.py
"""
import io, os, re, glob

OUT = os.path.dirname(os.path.abspath(__file__))
VER = "20261223a"
SITE = "https://hmknplauction.pages.dev"

SKIP = {"admin.html"}                       # 관리자 페이지는 건드리지 않음

AUTH_CSS = f'<link rel="stylesheet" href="/assets/css/auth.css?v={VER}">'
AUTH_JS = f'<script defer src="/assets/js/auth.js?v={VER}"></script>'
AUTH_PC = '<div class="hd__auth" id="hdAuth"><a href="login.html">로그인</a><a href="signup.html">회원가입</a></div>'
AUTH_MB = '<div class="mnav__auth" id="mnavAuth"><a href="login.html">로그인</a><a href="signup.html" class="pri">회원가입</a></div>'
HONEY = ('<div style="position:absolute;left:-9999px" aria-hidden="true">'
         '<label for="website">이 항목은 비워 두세요</label>'
         '<input type="text" id="website" name="website" tabindex="-1" autocomplete="off"></div>')


def read(p):
    with io.open(p, encoding="utf-8") as f:
        return f.read()


def write(p, s):
    with io.open(p, "w", encoding="utf-8") as f:
        f.write(s)


changed = []

for path in sorted(glob.glob(os.path.join(OUT, "*.html"))):
    name = os.path.basename(path)
    if name in SKIP:
        continue
    s = orig = read(path)

    # 1) auth.css — style.css 바로 뒤에 (경로를 상대/절대 둘 다 받습니다)
    if "auth.css" not in s:
        for anchor in ('<link rel="stylesheet" href="assets/css/style.css">',
                       '<link rel="stylesheet" href="/assets/css/style.css">'):
            if anchor in s:
                s = s.replace(anchor, anchor + "\n" + AUTH_CSS, 1)
                break
        else:                                   # style.css 를 못 찾으면 </head> 앞에
            s = s.replace("</head>", AUTH_CSS + "\n</head>", 1)

    # 2) auth.js — </body> 앞에
    if "auth.js" not in s:
        s = s.replace("</body>", AUTH_JS + "\n</body>", 1)

    # 3) PC 머리말 링크 — hd__cta 앞에
    if 'id="hdAuth"' not in s:
        s = s.replace('<div class="hd__cta">', AUTH_PC + '\n    <div class="hd__cta">', 1)

    # 4) 모바일 메뉴 링크 — mnav__foot 안 맨 위에
    if 'id="mnavAuth"' not in s:
        s = s.replace('<div class="mnav__foot">', '<div class="mnav__foot">\n    ' + AUTH_MB, 1)

    # 5) 상담 폼 스팸 차단 항목
    if 'id="consultForm"' in s and 'name="website"' not in s:
        s = s.replace('<button class="btn btn--primary" type="submit" style="width:100%">상담 신청하기</button>',
                      HONEY + '\n      <button class="btn btn--primary" type="submit" style="width:100%">상담 신청하기</button>', 1)

    # 6) 공지사항 — 관리자 등록 내용으로 바뀌도록 표시
    if name == "notice.html" and 'id="noticeList"' not in s:
        s = s.replace('<ul class="list rv">', '<ul class="list rv" id="noticeList">', 1)
        s = s.replace('<p class="formnote">게시글 관리가 필요하시면 이 목록을 그대로 두고 항목만 추가·삭제하시면 됩니다.</p>',
                      '<p class="formnote">공지사항은 관리자 화면에서 등록·삭제하실 수 있습니다. '
                      '등록된 공지가 있으면 위 목록이 자동으로 바뀝니다.</p>', 1)

    # 7) 개인정보처리방침 — 회원가입 수집 항목 추가
    if name == "privacy.html" and "회원가입 시:" not in s:
        s = s.replace(
            "<li>홈페이지 상담 신청 시: 성명, 연락처, 문의 내용, 물건 정보(사건번호·소재지)</li>",
            "<li>홈페이지 상담 신청 시: 성명, 연락처, 문의 내용, 물건 정보(사건번호·소재지)</li>\n"
            "  <li>회원가입 시: 성명, 연락처, 이메일, 비밀번호(암호화 저장), 회원 유형, "
            "법인명·사업자등록번호(법인 회원), 관심 분야, 주요 활동 지역, 경매·NPL 경험</li>\n"
            "  <li>서비스 이용 과정에서 자동으로 생성·수집되는 정보: 접속 기록, 방문 페이지, 유입 경로, "
            "익명 방문자 식별자(쿠키)</li>", 1)
        # 보유기간 조항에도 회원 항목 추가
        s = s.replace(
            "<li>상담 신청 정보(계약 미체결 시): ",
            "<li>회원 정보: 회원 탈퇴 시까지 (탈퇴 후 지체 없이 파기하되, 관계 법령상 보존 의무가 있는 "
            "정보는 해당 기간 동안 분리 보관)</li>\n"
            "  <li>접속 기록: 3개월 (통신비밀보호법)</li>\n"
            "  <li>상담 신청 정보(계약 미체결 시): ", 1)

    if s != orig:
        write(path, s)
        changed.append(name)

print("페이지 수정:", len(changed), "개")
for c in changed:
    print("  ·", c)

# ── robots.txt ────────────────────────────────────────────────
rp = os.path.join(OUT, "robots.txt")
r = read(rp)
if "Disallow: /admin" not in r:
    r = r.replace("Sitemap:", """# 관리자·개인 영역은 수집하지 않습니다
User-agent: *
Disallow: /admin
Disallow: /admin.html
Disallow: /mypage
Disallow: /mypage.html
Disallow: /api/

Sitemap:""", 1)
    write(rp, r)
    print("robots.txt 수정 완료")

# ── sitemap.xml ───────────────────────────────────────────────
sp = os.path.join(OUT, "sitemap.xml")
sm = read(sp)
today = "2026-12-23"
add = ""
for slug, pri in (("signup", "0.6"), ("login", "0.4")):
    if f"{SITE}/{slug}<" not in sm:
        add += (f'  <url><loc>{SITE}/{slug}</loc><lastmod>{today}</lastmod>'
                f'<priority>{pri}</priority></url>\n')
if add:
    sm = sm.replace("</urlset>", add + "</urlset>")
    write(sp, sm)
    print("sitemap.xml 수정 완료")

print("\n모든 패치가 끝났습니다.")
