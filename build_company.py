# -*- coding: utf-8 -*-
from hmksite import build, page_hero, CO, REG, REGOR, REGDT, F

G = "회사소개"

# ── 회사개요 ────────────────────────────────────────────────
body = page_hero(['<a href="company.html">회사소개</a>', "회사개요"], "회사개요",
    "경매·공매·NPL 물건의 권리관계를 분석하고, 부동산을 담보로 자금을 실행하는 등록 대부업자입니다.") + f"""
<section class="sec sec--white">
 <div class="wrap split">
  <div class="rv">
    <p class="eyebrow">Message</p>
    <h2 class="h2">남들이 손대지 않는<br>물건을 봅니다</h2>
    <p class="lead mt-m">대표이사 {CO['ceo']}</p>
  </div>
  <div class="rv">
    <p style="font-size:18px;line-height:2;color:var(--muted)">
      경매 법정에 나온 물건 중에는 일곱 번, 여덟 번씩 유찰되어 감정가의 20%까지 내려간 것들이 있습니다.
      값이 싸서 그렇게 된 것이 아닙니다. 유치권이 걸려 있거나, 법정지상권이 성립할 여지가 있거나,
      선순위 임차인이 남아 있어서 아무도 손대지 못한 물건들입니다.</p>
    <p class="mt-m" style="font-size:18px;line-height:2;color:var(--muted)">
      이런 물건은 두 가지가 있어야 정리됩니다. 권리관계를 정확히 읽는 눈과, 정리가 끝날 때까지 버틸 수 있는
      자금입니다. 둘 중 하나만 있으면 오히려 위험합니다. 권리분석 없이 자금만 넣으면 물건에 묶이고,
      분석만 하고 자금이 없으면 기일을 놓칩니다.</p>
    <p class="mt-m" style="font-size:18px;line-height:2;color:var(--muted)">
      {CO['full']}는 그 두 가지를 한자리에서 다루기 위해 만들어졌습니다.
      물건을 먼저 읽고, 정리 가능한 범위 안에서 담보 여력만큼 실행합니다.</p>
    <p class="mt-m" style="font-size:18px;line-height:2;color:var(--muted)">
      한 가지는 분명히 말씀드립니다. 저희는 갚으실 수 있는 만큼만 빌려드립니다.
      담보 여력을 넘어서는 대출은 고객께도 저희에게도 남는 것이 없습니다.
      법정 최고금리 안에서, 처음 안내드린 조건 그대로 계약합니다.</p>
    <p class="mt-m" style="font-size:17px;font-weight:700;color:var(--navy)">
      {CO['full']} 대표이사 {CO['ceo']}</p>
  </div>
 </div>
</section>

<section class="sec">
 <div class="wrap">
  <p class="eyebrow rv">Company</p>
  <h2 class="h2 rv">회사 정보</h2>
  <div class="tbl-scroll mt-m rv">
  <table class="tbl">
    <tbody>
      <tr><th>상호</th><td><b>{CO['full']}</b> (브랜드명 {CO['brand']})</td></tr>
      <tr><th>대표이사</th><td><b>{CO['ceo']}</b></td></tr>
      <tr><th>사업자등록번호</th><td class="num">{CO['bizno']}</td></tr>
      <tr><th>대부업 등록번호</th><td>{REG} <span style="color:var(--muted-2)">/ 등록기관 {REGOR}</span></td></tr>
      <tr><th>등록 유효기간</th><td>{REGDT}</td></tr>
      <tr><th>영위 업무</th><td>금전 대부 · 대부채권매입추심 {F % '(등록증 기재 범위에 따름)'}</td></tr>
      <tr><th>주요 취급</th><td>부동산 경매·공매 물건 담보대출, 경락잔금대출, 담보부 NPL 매입 및 매입자금</td></tr>
      <tr><th>본점 소재지</th><td>{CO['addr']}</td></tr>
      <tr><th>대표전화</th><td class="num">{CO['tel']}</td></tr>
      <tr><th>이메일</th><td>{CO['email']}</td></tr>
    </tbody>
  </table>
  </div>
  <p class="formnote">대부업 등록 사항은 금융감독원 <b>‘대부업 등록 대부업체 통합조회’</b>에서 상호 또는 등록번호로 직접 확인하실 수 있습니다.
  등록되지 않은 업체와의 거래는 법의 보호를 받기 어렵습니다.</p>
 </div>
</section>

<section class="sec sec--white">
 <div class="wrap">
  <p class="eyebrow rv">What we do</p>
  <div class="split" style="align-items:end">
    <h2 class="h2 rv">일하는 원칙</h2>
    <p class="lead rv">화려한 말보다 지킬 수 있는 약속이 낫다고 생각합니다.
    아래 네 가지는 상담 첫 통화부터 상환이 끝날 때까지 그대로 적용됩니다.</p>
  </div>
  <div class="grid grid--2 mt-l">
    <div class="card rv"><span class="card__no">원칙 01</span><h3>담보 여력 안에서만 실행합니다</h3>
      <p>선순위 채권과 인수 가능한 권리, 예상 회수액을 모두 반영한 뒤 남는 여력만큼만 한도를 잡습니다.
      한도를 억지로 늘려 드리지 않습니다.</p></div>
    <div class="card rv"><span class="card__no">원칙 02</span><h3>안내한 조건을 바꾸지 않습니다</h3>
      <p>조건 통지서에 적힌 이자율, 기간, 부대비용, 중도상환 조건 그대로 계약합니다.
      실행일에 조건이 달라지는 일은 없습니다.</p></div>
    <div class="card rv"><span class="card__no">원칙 03</span><h3>이자 외에 따로 받지 않습니다</h3>
      <p>수수료, 사례금, 컨설팅비 같은 명목으로 이자를 우회해 받지 않습니다.
      실비로 발생하는 항목은 영수증과 함께 정산합니다.</p></div>
    <div class="card rv"><span class="card__no">원칙 04</span><h3>추심은 법이 정한 방법으로만 합니다</h3>
      <p>채권의 공정한 추심에 관한 법률이 정한 절차와 시간을 지킵니다.
      가족이나 직장에 알리는 방식의 압박은 하지 않습니다.</p></div>
  </div>
 </div>
</section>
"""
build("company.html", "회사개요", f"{CO['full']} 회사 정보, 대표이사 인사말, 일하는 원칙을 안내합니다.",
      G, body, G, "회사개요")

# ── 연혁 ───────────────────────────────────────────────────
rows = [
    ("2025.08", "HMK홀딩스그룹, NPL 특수물건 거래 플랫폼 ‘반값NPL플랫폼’ 공개", True),
    ("2025.07", "개정 대부업법 시행에 맞춰 등록 요건·내부통제 기준 정비", True),
    (F % "0000.00", F % "대부업 등록 (등록기관 · 등록번호 기재)", False),
    (F % "0000.00", F % "법인 설립", False),
]
tr = "".join(f'<tr><th class="num">{d}</th><td>{t}</td></tr>' for d, t, _ in rows)
body = page_hero(['<a href="company.html">회사소개</a>', "연혁"], "연혁",
    "설립 이후의 주요 사항을 정리했습니다.") + f"""
<section class="sec">
 <div class="wrap">
  <div class="callout callout--warn rv">
    <h4>확정 전 항목이 포함되어 있습니다</h4>
    <p>표시된 부분은 등록증과 법인등기부의 실제 일자·번호로 교체해 주세요.
    연혁에는 확인 가능한 사실만 남기는 것이 대부업 광고 규제상 안전합니다.</p>
  </div>
  <div class="tbl-scroll mt-l rv">
  <table class="tbl">
    <caption>최근 순으로 표기</caption>
    <tbody>{tr}</tbody>
  </table>
  </div>
 </div>
</section>
"""
build("history.html", "연혁", f"{CO['full']}의 주요 연혁입니다.", G, body, G, "연혁")

# ── 그룹 안내 ──────────────────────────────────────────────
body = page_hero(['<a href="company.html">회사소개</a>', "그룹 안내"], "그룹 안내",
    "HMK홀딩스그룹 안에서 대부업 부문을 맡고 있습니다. 각 계열은 별도 법인으로 운영됩니다.") + f"""
<section class="sec sec--white">
 <div class="wrap split">
  <div class="rv">
    <p class="eyebrow">Group</p>
    <h2 class="h2">부동산을 사서<br>수익을 만들고<br>다시 투자합니다</h2>
  </div>
  <div class="rv">
    <p class="lead">HMK홀딩스그룹은 값이 크게 내려간 상업용 부동산을 확보하고, 그 공간을 수익이 나는 형태로
    바꾼 뒤, 확보된 임대수익을 근거로 자산을 재평가해 다음 물건에 재투자하는 구조로 운영됩니다.</p>
    <p class="lead mt-m">{CO['short']}는 이 흐름의 첫 단계, 즉 물건을 확보하는 단계에 자금을 대는 역할을 맡습니다.
    그룹의 다른 계열이 운영과 임대를 담당하고, 저희는 담보가 되는 부동산 자체를 봅니다.</p>
  </div>
 </div>
</section>

<section class="sec">
 <div class="wrap">
  <p class="eyebrow rv">Affiliates</p>
  <h2 class="h2 rv">계열 안내</h2>
  <div class="grid grid--3 mt-l">
    <div class="card rv" style="border-color:var(--orange);border-width:1.5px">
      <span class="card__no">대부업 부문</span><h3>{CO['brand']}</h3>
      <p>{CO['full']}. 경매·공매·NPL 물건에 대한 담보대출과 담보부 부실채권 매입을 다룹니다.</p></div>
    <div class="card rv"><span class="card__no">공유창고</span><h3>HMK 스토리지</h3>
      <p>지하 유휴공간을 무인 공유보관시설로 전환해 운영합니다. 브랜드 ‘오렌지 공유창고’.</p></div>
    <div class="card rv"><span class="card__no">유통</span><h3>HMK 오렌지마켓</h3>
      <p>창고형 할인 판매 매장을 운영합니다.</p></div>
    <div class="card rv"><span class="card__no">커머스</span><h3>HMK 라이브커머스</h3>
      <p>라이브 방송 스튜디오를 운영하며 판매 채널을 함께 운용합니다.</p></div>
    <div class="card rv"><span class="card__no">커머스</span><h3>HMK E커머스</h3>
      <p>온라인 판매 채널을 담당합니다.</p></div>
    <div class="card rv"><span class="card__no">플랫폼</span><h3>반값NPL플랫폼</h3>
      <p>유치권·법정지상권 등 특수물건 정보를 다루는 거래 플랫폼입니다. 운영사는 HMK홀딩스입니다.</p></div>
  </div>
  <div class="callout mt-l rv">
    <h4>계열은 각각 독립된 법인입니다</h4>
    <p>각 계열사는 별도의 법인격을 가지며, 계약 상대방과 채무 관계도 법인별로 구분됩니다.
    {CO['short']}와 체결하시는 대부계약의 당사자는 {CO['full']}입니다.
    이 페이지의 그룹 소개는 회사 배경을 안내하기 위한 것이며, 다른 계열사의 지분이나 증권을 권유하는 내용이 아닙니다.</p>
  </div>
 </div>
</section>
"""
build("group.html", "그룹 안내", "HMK홀딩스그룹 계열 구성과 대부업 부문의 역할을 안내합니다.",
      G, body, G, "그룹 안내")

# ── 오시는 길 ──────────────────────────────────────────────
body = page_hero(['<a href="company.html">회사소개</a>', "오시는 길"], "오시는 길",
    "방문 상담은 사전에 연락 주시면 자료를 미리 준비해 두겠습니다.") + f"""
<section class="sec">
 <div class="wrap split">
  <div class="rv">
    <p class="eyebrow">Location</p>
    <h2 class="h2">본점</h2>
    <dl class="mt-m">
      <div class="crow"><dt>주소</dt><dd>{CO['addr']}</dd></div>
      <div class="crow"><dt>대표전화</dt><dd><b>{CO['tel']}</b></dd></div>
      <div class="crow"><dt>이메일</dt><dd>{CO['email']}</dd></div>
      <div class="crow"><dt>상담 시간</dt><dd>평일 09:00 ~ 18:00 (점심 12:00 ~ 13:00)<br>
        <span style="font-size:15px;color:var(--muted-2)">토·일요일 및 공휴일 휴무</span></dd></div>
      <div class="crow"><dt>가까운 역</dt><dd>{F % '지하철 노선·출구 안내를 넣어주세요'}</dd></div>
      <div class="crow"><dt>주차</dt><dd>{F % '건물 주차장 이용 안내를 넣어주세요'}</dd></div>
    </dl>
    <div class="btn-row mt-m">
      <a class="btn btn--primary" href="contact.html">방문 전 상담 신청</a>
      <a class="btn btn--ghost" href="tel:{CO['tel'].replace('-','')}">전화 걸기</a>
    </div>
  </div>
  <div class="rv">
    <div style="background:#fff;border:1px solid var(--line);border-radius:var(--radius);overflow:hidden">
      <div style="aspect-ratio:4/3;background:var(--navy-050);display:flex;align-items:center;justify-content:center;
        flex-direction:column;gap:10px;color:var(--muted);text-align:center;padding:24px">
        <b style="font-size:17px;color:var(--navy)">지도 삽입 영역</b>
        <span style="font-size:15px;line-height:1.8">네이버 지도 또는 카카오맵에서 ‘지도 퍼가기(iframe)’ 코드를 복사해<br>
        이 자리에 붙여넣으면 됩니다.</span>
      </div>
      <div style="padding:18px 22px;border-top:1px solid var(--line)">
        <p style="font-size:15.5px;color:var(--muted)">{CO['addr']}</p>
      </div>
    </div>
  </div>
 </div>
</section>
"""
build("location.html", "오시는 길", f"{CO['full']} 본점 위치와 상담 시간 안내입니다.",
      G, body, G, "오시는 길")
