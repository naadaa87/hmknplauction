# -*- coding: utf-8 -*-
from hmksite import build, page_hero, CO, REG, REGOR, RATE, F, WARN1, WARN2, WARN3

G = "대부상품"

RATE_ROWS = f"""
      <tr><th>대부이자율</th><td><b>{RATE} ~ 연 20.00%</b> (연 이자율 환산 기준)<br>
        <span style="font-size:15px">신용도, 담보 순위, 물건 종류, 기간에 따라 개별 산정합니다.
        어떤 경우에도 법정 최고금리인 연 20.00%를 넘지 않습니다.</span></td></tr>
      <tr><th>연체이자율</th><td>약정이자율에 연 3%p를 더한 이율 이내<br>
        <span style="font-size:15px">더한 값이 연 20.00%를 넘는 경우에도 연 20.00%까지만 적용합니다.</span></td></tr>
      <tr><th>이자 외 부대비용</th><td>근저당권 설정·말소에 드는 등록면허세, 지방교육세, 등기신청 수수료,
        법무사 보수, 감정평가 수수료, 인지대 등 실비<br>
        <span style="font-size:15px">담보권 설정비용과 신용조회비용을 제외한 어떤 명목의 금전도
        이자로 계산되어 최고금리 한도에 포함됩니다.</span></td></tr>
      <tr><th>중도상환 조건</th><td>중도상환수수료 {F % '0.00%'} · 상환 시점과 잔여기간에 따라 달라집니다<br>
        <span style="font-size:15px">계약 전 조건 통지서에 정확한 요율을 기재해 드립니다.</span></td></tr>
"""

WARNBOX = f"""
  <div class="callout callout--warn mt-l rv">
    <h4>계약 전에 꼭 확인해 주세요</h4>
    <p style="font-weight:700;color:var(--orange-700)">{WARN1} {WARN2} {WARN3}</p>
    <p class="mt-s">위 내용은 상품 안내이며 대출 승인을 약속하는 것이 아닙니다.
    실제 한도와 이자율은 담보 평가와 상환 능력 심사 결과에 따라 결정됩니다.
    계약서와 약관을 끝까지 읽어보시고, 이해되지 않는 조항은 서명 전에 반드시 물어보시기 바랍니다.</p>
  </div>
"""


def product(fname, title, crumbtitle, lead, rows, notes, extra=""):
    tr = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in rows)
    body = page_hero(['<a href="loan-mortgage.html">대부상품</a>', crumbtitle], title, lead) + f"""
<section class="sec">
 <div class="wrap">
  <p class="eyebrow rv">Product</p>
  <h2 class="h2 rv">상품 조건</h2>
  <div class="tbl-scroll mt-m rv">
  <table class="tbl">
    <caption>{CO['short']} · 대부업 등록번호 {REG} ({REGOR})</caption>
    <tbody>{tr}{RATE_ROWS}</tbody>
  </table>
  </div>
  {WARNBOX}
 </div>
</section>
{extra}
<section class="sec sec--white">
 <div class="wrap split">
  <div class="rv"><p class="eyebrow">Documents</p><h2 class="h2">준비하실 서류</h2>
    <p class="lead mt-m">아래는 기본 서류이며, 물건과 상황에 따라 추가로 요청드릴 수 있습니다.
    미리 다 갖추지 않으셔도 됩니다. 사건번호만 주시면 검토 가능 여부부터 확인해 드립니다.</p>
    <div class="btn-row mt-m">
      <a class="btn btn--primary" href="contact.html">상담 신청</a>
      <a class="btn btn--ghost" href="loan-rates.html">이자율·비용 상세</a>
    </div>
  </div>
  <div class="rv"><ul class="ticks">{"".join(f"<li>{n}</li>" for n in notes)}</ul></div>
 </div>
</section>
"""
    build(fname, title, lead, G, body, G, crumbtitle)


# ── 부동산담보대출 ─────────────────────────────────────────
product("loan-mortgage.html", "부동산담보대출", "부동산담보대출",
    "보유하고 계신 부동산을 담보로 자금을 실행합니다. 선순위가 있어도 담보 여력이 남아 있으면 검토합니다.",
    [("대출 대상", "부동산을 소유한 개인 또는 법인"),
     ("담보 물건", "아파트, 오피스텔, 상가, 근린생활시설, 토지, 공장 등<br>"
      "<span style='font-size:15px'>물건 종류와 소재지에 따라 취급이 어려운 경우가 있습니다.</span>"),
     ("대출 한도", f"담보 인정 범위 내에서 개별 산정 (선순위 채권액과 인수 부담 차감 후) {F % '· 최대 한도 기재'}"),
     ("대출 기간", f"{F % '00개월 ~ 00개월'} · 만기 연장은 심사 후 결정"),
     ("상환 방식", "만기 일시상환 또는 원리금 균등분할상환 중 선택"),
     ("이자 납입", "매월 약정일 후취 납입"),
     ("담보 설정", "근저당권 설정 (후순위 포함)"),
     ("보증", "원칙적으로 요구하지 않으며, 필요한 경우 사전에 안내드립니다")],
    ["신분증", "등기사항전부증명서 (담보 물건)", "건축물대장 또는 토지대장",
     "임대차 계약서 사본 (임차인이 있는 경우)", "소득 또는 매출을 확인할 수 있는 자료",
     "법인은 법인등기부, 사업자등록증, 최근 재무제표"])

# ── 경락잔금대출 ───────────────────────────────────────────
extra = """
<section class="sec sec--navy">
 <div class="wrap split">
  <div class="rv"><h2 class="h2">기한을 놓치면<br>보증금이 사라집니다</h2>
    <p class="lead mt-m">매각허가결정이 확정되면 법원이 대금지급기한을 지정합니다.
    이 기한 안에 잔금을 내지 못하면 입찰보증금을 돌려받지 못하고 물건은 재매각으로 넘어갑니다.
    낙찰 직후가 아니라 <b>입찰 전에</b> 자금 계획을 세워두시는 편이 안전합니다.</p></div>
  <div class="rv"><ul class="ticks">
    <li>입찰 전 검토 — 최저매각가격과 예상 낙찰가를 기준으로 미리 한도를 확인해 드립니다.</li>
    <li>낙찰 직후 접수 — 매각허가결정 전이라도 낙찰영수증과 사건 자료로 심사를 시작합니다.</li>
    <li>실행일 조율 — 법무사와 일정을 맞춰 대금 납부 당일에 근저당권 설정과 동시에 실행합니다.</li>
    <li>인수 부담 반영 — 대항력 있는 임차인이나 유치권이 있으면 그만큼 한도에서 뺍니다.</li>
  </ul></div>
 </div>
</section>
"""
product("loan-balance.html", "경락잔금대출", "경락잔금대출",
    "낙찰받은 물건의 잔금 납부에 쓰는 자금입니다. 대금지급기한에 맞춰 실행 일정을 잡습니다.",
    [("대출 대상", "법원 경매 또는 온비드 공매에서 낙찰받은 개인·법인"),
     ("자금 용도", "매각대금 잔금 납부"),
     ("대출 한도", f"낙찰가와 담보 평가액 중 낮은 금액을 기준으로 산정 {F % '· 인정 비율 기재'}"),
     ("대출 기간", f"{F % '00개월 ~ 00개월'}"),
     ("상환 방식", "만기 일시상환 · 매각 또는 대환 시 조기상환 가능"),
     ("실행 시점", "대금 납부일에 근저당권 설정과 동시 실행"),
     ("취급 제외", "인수 부담이 담보 여력을 넘어서는 물건, 지분만 낙찰된 물건 등은 취급이 어려울 수 있습니다")],
    ["신분증", "매각허가결정문 또는 낙찰영수증", "매각물건명세서 · 현황조사서 · 감정평가서",
     "등기사항전부증명서", "전입세대확인서 (주거용인 경우)",
     "법인은 법인등기부, 사업자등록증, 최근 재무제표"], extra)

# ── NPL 매입자금대출 ───────────────────────────────────────
product("loan-npl.html", "NPL 매입자금대출", "NPL 매입자금대출",
    "담보부 부실채권을 매입할 때 필요한 자금을 다룹니다. 채권 실사 자료를 함께 검토합니다.",
    [("대출 대상", "대부업 등록을 마친 법인 또는 관련 법령상 채권 매입이 가능한 자<br>"
      "<span style='font-size:15px'>등록 없이 대부채권을 양수해 추심하는 것은 대부업법 위반입니다.</span>"),
     ("대상 채권", "부동산을 담보로 하는 담보부 채권 (무담보 채권은 취급하지 않습니다)"),
     ("대출 한도", "예상 회수액에서 선순위와 집행비용을 차감한 범위 내 개별 산정"),
     ("대출 기간", f"{F % '00개월 ~ 00개월'} · 배당 예정일을 고려해 설정"),
     ("상환 방식", "배당금 수령 시 상환 또는 만기 일시상환"),
     ("담보 설정", "이전받은 근저당권에 대한 질권 설정 등 개별 협의"),
     ("검토 자료", "채권양수도계약서(안), 채권원인서류, 담보 물건 등기부, 경매 진행 자료")],
    ["법인등기부 · 사업자등록증 · 대부업 등록증", "채권양수도계약서 또는 매각 안내문",
     "채권 잔액 확인서", "담보 부동산 등기사항전부증명서", "경매 사건 자료 (진행 중인 경우)",
     "최근 재무제표"])

# ── 이자율·비용 안내 ───────────────────────────────────────
body = page_hero(['<a href="loan-mortgage.html">대부상품</a>', "대부이자율·비용 안내"],
    "대부이자율 · 비용 안내",
    "이자에 포함되는 것, 따로 드는 실비, 연체했을 때 붙는 이율을 한자리에 정리했습니다.") + f"""
<section class="sec">
 <div class="wrap">
  <div class="legalcard rv">
    <p class="legalcard__t">대부업법 제9조에 따른 필수 표시사항</p>
    <div class="legalgrid">
      <dl><dt>상호 / 대표자</dt><dd>{CO['short']}<small>대표이사 {CO['ceo']}</small></dd></dl>
      <dl><dt>대부업 등록번호</dt><dd>{REG}<small>등록기관 {REGOR}</small></dd></dl>
      <dl><dt>대부이자율</dt><dd>{RATE} ~ 연 20.00%<small>연 이자율 환산 기준</small></dd></dl>
      <dl><dt>연체이자율</dt><dd>약정이자율 + 연 3%p 이내<small>연 20.00% 초과 불가</small></dd></dl>
      <dl><dt>이자 외 부대비용</dt><dd>담보권 설정·말소 비용<small>등록면허세·지방교육세·법무사 보수·감정평가 수수료·인지대 등 실비</small></dd></dl>
      <dl><dt>조기상환조건</dt><dd>중도상환수수료 {F % '0.00%'}<small>상환 시점·잔여기간에 따라 상이</small></dd></dl>
    </div>
    <p class="warnline"><span>{WARN1}</span><span>{WARN2}</span><span>{WARN3}</span></p>
  </div>
 </div>
</section>

<section class="sec sec--white">
 <div class="wrap split">
  <div class="rv">
    <p class="eyebrow">Interest</p>
    <h2 class="h2">이름이 무엇이든<br>이자는 이자입니다</h2>
    <p class="lead mt-m">대부업법은 대출과 관련해 받는 돈을 명목과 관계없이 이자로 봅니다.
    사례금이든 수수료든 할인금이든, 모두 합쳐 연 20.00%를 넘을 수 없습니다.
    이 한도를 넘겨 받은 이자는 무효이고, 이미 낸 돈은 원금에서 빼거나 돌려받을 수 있습니다.</p>
  </div>
  <div class="rv">
    <div class="tbl-scroll">
    <table class="tbl">
      <thead><tr><th>구분</th><th>항목</th></tr></thead>
      <tbody>
        <tr><th>이자로 보는 것</th><td>사례금, 할인금, 수수료, 공제금, 연체이자, 체당금 등
          <b>명칭과 관계없이</b> 대부와 관련해 받는 모든 금전</td></tr>
        <tr><th>이자로 보지 않는 것</th><td>담보권 설정에 드는 비용, 신용조회 비용<br>
          <span style="font-size:15px">실제로 지출된 금액에 한하며, 영수증으로 확인해 드립니다.</span></td></tr>
        <tr><th>한도 초과 시</th><td>초과분 이자 약정은 무효이며, 이미 지급한 초과 이자는
          원금 변제에 충당하거나 반환을 청구할 수 있습니다.</td></tr>
      </tbody>
    </table>
    </div>
  </div>
 </div>
</section>

<section class="sec">
 <div class="wrap">
  <p class="eyebrow rv">Example</p>
  <div class="split" style="align-items:end">
    <h2 class="h2 rv">상환 예시</h2>
    <p class="lead rv">법정 최고이자율인 연 20.00%를 적용했을 때의 금액입니다.
    실제 적용 이자율은 이보다 낮을 수 있으며, 심사 결과에 따라 정해집니다.</p>
  </div>
  <div class="tbl-scroll mt-l rv">
  <table class="tbl">
    <caption>대출금 1,000만원 · 연 20.00% · 12개월 기준 (부대비용 제외)</caption>
    <thead><tr><th>상환 방식</th><th>월 납입액</th><th>총 상환액</th><th>총 이자</th></tr></thead>
    <tbody>
      <tr><td><b>만기 일시상환</b><br><span style="font-size:15px">매월 이자만 납부, 만기에 원금 상환</span></td>
        <td class="num">166,667원</td><td class="num">12,000,000원</td><td class="num">2,000,000원</td></tr>
      <tr><td><b>원리금 균등분할</b><br><span style="font-size:15px">매월 같은 금액을 12회 납부</span></td>
        <td class="num">926,345원</td><td class="num">11,116,141원</td><td class="num">1,116,141원</td></tr>
    </tbody>
  </table>
  </div>
  <p class="formnote">위 금액은 이해를 돕기 위한 계산 예시입니다. 근저당권 설정비용 등 실비는 별도이며,
  중도에 상환하시면 이자 부담은 줄어듭니다.</p>
 </div>
</section>

<section class="sec sec--white">
 <div class="wrap">
  <p class="eyebrow rv">Costs</p>
  <h2 class="h2 rv">이자 외에 드는 비용</h2>
  <div class="tbl-scroll mt-m rv">
  <table class="tbl">
    <thead><tr><th>항목</th><th>부담 주체</th><th>설명</th></tr></thead>
    <tbody>
      <tr><td>등록면허세 · 지방교육세</td><td>차주</td><td>근저당권 설정 시 채권최고액을 기준으로 부과되는 세금</td></tr>
      <tr><td>등기신청 수수료</td><td>차주</td><td>등기소에 납부하는 수수료</td></tr>
      <tr><td>법무사 보수</td><td>차주</td><td>설정 및 말소 등기 대행 비용</td></tr>
      <tr><td>감정평가 수수료</td><td>차주</td><td>담보 평가를 위해 감정평가법인에 의뢰하는 경우 발생</td></tr>
      <tr><td>인지대</td><td>차주 · 대주 각 50%</td><td>인지세법에 따라 대출금액 구간별로 부과</td></tr>
      <tr><td>신용조회 비용</td><td>차주</td><td>신용정보 조회에 실제로 든 비용</td></tr>
      <tr><td>말소 비용</td><td>차주</td><td>상환 완료 후 근저당권 말소 등기에 드는 비용</td></tr>
    </tbody>
  </table>
  </div>
  <p class="formnote">위 항목은 실비 기준이며, 계약 전 조건 통지서에 예상 금액을 함께 안내해 드립니다.
  담보권 설정비용과 신용조회비용을 제외한 어떤 명목의 금전도 이자에 포함되어 최고금리 한도의 적용을 받습니다.</p>
 </div>
</section>

<section class="sec sec--navy">
 <div class="wrap split">
  <div class="rv"><h2 class="h2">과잉대부를<br>하지 않습니다</h2></div>
  <div class="rv">
    <p class="lead">대부업법은 대부업자가 거래 상대방의 소득·재산·부채 상황을 확인하고,
    상환 능력을 넘어서는 대부를 하지 못하도록 정하고 있습니다.
    저희는 이 확인을 형식적으로 하지 않습니다.</p>
    <ul class="ticks">
      <li>담보 여력과 별개로 이자를 감당하실 수 있는지 확인합니다.</li>
      <li>상환 재원이 매각 대금뿐이라면, 매각까지 걸릴 기간을 함께 계산합니다.</li>
      <li>무리라고 판단되면 실행하지 않고, 그 이유를 말씀드립니다.</li>
      <li>다른 대출로 돌려막는 구조라면 계약을 권하지 않습니다.</li>
    </ul>
    <div class="btn-row mt-m"><a class="btn btn--light" href="protection.html">금융소비자 보호 안내</a></div>
  </div>
 </div>
</section>
"""
build("loan-rates.html", "대부이자율 · 비용 안내",
      "대부이자율, 연체이자율, 이자로 보는 항목과 부대비용, 상환 예시를 안내합니다.",
      G, body, G, "대부이자율·비용 안내")
