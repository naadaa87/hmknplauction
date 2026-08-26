# -*- coding: utf-8 -*-
"""HMK대부 정적 사이트 빌더 - 공통 셸"""
import os, io

OUT = os.path.dirname(os.path.abspath(__file__))

# ── 회사 정보 ────────────────────────────────────────────────
CO = dict(
    full="에이치엠케이엠엔엘대부 주식회사",
    short="에이치엠케이엠엔엘대부(주)",
    brand="HMK대부",
    ceo="전재삼",
    bizno="197-86-03552",
    tel="1555-5335",
    email="hmkholdings@hmkholdings.com",
    addr="서울특별시 강남구 봉은사로 129-1(논현동) 751빌딩 3층",
    site="https://hmkdaebu.pages.dev",
)
F = '<span class="fill">%s</span>'          # 확정 전 자리표시자
REG   = F % "제0000-0000000-00-0000호"       # 대부업 등록번호
REGOR = F % "금융감독원"                      # 등록기관
REGDT = F % "0000.00.00 ~ 0000.00.00"        # 등록 유효기간
RATE  = F % "연 0.00%"                       # 최저 대부이자율
PIC   = F % "홍길동"                          # 개인정보 보호책임자

# ── 내비게이션 ───────────────────────────────────────────────
NAV = [
    ("회사소개", "company.html", [
        ("회사개요", "company.html"),
        ("연혁", "history.html"),
        ("그룹 안내", "group.html"),
        ("오시는 길", "location.html"),
    ]),
    ("사업영역", "biz-auction.html", [
        ("부동산 경매", "biz-auction.html"),
        ("공매", "biz-onbid.html"),
        ("NPL 부실채권", "biz-npl.html"),
        ("특수물건 권리분석", "biz-special.html"),
    ]),
    ("대부상품", "loan-mortgage.html", [
        ("부동산담보대출", "loan-mortgage.html"),
        ("경락잔금대출", "loan-balance.html"),
        ("NPL 매입자금대출", "loan-npl.html"),
        ("대부이자율·비용 안내", "loan-rates.html"),
    ]),
    ("고객지원", "notice.html", [
        ("공지사항", "notice.html"),
        ("언론보도", "press.html"),
        ("자주 묻는 질문", "faq.html"),
        ("금융소비자 보호", "protection.html"),
    ]),
    ("상담문의", "contact.html", []),
]

WARN1 = "과도한 빚, 고통의 시작입니다."
WARN2 = "대출 시 귀하의 신용등급 또는 개인신용평점이 하락할 수 있습니다."
WARN3 = "중개수수료를 요구하거나 받는 것은 불법입니다."


def head(title, desc, page):
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | {CO['brand']} · {CO['short']}</title>
<meta name="description" content="{desc}">
<meta name="author" content="{CO['full']}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{CO['brand']}">
<meta property="og:title" content="{title} | {CO['brand']}">
<meta property="og:description" content="{desc}">
<meta property="og:locale" content="ko_KR">
<meta property="og:url" content="{CO['site']}/{page}">
<link rel="canonical" href="{CO['site']}/{page}">
<link rel="icon" href="assets/img/hmk-mark.png">
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
<a class="skip" href="#main" style="position:absolute;left:-9999px">본문 바로가기</a>
"""


def header(active):
    items = []
    for label, href, subs in NAV:
        on = " is-on" if active == label else ""
        drop = ""
        if subs:
            links = "".join(f'<a href="{h}">{t}</a>' for t, h in subs)
            drop = f'<div class="drop">{links}</div>'
        items.append(f'<li class="nav__i{on}"><a class="nav__a" href="{href}">{label}</a>{drop}</li>')
    nav = "".join(items)

    mitems = []
    for label, href, subs in NAV:
        subs_html = "".join(f'<a class="sub" href="{h}">{t}</a>' for t, h in subs)
        mitems.append(f'<div class="mnav__g"><a class="mnav__t" href="{href}">{label}</a>{subs_html}</div>')
    mnav = "".join(mitems)

    return f"""
<div class="warnbar">
  <div class="wrap">
    <div class="warnbar__data">
      <span><i>상호</i>{CO['short']} · 대표이사 {CO['ceo']}</span>
      <span><i>대부업 등록번호</i>{REG}</span>
      <span><i>대부이자율</i>{RATE} ~ 연 20.00% (연 이자율 환산)</span>
      <span><i>연체이자율</i>약정이자율 +3%p 이내 · 연 20.00% 이내</span>
      <span><i>이자 외 부대비용</i>근저당권 설정·말소 비용 등 실비</span>
      <span><i>중도상환수수료</i>{F % '0.00%'}</span>
    </div>
    <p class="warnbar__warn">
      <span><b>{WARN1}</b></span><span>{WARN2}</span><span>{WARN3}</span>
    </p>
  </div>
</div>

<header class="hd">
  <div class="wrap hd__in">
    <a class="brand" href="index.html" aria-label="{CO['brand']} 홈">
      <img src="assets/img/hmk-mark.png" alt="">
      <span class="brand__txt">
        <span class="brand__ko">HMK<span style="color:var(--orange)">대부</span></span>
        <span class="brand__en">HMKMNL LENDING</span>
      </span>
    </a>
    <nav aria-label="주요 메뉴"><ul class="nav">{nav}</ul></nav>
    <div class="hd__cta">
      <a class="hd__tel" href="tel:{CO['tel'].replace('-','')}">
        <small>CONSULTING</small><b>{CO['tel']}</b>
      </a>
      <a class="btn btn--primary" href="contact.html">상담 신청</a>
    </div>
    <button class="burger" type="button" aria-label="메뉴 열기"><i></i><i></i><i></i></button>
  </div>
</header>

<div class="mnav" role="dialog" aria-label="모바일 메뉴">
  <div class="mnav__top">
    <a class="brand" href="index.html">
      <img src="assets/img/hmk-mark.png" alt="">
      <span class="brand__txt">
        <span class="brand__ko">HMK<span style="color:var(--orange)">대부</span></span>
        <span class="brand__en">HMKMNL LENDING</span>
      </span>
    </a>
    <button class="mnav__close" type="button" aria-label="메뉴 닫기">&times;</button>
  </div>
  <div class="mnav__body">{mnav}</div>
  <div class="mnav__foot">
    <a class="btn btn--primary" style="width:100%" href="contact.html">상담 신청</a>
    <p style="margin-top:12px;text-align:center;font-size:14px;color:var(--muted)">
      대표전화 <b class="mono" style="color:var(--navy)">{CO['tel']}</b>
    </p>
  </div>
</div>
"""


def page_hero(crumb, title, desc):
    """서브페이지 상단 배너"""
    links = ' <span>/</span> '.join(crumb)
    return f"""
<section class="ph">
  <div class="wrap">
    <p class="crumb"><a href="index.html">HOME</a> <span>/</span> {links}</p>
    <h1>{title}</h1>
    <p>{desc}</p>
  </div>
</section>
"""


def subnav(group, current):
    for label, href, subs in NAV:
        if label == group:
            lis = "".join(
                f'<li><a href="{h}" class="{"is-on" if t == current else ""}">{t}</a></li>'
                for t, h in subs)
            return f'<div class="subnav"><div class="wrap"><ul>{lis}</ul></div></div>'
    return ""


def footer():
    cols = ""
    for label, href, subs in NAV[:4]:
        links = "".join(f'<a href="{h}">{t}</a>' for t, h in subs)
        cols += f'<div><h5>{label}</h5>{links}</div>'

    return f"""
<footer class="ft">
  <div class="wrap">
    <div class="ft__top">
      <div class="ft__brand">
        <a class="brand" href="index.html">
          <img src="assets/img/hmk-mark.png" alt="">
          <span class="brand__txt">
            <span class="brand__ko" style="color:#fff">HMK<span style="color:var(--orange)">대부</span></span>
            <span class="brand__en">HMKMNL LENDING</span>
          </span>
        </a>
        <p>경매·공매·NPL 물건의 권리관계를 읽고, 담보 여력만큼 실행하는 등록 대부업자입니다.</p>
      </div>
      <div class="ft__cols">{cols}</div>
    </div>

    <div class="ft__legal">
      <h5>대부업법 제9조에 따른 필수 표시사항</h5>
      <div class="ftgrid">
        <div><dt>상호</dt><dd>{CO['full']}</dd></div>
        <div><dt>대표이사</dt><dd>{CO['ceo']}</dd></div>
        <div><dt>사업자등록번호</dt><dd>{CO['bizno']}</dd></div>
        <div><dt>대부업 등록번호</dt><dd>{REG}</dd></div>
        <div><dt>등록기관</dt><dd>{REGOR}</dd></div>
        <div><dt>등록 유효기간</dt><dd>{REGDT}</dd></div>
        <div><dt>대부이자율</dt><dd>{RATE} ~ 연 20.00% (연 이자율 환산 기준)</dd></div>
        <div><dt>연체이자율</dt><dd>약정이자율 + 연 3%p 이내, 연 20.00% 초과 불가</dd></div>
        <div><dt>조기상환조건</dt><dd>중도상환수수료 {F % '0.00%'} · 상환 시점별 상이</dd></div>
        <div><dt>이자 외 부대비용</dt><dd>근저당권 설정·말소 비용, 감정평가 수수료, 인지대 등 실비</dd></div>
        <div><dt>대표전화</dt><dd>{CO['tel']}</dd></div>
        <div><dt>이메일</dt><dd>{CO['email']}</dd></div>
        <div style="grid-column:1/-1"><dt>주소</dt><dd>{CO['addr']}</dd></div>
      </div>
      <p class="ft__warn">{WARN1} {WARN2} {WARN3}<br>
      대부계약 전 상환 능력을 반드시 확인하시고, 계약서와 약관을 끝까지 읽어보시기 바랍니다.
      대출 조건은 심사 결과에 따라 달라질 수 있습니다.</p>
    </div>

    <div class="ft__bot">
      <nav>
        <a href="privacy.html">개인정보처리방침</a>
        <a href="terms.html">이용약관</a>
        <a href="protection.html">금융소비자 보호</a>
        <a href="contact.html">상담 신청</a>
      </nav>
      <span class="copy">&copy; <span data-year></span> {CO['full']}. All rights reserved.</span>
    </div>
  </div>
</footer>

<div class="fab">
  <a class="t" href="tel:{CO['tel'].replace('-','')}">전화 상담 {CO['tel']}</a>
  <a class="c" href="contact.html">상담 신청</a>
</div>

<script src="assets/js/main.js"></script>
</body>
</html>
"""


def build(filename, title, desc, active, body, group=None, current=None):
    html = head(title, desc, filename)
    html += header(active)
    html += '<main id="main">'
    if group and current:
        html += subnav(group, current)
    html += body
    html += "</main>"
    html += footer()
    with io.open(os.path.join(OUT, filename), "w", encoding="utf-8") as f:
        f.write(html)
    print("  ✓", filename)
