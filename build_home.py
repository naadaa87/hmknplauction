# -*- coding: utf-8 -*-
from hmksite import build, CO, REG, REGOR, RATE, F, WARN1, WARN2, WARN3

# ── 시그니처: 유찰 계단 SVG ─────────────────────────────────
def y(v): return round(270 - (v / 100) * 230, 1)
VALS = [100, 70, 49, 34.3, 24.0, 16.8]
X0, W = 64, 470
SW = W / 6

pts, labels, ticks = [], "", ""
d = f"M{X0},{y(VALS[0])}"
for i, v in enumerate(VALS):
    x1 = X0 + SW * i
    x2 = X0 + SW * (i + 1)
    if i > 0:
        d += f" V{y(v)}"
    d += f" H{round(x2,1)}"
    cx = round((x1 + x2) / 2, 1)
    cls = "st-val st-val--hi" if i >= 4 else "st-val"
    labels += f'<text class="{cls}" x="{cx}" y="{y(v)-9}" text-anchor="middle">{v}%</text>'
    tick = "감정가" if i == 0 else f"{i}회 유찰"
    ticks += f'<text class="st-lab" x="{cx}" y="288" text-anchor="middle">{tick}</text>'

area = d + f" V270 H{X0} Z"

STAIR = f"""
<figure class="stair" role="img"
  aria-label="법원 경매 최저매각가격은 유찰 1회마다 30퍼센트씩 낮아져, 5회 유찰 시 감정가의 16.8퍼센트가 됩니다.">
  <figcaption class="stair__hd">
    <h3>유찰이 만드는 가격</h3>
    <span>최저매각가격 / 감정가<br>저감률 30% 기준</span>
  </figcaption>
  <svg viewBox="0 0 560 300" xmlns="http://www.w3.org/2000/svg">
    <rect class="st-zone st-late" x="{round(X0+SW*4,1)}" y="34" width="{round(SW*2,1)}" height="236" rx="3"/>
    <line class="st-axis" x1="{X0}" y1="270" x2="534" y2="270"/>
    <line class="st-axis" x1="{X0}" y1="{y(20)}" x2="534" y2="{y(20)}" stroke-dasharray="3 4"/>
    <text class="st-lab" x="{X0-8}" y="{y(20)+4}" text-anchor="end">20%</text>
    <text class="st-lab" x="{X0-8}" y="{y(100)+4}" text-anchor="end">100%</text>
    <path class="st-fill st-late" d="{area}"/>
    <path class="st-line st-anim" d="{d}"/>
    {labels}{ticks}
    <g class="st-late">
      <circle class="st-dot" cx="{round(X0+SW*5.5,1)}" cy="{y(16.8)}" r="5"/>
      <text class="st-tag" x="{round(X0+SW*5,1)}" y="{y(16.8)+30}" text-anchor="middle">권리분석 착수 구간</text>
    </g>
  </svg>
  <p class="stair__note">법원별 저감률(20%·30%)에 따라 실제 하락 폭은 달라집니다.
  가격이 여기까지 내려온 물건은 대개 유치권·법정지상권·선순위 권리 같은 사유를 갖고 있습니다.</p>
</figure>
"""

# ── 법정 필수 표시 패널 ─────────────────────────────────────
LEGAL = f"""
<section class="sec--tight" style="background:var(--paper)">
 <div class="wrap">
  <div class="legalcard">
    <p class="legalcard__t">대부업법 제9조에 따른 필수 표시사항
      <small>Mandatory disclosure</small></p>
    <p style="font-size:15px;color:var(--muted)">대부계약을 검토하시기 전에 아래 내용을 먼저 확인해 주세요.</p>
    <div class="legalgrid">
      <dl><dt>상호 / 대표자</dt><dd>{CO['short']}<small>대표이사 {CO['ceo']}</small></dd></dl>
      <dl><dt>대부업 등록번호</dt><dd>{REG}<small>등록기관 {REGOR}</small></dd></dl>
      <dl><dt>대부이자율</dt><dd>{RATE} ~ 연 20.00%<small>연 이자율 환산 기준 · 법정 최고금리 이내</small></dd></dl>
      <dl><dt>연체이자율</dt><dd>약정이자율 + 연 3%p 이내<small>어떤 경우에도 연 20.00%를 넘지 않습니다</small></dd></dl>
      <dl><dt>이자 외 부대비용</dt><dd>근저당권 설정·말소 비용 등<small>등록면허세·지방교육세·법무사 보수·감정평가 수수료·인지대 등 실비</small></dd></dl>
      <dl><dt>조기상환조건</dt><dd>중도상환수수료 {F % '0.00%'}<small>상환 시점과 잔여기간에 따라 달라집니다</small></dd></dl>
    </div>
    <p class="warnline">
      <span>{WARN1}</span>
      <span>{WARN2}</span>
      <span>{WARN3}</span>
    </p>
  </div>
 </div>
</section>
"""

BODY = f"""
<section class="hero">
 <div class="wrap hero__grid">
  <div>
    <span class="hero__kicker">경매 · 공매 · NPL 전문 등록 대부업자</span>
    <h1>가격이 아니라<br><em>권리</em>가 문제입니다</h1>
    <p class="hero__sub">여러 번 유찰된 물건에는 대개 이유가 있습니다. 유치권이 걸려 있거나,
    법정지상권이 성립할 여지가 있거나, 선순위 임차인이 남아 있습니다.
    {CO['short']}는 그 권리관계를 먼저 읽고, 정리할 수 있는 물건에 담보 여력만큼 자금을 실행합니다.</p>
    <div class="btn-row hero__btns">
      <a class="btn btn--primary" href="contact.html">담보 상담 신청</a>
      <a class="btn btn--ghost" href="loan-rates.html">이자율·비용 먼저 보기</a>
    </div>
    <div class="hero__stat">
      <div><b>연 20.00%</b><span>법정 최고금리 상한 준수</span></div>
      <div><b>{F % '1영업일'}</b><span>상담 접수 후 1차 회신</span></div>
      <div><b>3개 채널</b><span>경매 · 공매 · NPL</span></div>
    </div>
  </div>
  <div>{STAIR}</div>
 </div>
</section>

{LEGAL}

<section class="sec sec--white">
 <div class="wrap">
  <div class="split" style="align-items:end">
    <div class="rv">
      <p class="eyebrow">Business</p>
      <h2 class="h2">저희가 들여다보는<br>네 가지 물건</h2>
    </div>
    <p class="lead rv">경매·공매 시장에서 값이 크게 내려간 물건과, 금융기관이 정리하려는 부실채권을 다룹니다.
    물건마다 풀어야 할 문제가 다르기 때문에 접근 방식도 나눠서 봅니다.</p>
  </div>

  <div class="grid grid--4 mt-l">
    <a class="card card--link rv" href="biz-auction.html">
      <span class="card__no">01</span><h3>부동산 경매</h3>
      <p>법원 경매 물건의 권리분석과 배당 시뮬레이션을 거쳐 매각기일 전에 자금 계획을 확정합니다.</p>
      <span class="card__more">자세히 보기</span>
    </a>
    <a class="card card--link rv" href="biz-onbid.html">
      <span class="card__no">02</span><h3>공매</h3>
      <p>온비드 압류재산·수탁재산·국공유재산 입찰을 다룹니다. 경매와 절차가 달라 별도로 검토합니다.</p>
      <span class="card__more">자세히 보기</span>
    </a>
    <a class="card card--link rv" href="biz-npl.html">
      <span class="card__no">03</span><h3>NPL 부실채권</h3>
      <p>금융기관이 보유한 담보부 부실채권을 검토하고, 회수 시나리오를 계산해 매입 여부를 판단합니다.</p>
      <span class="card__more">자세히 보기</span>
    </a>
    <a class="card card--link rv" href="biz-special.html">
      <span class="card__no">04</span><h3>특수물건 권리분석</h3>
      <p>유치권, 법정지상권, 선순위 임차권, 가등기·가처분처럼 값이 내려간 진짜 이유를 짚습니다.</p>
      <span class="card__more">자세히 보기</span>
    </a>
  </div>
 </div>
</section>

<section class="sec">
 <div class="wrap split">
  <div class="rv">
    <p class="eyebrow">Process</p>
    <h2 class="h2">문의부터 실행까지</h2>
    <p class="lead mt-m">물건 자료를 받은 순간부터 자금이 나가는 날까지, 각 단계에서 무엇을 확인하는지
    미리 말씀드립니다. 심사 결과에 따라 한도와 조건은 달라질 수 있고, 실행이 어렵다고 판단되면
    그 이유도 함께 알려드립니다.</p>
    <div class="btn-row mt-m">
      <a class="btn btn--navy" href="contact.html">물건 자료 보내기</a>
    </div>
  </div>
  <ol class="steps rv">
    <li><div><h4>물건 접수</h4><p>사건번호 또는 물건관리번호와 감정평가서, 매각물건명세서를 받습니다.
      공매는 온비드 공고문으로 대신할 수 있습니다.</p></div></li>
    <li><div><h4>권리분석</h4><p>등기부 갑구·을구, 말소기준권리, 임차인 대항력과 배당요구 여부를 확인합니다.
      인수해야 할 권리가 있으면 그 부담을 금액으로 환산합니다.</p></div></li>
    <li><div><h4>담보 평가와 한도 산정</h4><p>현장 확인과 감정 자료를 바탕으로 담보 인정 범위를 정하고,
      상환 재원과 출구 계획을 함께 검토해 한도를 잡습니다.</p></div></li>
    <li><div><h4>조건 통지</h4><p>이자율, 기간, 부대비용, 중도상환 조건을 문서로 드립니다.
      계약 전에 충분히 읽어보실 시간을 드립니다.</p></div></li>
    <li><div><h4>계약과 실행</h4><p>근저당권 설정과 동시에 자금을 실행합니다.
      경락잔금은 잔금납부기한에 맞춰 법무사와 일정을 맞춥니다.</p></div></li>
    <li><div><h4>사후 관리</h4><p>이자 납입일과 만기를 미리 안내합니다.
      상환이 어려워지면 연락 주십시오. 조정 가능한 방법을 먼저 찾습니다.</p></div></li>
  </ol>
 </div>
</section>

<section class="sec sec--white">
 <div class="wrap">
  <p class="eyebrow rv">Loan</p>
  <div class="split" style="align-items:end">
    <h2 class="h2 rv">대부상품</h2>
    <p class="lead rv">모두 부동산을 담보로 하는 상품입니다. 무담보·신용 대출은 취급하지 않습니다.
    아래 조건은 안내를 위한 기준값이며, 실제 적용 조건은 심사 결과에 따라 정해집니다.</p>
  </div>

  <div class="grid grid--3 mt-l">
    <a class="card card--link rv" href="loan-mortgage.html">
      <h3>부동산담보대출</h3>
      <p>보유하고 계신 부동산을 담보로 자금을 실행합니다. 후순위도 담보 여력이 남아 있으면 검토합니다.</p>
      <span class="card__more">조건 보기</span>
    </a>
    <a class="card card--link rv" href="loan-balance.html">
      <h3>경락잔금대출</h3>
      <p>낙찰받은 물건의 잔금 납부에 쓰는 자금입니다. 대금지급기한을 놓치지 않도록 일정에 맞춥니다.</p>
      <span class="card__more">조건 보기</span>
    </a>
    <a class="card card--link rv" href="loan-npl.html">
      <h3>NPL 매입자금대출</h3>
      <p>담보부 부실채권을 매입할 때 필요한 자금을 다룹니다. 채권 실사 자료를 함께 검토합니다.</p>
      <span class="card__more">조건 보기</span>
    </a>
  </div>

  <div class="callout mt-l rv">
    <h4>이자율과 비용은 한 페이지에 모아 두었습니다</h4>
    <p>대부이자율과 연체이자율, 이자에 포함되는 항목, 부대비용, 중도상환 조건을
    상품별로 정리했습니다. 계약 전에 반드시 확인해 주세요.</p>
    <div class="btn-row mt-s"><a class="btn btn--ghost" href="loan-rates.html">이자율·비용 안내 보기</a></div>
  </div>
 </div>
</section>

<section class="sec sec--navy">
 <div class="wrap split">
  <div class="rv">
    <p class="eyebrow">Notice</p>
    <h2 class="h2">빌리기 전에<br>확인하실 것들</h2>
    <p class="lead mt-m">대부계약은 갚을 수 있을 때만 의미가 있습니다.
    저희는 상환 능력을 넘어서는 대출을 권하지 않으며, 심사 과정에서 무리라고 판단되면 실행하지 않습니다.</p>
  </div>
  <div class="rv">
    <ul class="ticks">
      <li>대부이자율은 어떤 경우에도 연 20.00%를 넘을 수 없습니다. 수수료·사례금·공제금 등 명목이 무엇이든
      대출과 관련해 받는 돈은 모두 이자로 봅니다.</li>
      <li>대출을 받으면 신용평점이 내려갈 수 있고, 이후 다른 금융거래에 영향을 줄 수 있습니다.</li>
      <li>중개수수료를 요구하거나 받는 것은 불법입니다. 저희 직원이나 대리인을 사칭해 수수료를 요구하는
      연락을 받으시면 즉시 대표전화로 확인해 주십시오.</li>
      <li>계약서와 약관은 반드시 받아서 보관하시고, 이해되지 않는 조항은 서명 전에 물어보시기 바랍니다.</li>
      <li>불법 채권추심 피해가 발생하면 금융감독원(1332)이나 경찰(112)에 신고하실 수 있습니다.</li>
    </ul>
    <div class="btn-row mt-m">
      <a class="btn btn--light" href="protection.html">금융소비자 보호 안내</a>
    </div>
  </div>
 </div>
</section>

<section class="sec sec--white">
 <div class="wrap center">
  <p class="eyebrow rv" style="justify-content:center">Contact</p>
  <h2 class="h2 rv">사건번호 하나면 검토를 시작할 수 있습니다</h2>
  <p class="lead rv" style="margin:20px auto 0">전화로 물어보셔도 되고, 상담 신청서에 물건 정보를 남겨 주셔도 됩니다.
  자료를 받으면 검토 가능 여부부터 먼저 알려드립니다.</p>
  <div class="btn-row mt-m rv" style="justify-content:center">
    <a class="btn btn--primary" href="contact.html">상담 신청서 작성</a>
    <a class="btn btn--ghost" href="tel:{CO['tel'].replace('-','')}">{CO['tel']} 전화 상담</a>
  </div>
 </div>
</section>
"""

build("index.html",
      "경매·공매·NPL 전문 등록 대부업자",
      f"{CO['full']}는 경매·공매·NPL 물건의 권리관계를 분석하고 부동산담보대출, 경락잔금대출, NPL 매입자금대출을 취급하는 등록 대부업자입니다.",
      "", BODY)
