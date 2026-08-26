# -*- coding: utf-8 -*-
from hmksite import build, page_hero, CO, F

G = "사업영역"
CTA = """
<section class="sec--tight sec--white">
 <div class="wrap center">
  <h2 class="h3">검토가 필요한 물건이 있으신가요</h2>
  <p class="lead" style="margin:12px auto 0">사건번호나 물건관리번호만 주시면 검토 가능 여부부터 알려드립니다.</p>
  <div class="btn-row mt-m" style="justify-content:center">
    <a class="btn btn--primary" href="contact.html">상담 신청</a>
    <a class="btn btn--ghost" href="loan-rates.html">이자율·비용 보기</a>
  </div>
 </div>
</section>
"""

# ── 부동산 경매 ────────────────────────────────────────────
body = page_hero(['<a href="biz-auction.html">사업영역</a>', "부동산 경매"], "부동산 경매",
  "법원 경매 물건은 감정평가서와 매각물건명세서만으로 판단할 수 없습니다. 등기부에 남는 것과 지워지는 것을 먼저 갈라야 합니다.") + """
<section class="sec sec--white">
 <div class="wrap split">
  <div class="rv">
    <p class="eyebrow">Auction</p>
    <h2 class="h2">지워지는 권리와<br>남는 권리</h2>
    <p class="lead mt-m">경매로 소유권이 넘어가면 등기부의 권리 대부분은 정리됩니다.
    다만 전부는 아닙니다. 말소기준권리보다 앞선 권리는 낙찰자가 그대로 떠안습니다.
    이 선을 잘못 그으면 낙찰가보다 인수 부담이 더 커지는 일이 생깁니다.</p>
  </div>
  <div class="rv">
    <div class="tbl-scroll">
    <table class="tbl">
      <thead><tr><th>구분</th><th>내용</th></tr></thead>
      <tbody>
        <tr><th>말소기준권리</th><td>등기부상 근저당권, 압류, 가압류, 담보가등기, 경매개시결정등기 가운데
          <b>가장 먼저 설정된 것</b>이 기준이 됩니다.</td></tr>
        <tr><th>소멸하는 권리</th><td>기준권리와 그보다 뒤에 설정된 저당권·가압류·지상권·전세권 등은
          매각과 함께 말소됩니다.</td></tr>
        <tr><th>인수하는 권리</th><td>기준권리보다 앞선 지상권·지역권·전세권·가처분·소유권이전청구권가등기,
          대항력 있는 임차권, 그리고 <b>유치권</b>은 낙찰자가 인수합니다.</td></tr>
        <tr><th>배당 관계</th><td>대항력 있는 임차인이 배당요구를 했는지, 보증금 전액을 배당받는지에 따라
          인수 여부가 갈립니다.</td></tr>
      </tbody>
    </table>
    </div>
  </div>
 </div>
</section>

<section class="sec">
 <div class="wrap">
  <p class="eyebrow rv">Timeline</p>
  <div class="split" style="align-items:end">
    <h2 class="h2 rv">경매 절차와<br>자금이 필요한 시점</h2>
    <p class="lead rv">입찰 전에 준비할 것과, 낙찰 뒤에 시간에 쫓기는 것이 다릅니다.
    특히 대금지급기한은 연장이 어렵기 때문에 낙찰 직후부터 잔금 계획이 서 있어야 합니다.</p>
  </div>
  <ol class="steps mt-l rv">
    <li><div><h4>경매개시결정 · 배당요구종기</h4><p>채권자의 신청으로 절차가 시작되고, 이해관계인이 배당을 요구할 수 있는
      기한이 정해집니다. 이 시점의 자료가 권리분석의 출발점입니다.</p></div></li>
    <li><div><h4>매각기일 · 입찰</h4><p>입찰보증금은 통상 최저매각가격의 10%입니다.
      재매각 사건은 20~30%로 올라가는 경우가 있어 미리 확인해야 합니다.</p></div></li>
    <li><div><h4>매각허가결정 · 확정</h4><p>매각허가결정이 나고 즉시항고 기간이 지나면 확정됩니다.
      이때부터 잔금 시계가 돌아갑니다.</p></div></li>
    <li><div><h4>대금지급기한 — 잔금 납부</h4><p>확정 후 통상 한 달 안팎으로 기한이 지정됩니다.
      기한을 넘기면 보증금을 돌려받지 못하고 재매각으로 넘어갑니다.
      <b>경락잔금대출이 필요한 지점이 여기입니다.</b></p></div></li>
    <li><div><h4>소유권이전 · 인도명령</h4><p>대금을 내면 소유권이 이전되고, 점유자에 대해서는 인도명령을 신청할 수 있습니다.
      다만 대항력 있는 임차인이나 유치권 주장자에게는 인도명령이 통하지 않을 수 있습니다.</p></div></li>
    <li><div><h4>배당</h4><p>배당기일에 채권자들에게 순위대로 배당됩니다.
      NPL을 매입해 배당을 받는 구조라면 이 단계가 회수 시점이 됩니다.</p></div></li>
  </ol>
 </div>
</section>

<section class="sec sec--navy">
 <div class="wrap split">
  <div class="rv">
    <h2 class="h2">저희가 확인하는 것들</h2>
    <p class="lead mt-m">감정평가액이나 유찰 횟수만 보고 판단하지 않습니다.
    아래 항목을 하나씩 확인한 뒤에야 담보 인정 범위를 정합니다.</p>
  </div>
  <div class="rv">
    <ul class="ticks">
      <li>등기사항전부증명서 갑구·을구 전체와 말소기준권리 확정</li>
      <li>매각물건명세서상 인수 조건, 특별매각조건, 대항력 있는 임차인 기재</li>
      <li>현황조사서와 감정평가서의 점유 상태 불일치 여부</li>
      <li>유치권 신고 유무와 신고 금액, 점유 개시 시점</li>
      <li>토지·건물 소유자가 다른 경우 법정지상권 성립 여지</li>
      <li>집합건물의 대지권 미등기, 토지별도등기 존재 여부</li>
      <li>체납 관리비, 조세채권 등 낙찰 후 실제로 나갈 돈</li>
      <li>명도 난이도와 예상 소요 기간</li>
    </ul>
  </div>
 </div>
</section>
""" + CTA
build("biz-auction.html", "부동산 경매",
      "법원 경매 물건의 권리분석 기준, 절차별 자금 소요 시점, 저희가 확인하는 항목을 안내합니다.",
      G, body, G, "부동산 경매")

# ── 공매 ───────────────────────────────────────────────────
body = page_hero(['<a href="biz-auction.html">사업영역</a>', "공매"], "공매",
  "공매는 경매와 닮았지만 절차가 다릅니다. 특히 압류재산은 인도명령이 없어 명도 부담을 따로 계산해야 합니다.") + """
<section class="sec sec--white">
 <div class="wrap split">
  <div class="rv">
    <p class="eyebrow">Onbid</p>
    <h2 class="h2">같아 보이지만<br>다른 절차</h2>
    <p class="lead mt-m">공매는 한국자산관리공사가 운영하는 온비드에서 진행됩니다.
    전자입찰이라 법정에 갈 필요가 없고 유찰 저감 폭도 완만하지만,
    낙찰 후 점유자를 내보내는 방법이 경매와 크게 다릅니다.</p>
  </div>
  <div class="rv">
    <div class="tbl-scroll">
    <table class="tbl">
      <thead><tr><th>비교 항목</th><th>법원 경매</th><th>공매(압류재산)</th></tr></thead>
      <tbody>
        <tr><th>근거</th><td>민사집행법</td><td>국세징수법 등</td></tr>
        <tr><th>진행</th><td>관할 법원, 기일입찰</td><td>온비드 전자입찰</td></tr>
        <tr><th>유찰 저감</th><td>회당 20% 또는 30%</td><td>회차별 10% 수준</td></tr>
        <tr><th>명도</th><td>인도명령 신청 가능</td><td><b>인도명령 없음 — 명도소송 필요</b></td></tr>
        <tr><th>잔금</th><td>대금지급기한 내 일시납</td><td>낙찰가에 따라 납부기한 차등</td></tr>
      </tbody>
    </table>
    </div>
    <p class="formnote">세부 조건은 공고문과 사건마다 다릅니다. 입찰 전 온비드 공고문을 반드시 확인하세요.</p>
  </div>
 </div>
</section>

<section class="sec">
 <div class="wrap">
  <p class="eyebrow rv">Types</p>
  <h2 class="h2 rv">온비드에서 나오는 물건</h2>
  <div class="grid grid--4 mt-l">
    <div class="card rv"><span class="card__no">01</span><h3>압류재산</h3>
      <p>세금 체납으로 압류된 재산을 공매하는 유형입니다. 물건 수가 가장 많고 가격도 낮지만,
      권리 인수와 명도 부담이 함께 따라옵니다.</p></div>
    <div class="card rv"><span class="card__no">02</span><h3>국유·공유재산</h3>
      <p>국가와 지방자치단체가 보유한 재산의 매각·대부 물건입니다.
      권리관계가 비교적 단순한 편입니다.</p></div>
    <div class="card rv"><span class="card__no">03</span><h3>수탁재산</h3>
      <p>금융기관 등이 보유한 비업무용 자산을 캠코가 위탁받아 매각하는 물건입니다.
      할부 조건이 붙는 경우가 있습니다.</p></div>
    <div class="card rv"><span class="card__no">04</span><h3>유입자산</h3>
      <p>캠코가 직접 취득해 다시 매각하는 자산입니다.
      명도가 정리된 상태로 나오는 경우가 있어 부담이 적을 수 있습니다.</p></div>
  </div>
  <div class="callout callout--warn mt-l rv">
    <h4>압류재산은 명도 비용을 먼저 잡으셔야 합니다</h4>
    <p>인도명령이 없기 때문에 점유자가 나가지 않으면 명도소송과 강제집행 절차를 거쳐야 하고,
    그동안의 시간과 비용이 그대로 수익률을 깎습니다.
    저희는 담보 한도를 산정할 때 이 부분을 반드시 반영합니다.</p>
  </div>
 </div>
</section>
""" + CTA
build("biz-onbid.html", "공매",
      "온비드 공매의 유형과 경매와의 차이, 압류재산 명도 부담을 안내합니다.", G, body, G, "공매")

# ── NPL ────────────────────────────────────────────────────
body = page_hero(['<a href="biz-auction.html">사업영역</a>', "NPL 부실채권"], "NPL 부실채권",
  "담보가 붙은 부실채권은 결국 그 담보를 얼마에 팔 수 있느냐의 문제입니다. 회수 시나리오부터 계산합니다.") + """
<section class="sec sec--white">
 <div class="wrap split">
  <div class="rv">
    <p class="eyebrow">NPL</p>
    <h2 class="h2">채권을 사는 게 아니라<br>회수 시나리오를 삽니다</h2>
    <p class="lead mt-m">NPL은 원금이 얼마인지보다, 담보 부동산이 경매에서 얼마에 팔릴지와
    그때 내 순위에 얼마가 돌아오는지가 전부입니다. 배당표를 먼저 그려보고,
    그 숫자가 매입가를 정당화할 때만 움직입니다.</p>
  </div>
  <div class="rv">
    <ul class="ticks">
      <li><b>담보 평가</b> — 실거래가, 인근 낙찰 사례, 임대 수준을 함께 봅니다. 감정가는 참고치일 뿐입니다.</li>
      <li><b>선순위 확인</b> — 앞선 근저당, 조세채권, 임금채권, 소액임차보증금 최우선변제 대상을 뺍니다.</li>
      <li><b>배당 추정</b> — 예상 낙찰가에서 집행비용과 선순위를 차감한 뒤 내 순위 회수액을 계산합니다.</li>
      <li><b>기간 가정</b> — 배당까지 걸리는 기간을 보수적으로 잡습니다. 시간은 그대로 수익률입니다.</li>
      <li><b>대항력 임차인</b> — 인수 부담이 생기면 그만큼 매입가를 낮춥니다.</li>
    </ul>
  </div>
 </div>
</section>

<section class="sec">
 <div class="wrap">
  <p class="eyebrow rv">Structure</p>
  <div class="split" style="align-items:end">
    <h2 class="h2 rv">거래 방식</h2>
    <p class="lead rv">매도 금융기관의 사정과 물건 상태에 따라 방식이 달라집니다.
    어떤 방식이든 채권양도 통지와 근저당권 이전 등기는 빠뜨리지 않습니다.</p>
  </div>
  <div class="grid grid--3 mt-l">
    <div class="card rv"><h3>채권양도 (론세일)</h3>
      <p>채권과 근저당권을 함께 넘겨받아 양수인 명의로 이전등기를 마칩니다.
      이후 경매 절차에서 채권자 지위로 배당을 받거나 직접 유입합니다.</p></div>
    <div class="card rv"><h3>채무인수</h3>
      <p>낙찰 예정자가 채무를 인수하는 방식입니다. 상계 처리로 실제 납부액을 줄일 수 있으나,
      약정 조건을 지키지 못하면 위약 부담이 생깁니다.</p></div>
    <div class="card rv"><h3>사후정산</h3>
      <p>먼저 일부를 지급하고 배당 결과에 따라 정산하는 구조입니다.
      정산 기준을 계약서에 명확히 적어두지 않으면 분쟁이 생기기 쉽습니다.</p></div>
  </div>
 </div>
</section>

<section class="sec sec--navy">
 <div class="wrap">
  <div class="split">
    <div class="rv">
      <h2 class="h2">등록 없이는<br>할 수 없는 일입니다</h2>
    </div>
    <div class="rv">
      <p class="lead">금융기관에서 대부계약에 따른 채권을 양도받아 추심하는 것은 대부업법상
      ‘대부채권매입추심업’에 해당하며, 등록하지 않고 하면 불법입니다.
      2025년 7월 22일 시행된 개정 대부업법은 미등록 영업을 ‘불법사금융업자’로 규정하고 처벌을 강화했습니다.</p>
      <p class="lead mt-m">저희는 등록 대부업자로서 이 업무를 수행합니다.
      채권을 파시려는 금융기관이든, 매입을 검토하시는 분이든 등록 여부를 먼저 확인하시길 권합니다.</p>
      <div class="btn-row mt-m"><a class="btn btn--light" href="company.html">등록 정보 확인</a></div>
    </div>
  </div>
 </div>
</section>
""" + CTA
build("biz-npl.html", "NPL 부실채권",
      "담보부 부실채권의 회수 시나리오 산정 방식과 채권양도·채무인수·사후정산 구조를 안내합니다.",
      G, body, G, "NPL 부실채권")

# ── 특수물건 ───────────────────────────────────────────────
body = page_hero(['<a href="biz-auction.html">사업영역</a>', "특수물건 권리분석"], "특수물건 권리분석",
  "값이 크게 내려간 물건에는 반드시 이유가 있습니다. 그 이유를 금액으로 환산할 수 있어야 값을 매길 수 있습니다.") + """
<section class="sec sec--white">
 <div class="wrap">
  <p class="eyebrow rv">Cases</p>
  <div class="split" style="align-items:end">
    <h2 class="h2 rv">자주 만나는 사유</h2>
    <p class="lead rv">아래 항목들은 각각 성립 요건이 다르고, 다투는 방법도 다릅니다.
    “유치권이 있으니 위험하다”가 아니라 “이 유치권이 성립하는가”를 봐야 합니다.</p>
  </div>

  <div class="grid grid--2 mt-l">
    <div class="card rv"><span class="card__no">유치권</span><h3>점유와 견련성이 관건입니다</h3>
      <p>공사대금 채권이 그 부동산에 관해 생긴 것이어야 하고, 경매개시결정 등기 전부터 점유가
      이어져 있어야 합니다. 신고만 있고 점유 사실이 없거나 공사 내역이 확인되지 않는 사례가 적지 않습니다.
      다툴 여지가 있으면 유치권 배제 신청이나 부존재 확인의 소로 정리합니다.</p></div>

    <div class="card rv"><span class="card__no">법정지상권</span><h3>토지와 건물 소유자가 갈릴 때</h3>
      <p>저당권 설정 당시 토지 위에 건물이 있었고 소유자가 같았다면, 경매로 소유자가 달라져도
      건물을 위한 지상권이 인정될 수 있습니다. 성립하면 토지만 낙찰받아도 건물을 철거하기 어렵고,
      지료 청구로 방향을 잡아야 합니다.</p></div>

    <div class="card rv"><span class="card__no">임차권</span><h3>대항력 있는 임차인</h3>
      <p>인도와 전입신고를 마친 다음 날부터 대항력이 생깁니다. 이 시점이 말소기준권리보다 앞서고
      배당으로 보증금을 다 받지 못하면 남은 보증금은 낙찰자가 떠안습니다.
      전입세대확인서와 확정일자 부여 현황을 함께 확인합니다.</p></div>

    <div class="card rv"><span class="card__no">가등기·가처분</span><h3>등기부에 남아 있는 예고</h3>
      <p>담보가등기는 말소기준권리가 될 수 있지만, 소유권이전청구권 보전 가등기가 선순위로 남아 있으면
      본등기가 이뤄질 때 소유권을 잃을 수 있습니다. 선순위 가처분도 마찬가지로 인수 대상입니다.</p></div>

    <div class="card rv"><span class="card__no">지분</span><h3>공유지분 경매</h3>
      <p>지분만 낙찰받으면 사용·수익에 제약이 큽니다. 다른 공유자의 우선매수권,
      공유물분할 청구를 통한 출구까지 그려둔 뒤에 값을 정해야 합니다.</p></div>

    <div class="card rv"><span class="card__no">토지·건물</span><h3>대지권 미등기 · 토지별도등기</h3>
      <p>집합건물인데 대지권이 등기되어 있지 않거나 토지에 별도 등기가 남아 있으면,
      대지 사용권을 두고 추가 부담이 생길 수 있습니다. 분양 경위와 미납 대지대금부터 확인합니다.</p></div>
  </div>
 </div>
</section>

<section class="sec">
 <div class="wrap split">
  <div class="rv">
    <p class="eyebrow">How</p>
    <h2 class="h2">부담을 금액으로<br>바꿔 놓습니다</h2>
    <p class="lead mt-m">권리 문제는 있고 없고의 문제가 아니라 얼마짜리 문제인가로 봐야 합니다.
    저희는 인수 부담과 해결 비용, 소요 기간을 숫자로 정리한 뒤 담보 인정액에서 차감합니다.
    그래야 대출 한도가 현실적으로 나옵니다.</p>
  </div>
  <div class="rv">
    <div class="tbl-scroll">
    <table class="tbl">
      <thead><tr><th>항목</th><th>환산 기준</th></tr></thead>
      <tbody>
        <tr><th>인수 권리</th><td>낙찰자가 떠안는 보증금·채무액을 그대로 차감</td></tr>
        <tr><th>분쟁 해결 비용</th><td>소송·집행 비용과 예상 합의금을 범위로 산정</td></tr>
        <tr><th>명도 비용</th><td>이사비, 강제집행 비용, 공실 기간의 기회비용</td></tr>
        <tr><th>소요 기간</th><td>해결까지 걸리는 개월 수를 이자 부담으로 환산</td></tr>
        <tr><th>체납 관리비</th><td>공용부분 미납액 등 실제 부담이 확인되는 금액</td></tr>
      </tbody>
    </table>
    </div>
    <p class="formnote">여기 적힌 내용은 일반적인 검토 기준을 설명한 것이며, 개별 사건의 법률 자문이 아닙니다.
    구체적인 사안은 변호사 등 전문가의 검토를 함께 받으시기 바랍니다.</p>
  </div>
 </div>
</section>
""" + CTA
build("biz-special.html", "특수물건 권리분석",
      "유치권, 법정지상권, 대항력 임차권, 가등기·가처분, 지분경매 등 특수물건의 검토 기준을 안내합니다.",
      G, body, G, "특수물건 권리분석")
