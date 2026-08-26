# -*- coding: utf-8 -*-
from hmksite import build, page_hero, CO, REG, REGOR, PIC, F, WARN1, WARN2, WARN3

G = "고객지원"

# ── 공지사항 ───────────────────────────────────────────────
notices = [
    ("공지", "홈페이지를 새로 열었습니다", "상품 조건과 이자율, 부대비용을 한눈에 보실 수 있도록 정리했습니다.", "2026-08-26"),
    ("중요", "당사 직원 사칭 주의 안내", "대출과 관련해 수수료·보증금·선입금을 요구하는 연락은 모두 사칭입니다. 대표전화로 확인해 주세요.", "2026-08-20"),
    ("공지", "법정 최고이자율 연 20% 안내", "2021년 7월 7일 이후 체결·갱신되는 대부계약의 이자율은 연 20%를 넘을 수 없습니다.", "2026-08-01"),
    ("공지", "개정 대부업법 시행에 따른 내부 기준 정비", "2025년 7월 22일 시행된 개정 대부업법에 맞춰 등록 요건과 이용자 보호 기준을 정비했습니다.", "2026-07-22"),
]
li = "".join(
    f'<li><div><b><span class="tag {"" if t=="중요" else "tag--navy"}">{t}</span>{ttl}</b>'
    f'<p>{d}</p></div><time>{dt}</time></li>' for t, ttl, d, dt in notices)
body = page_hero(['<a href="notice.html">고객지원</a>', "공지사항"], "공지사항",
    "제도 변경과 이용 안내를 올립니다.") + f"""
<section class="sec"><div class="wrap">
  <ul class="list rv">{li}</ul>
  <p class="formnote">게시글 관리가 필요하시면 이 목록을 그대로 두고 항목만 추가·삭제하시면 됩니다.</p>
</div></section>
"""
build("notice.html", "공지사항", f"{CO['brand']} 공지사항입니다.", G, body, G, "공지사항")

# ── 언론보도 ───────────────────────────────────────────────
body = page_hero(['<a href="notice.html">고객지원</a>', "언론보도"], "언론보도",
    "HMK홀딩스그룹과 관련해 보도된 기사입니다.") + f"""
<section class="sec"><div class="wrap">
  <ul class="list rv">
    <li><div><b><span class="tag tag--navy">국제뉴스</span>HMK홀딩스, 반값NPL플랫폼으로 NPL시장 진출</b>
      <p>유치권·법정지상권·가등기·가처분 등 권리관계 해소 경험을 바탕으로 한 NPL 특수물건 정보 플랫폼을 공개했다는 내용입니다.</p>
      <p style="margin-top:8px"><a href="https://www.gukjenews.com/news/articleView.html?idxno=3360231"
        target="_blank" rel="noopener" style="color:var(--orange);font-weight:700;font-size:15px">기사 원문 보기 →</a></p></div>
      <time>2025-08-27</time></li>
  </ul>
  <div class="callout callout--warn mt-l rv">
    <h4>보도자료를 추가하실 때</h4>
    <p>대부업 광고 규제상, 언론보도 인용에도 이자율·수익률을 단정하는 표현이나
    “최저금리”, “누구나 대출”, “당일 승인” 같은 문구가 들어가지 않도록 해 주세요.
    기사 제목과 요약, 원문 링크만 두는 지금 형태가 가장 안전합니다.</p>
  </div>
</div></section>
"""
build("press.html", "언론보도", "HMK홀딩스그룹 관련 언론 보도입니다.", G, body, G, "언론보도")

# ── FAQ ────────────────────────────────────────────────────
faqs = [
    ("등록된 대부업체가 맞는지 어떻게 확인하나요?",
     f"금융감독원 ‘대부업 등록 대부업체 통합조회’에서 상호나 등록번호로 검색하시면 됩니다. "
     f"저희 등록번호는 {REG}이고 등록기관은 {REGOR}입니다. "
     "등록되지 않은 업체와의 거래는 법의 보호를 받기 어려우니 어떤 업체든 먼저 확인해 보시길 권합니다."),
    ("이자는 최대 얼마까지 받을 수 있나요?",
     "연 20.00%가 상한입니다. 2021년 7월 7일부터 적용되고 있고, 수수료·사례금·공제금 등 "
     "명목이 무엇이든 대출과 관련해 받는 돈은 모두 이자로 계산됩니다. "
     "담보권 설정비용과 신용조회비용만 예외로 실비 처리됩니다."),
    ("신용대출도 받을 수 있나요?",
     "취급하지 않습니다. 저희 상품은 모두 부동산을 담보로 합니다. "
     "무담보 자금이 필요하시면 서민금융진흥원(1397)에서 정책금융상품 이용 가능 여부를 먼저 확인해 보시길 권합니다."),
    ("경매에서 낙찰받았는데 잔금 날짜가 얼마 남지 않았습니다.",
     "매각허가결정문이나 낙찰영수증, 사건 자료를 보내 주시면 바로 검토를 시작합니다. "
     "다만 등기부와 명세서 확인, 담보 평가에 시간이 필요하므로 기한이 임박할수록 실행이 어려워집니다. "
     "가능하면 입찰 전에 한도를 미리 확인해 두시는 편이 좋습니다."),
    ("후순위인데도 대출이 되나요?",
     "선순위 채권액과 인수해야 할 권리를 뺀 뒤 담보 여력이 남아 있으면 검토합니다. "
     "여력이 없으면 실행하지 않습니다. 무리하게 한도를 늘려 드리지 않는 것이 저희 원칙입니다."),
    ("상담만 받아도 신용점수가 내려가나요?",
     "신용조회에 동의하시면 조회 기록이 남고, 대출을 실행하시면 신용평점이 내려갈 수 있습니다. "
     "조회 전에 반드시 동의 여부를 여쭙고, 동의하지 않으셔도 일반적인 상담은 가능합니다."),
    ("중도에 갚으면 수수료가 붙나요?",
     f"중도상환수수료는 {F % '0.00%'}이며 상환 시점과 잔여기간에 따라 달라집니다. "
     "계약 전 조건 통지서에 정확한 요율을 적어 드리고, 계약서에도 동일하게 기재됩니다."),
    ("연체하면 어떻게 되나요?",
     "약정이자율에 연 3%p를 더한 이율이 적용되며, 그 값이 연 20.00%를 넘더라도 연 20.00%까지만 적용합니다. "
     "연체가 이어지면 담보권 실행 절차로 넘어갈 수 있습니다. "
     "상환이 어려워지시면 연체되기 전에 먼저 연락 주십시오. 조정할 수 있는 방법을 함께 찾습니다."),
    ("중개수수료를 요구받았습니다.",
     "중개수수료를 요구하거나 받는 것은 불법입니다. 저희는 어떤 명목으로도 별도의 중개수수료를 받지 않습니다. "
     "직원이나 대리인을 사칭한 요구를 받으셨다면 즉시 대표전화로 확인해 주시고, "
     "금융감독원(1332) 또는 경찰(112)에 신고하실 수 있습니다."),
    ("추심 연락이 불편합니다.",
     "채권의 공정한 추심에 관한 법률이 정한 절차와 시간을 지킵니다. "
     "폭행·협박, 반복적인 야간 연락, 가족이나 직장에 채무 사실을 알리는 행위는 모두 금지되어 있습니다. "
     "부당한 추심을 받으셨다면 금융감독원(1332→3번)이나 대한법률구조공단(132)에 채무자대리인 무료 지원을 신청하실 수 있습니다."),
]
acc = "".join(
    f'<div class="acc__i"><button class="acc__q" type="button"><span>Q{i+1:02d}</span>{q}</button>'
    f'<div class="acc__a">{a}</div></div>' for i, (q, a) in enumerate(faqs))
body = page_hero(['<a href="notice.html">고객지원</a>', "자주 묻는 질문"], "자주 묻는 질문",
    "상담 전에 많이 물어보시는 것들을 모았습니다.") + f"""
<section class="sec"><div class="wrap">
  <div class="acc rv">{acc}</div>
  <div class="callout mt-l rv">
    <h4>여기 없는 내용은 직접 물어보세요</h4>
    <p>물건마다 사정이 달라서 일반적인 답변으로는 부족한 경우가 많습니다.
    대표전화 <b>{CO['tel']}</b> 또는 상담 신청서를 이용해 주세요.</p>
    <div class="btn-row mt-s"><a class="btn btn--navy" href="contact.html">상담 신청</a></div>
  </div>
</div></section>
"""
build("faq.html", "자주 묻는 질문", "대부이자율, 담보 조건, 연체와 추심에 대해 자주 묻는 질문을 정리했습니다.",
      G, body, G, "자주 묻는 질문")

# ── 금융소비자 보호 ────────────────────────────────────────
body = page_hero(['<a href="notice.html">고객지원</a>', "금융소비자 보호"], "금융소비자 보호",
    "빌리기 전에 확인하실 것과, 문제가 생겼을 때 도움받을 수 있는 곳을 정리했습니다.") + f"""
<section class="sec sec--white">
 <div class="wrap split">
  <div class="rv"><p class="eyebrow">Before</p><h2 class="h2">계약 전에<br>확인해 주세요</h2>
    <p class="lead mt-m">아래 다섯 가지만 확인하셔도 대부분의 피해는 막을 수 있습니다.</p></div>
  <div class="rv"><ul class="ticks">
    <li><b>등록업체인지 확인</b> — 금융감독원 대부업체 통합조회에서 상호와 등록번호를 검색해 보세요.
      등록되지 않은 업체는 2025년 7월 개정법에 따라 ‘불법사금융업자’로 규정됩니다.</li>
    <li><b>이자율이 연 20%를 넘지 않는지 확인</b> — 수수료·사례금 등을 모두 합해 계산해야 합니다.</li>
    <li><b>선입금 요구는 거절</b> — 대출을 미끼로 보증금, 공증비, 수수료를 먼저 요구하면 사기입니다.</li>
    <li><b>계약서를 받아 보관</b> — 대부업자는 계약서를 교부할 의무가 있습니다. 받지 못했다면 요구하세요.</li>
    <li><b>정책금융을 먼저 확인</b> — 서민금융진흥원(1397)에서 저금리 상품 이용 가능 여부를 먼저 알아보세요.</li>
  </ul></div>
 </div>
</section>

<section class="sec">
 <div class="wrap">
  <p class="eyebrow rv">Debt collection</p>
  <div class="split" style="align-items:end">
    <h2 class="h2 rv">추심 과정에서<br>금지된 행위</h2>
    <p class="lead rv">채권의 공정한 추심에 관한 법률은 아래 행위를 금지하고 있습니다.
    저희 직원이든 위임받은 자든 이 선을 넘으면 즉시 알려 주십시오.</p>
  </div>
  <div class="grid grid--3 mt-l">
    <div class="card rv"><h3>폭행 · 협박</h3><p>폭행, 협박, 체포, 감금하거나 그런 위협을 가하는 행위</p></div>
    <div class="card rv"><h3>제3자에게 알리기</h3><p>채무자 외의 사람에게 채무 사실을 알리거나, 관계인에게 대신 갚으라고 요구하는 행위</p></div>
    <div class="card rv"><h3>반복적 연락</h3><p>정당한 사유 없이 반복적으로 연락해 공포심이나 불안감을 주는 행위</p></div>
    <div class="card rv"><h3>심야 방문 · 연락</h3><p>오후 9시부터 다음 날 오전 8시 사이에 방문하거나 연락하는 행위</p></div>
    <div class="card rv"><h3>거짓 표시</h3><p>법적 절차가 진행 중인 것처럼 꾸미거나 소속·자격을 속이는 행위</p></div>
    <div class="card rv"><h3>부당한 비용 전가</h3><p>법에서 정하지 않은 추심 비용을 채무자에게 떠넘기는 행위</p></div>
  </div>
 </div>
</section>

<section class="sec sec--navy">
 <div class="wrap">
  <p class="eyebrow rv">Help</p>
  <div class="split" style="align-items:end">
    <h2 class="h2 rv">도움받을 수 있는 곳</h2>
    <p class="lead rv">불법 추심이나 최고금리 위반 피해를 입으셨다면 아래 기관에서 무료로 지원받으실 수 있습니다.
    계약서, 통화·문자 기록, 입출금 내역을 먼저 챙겨 두세요.</p>
  </div>
  <div class="tbl-scroll mt-l rv">
  <table class="tbl">
    <thead><tr><th>기관</th><th>번호</th><th>지원 내용</th></tr></thead>
    <tbody>
      <tr><th>금융감독원 불법사금융신고센터</th><td class="num">1332 → 3번</td>
        <td>불법사금융 신고, 채무자대리인 무료 지원 신청, 계약 무효화 소송 지원</td></tr>
      <tr><th>대한법률구조공단</th><td class="num">132</td>
        <td>법률 상담, 채무자대리인 선임, 부당이득 반환·손해배상 소송 지원</td></tr>
      <tr><th>서민금융진흥원</th><td class="num">1397</td>
        <td>정책서민금융상품 안내, 채무자대리인 지원 신청</td></tr>
      <tr><th>신용회복위원회</th><td class="num">1600-5500</td>
        <td>채무조정 상담, 불법사금융 피해 상담</td></tr>
      <tr><th>경찰청</th><td class="num">112</td><td>불법 추심·협박 등 범죄 피해 신고</td></tr>
    </tbody>
  </table>
  </div>
 </div>
</section>

<section class="sec sec--white">
 <div class="wrap split">
  <div class="rv"><p class="eyebrow">Complaint</p><h2 class="h2">민원 접수</h2>
    <p class="lead mt-m">저희와의 거래에서 불편하셨던 점은 먼저 알려 주십시오.
    접수된 민원은 담당자가 확인해 처리 결과를 회신해 드립니다.
    회사의 처리 결과에 동의하지 않으시면 금융감독원에 민원을 제기하실 수 있습니다.</p></div>
  <div class="rv">
    <dl>
      <div class="crow"><dt>민원 담당</dt><dd>{PIC}</dd></div>
      <div class="crow"><dt>전화</dt><dd><b>{CO['tel']}</b></dd></div>
      <div class="crow"><dt>이메일</dt><dd>{CO['email']}</dd></div>
      <div class="crow"><dt>주소</dt><dd>{CO['addr']}</dd></div>
      <div class="crow"><dt>처리 기간</dt><dd>접수일로부터 {F % '00'}영업일 이내 회신</dd></div>
    </dl>
    <p class="formnote">{WARN1} {WARN2} {WARN3}</p>
  </div>
 </div>
</section>
"""
build("protection.html", "금융소비자 보호",
      "계약 전 확인사항, 불법 채권추심 금지행위, 피해 시 도움받을 수 있는 기관을 안내합니다.",
      G, body, G, "금융소비자 보호")

# ── 상담 신청 ──────────────────────────────────────────────
body = page_hero(["상담문의"], "상담 신청",
    "사건번호나 물건관리번호만 주셔도 됩니다. 검토 가능 여부부터 먼저 알려드립니다.") + f"""
<section class="sec">
 <div class="wrap split">
  <div class="rv">
    <p class="eyebrow">Contact</p>
    <h2 class="h2">바로 통화가<br>빠릅니다</h2>
    <p class="lead mt-m">급하신 경우에는 전화가 가장 빠릅니다.
    자료를 이미 갖고 계시면 이메일로 보내 주셔도 됩니다.</p>
    <dl class="mt-m">
      <div class="crow"><dt>대표전화</dt><dd><b>{CO['tel']}</b></dd></div>
      <div class="crow"><dt>이메일</dt><dd>{CO['email']}</dd></div>
      <div class="crow"><dt>상담 시간</dt><dd>평일 09:00 ~ 18:00<br>
        <span style="font-size:15px;color:var(--muted-2)">토·일요일 및 공휴일 휴무</span></dd></div>
      <div class="crow"><dt>주소</dt><dd>{CO['addr']}</dd></div>
    </dl>
    <div class="callout callout--warn mt-m">
      <h4>선입금 요구는 모두 사칭입니다</h4>
      <p>저희는 대출과 관련해 보증금, 수수료, 공증비 등 어떤 명목의 돈도 먼저 받지 않습니다.
      그런 요구를 받으셨다면 즉시 대표전화로 확인해 주십시오.</p>
    </div>
  </div>

  <div class="rv">
    <form class="form" id="consultForm" novalidate>
      <h3 class="h3" style="margin-bottom:6px">상담 신청서</h3>
      <p style="font-size:15px;color:var(--muted);margin-bottom:24px">* 표시는 필수 입력 항목입니다.</p>

      <div class="field--row">
        <div class="field"><label for="name">성함 <i>*</i></label>
          <input type="text" id="name" name="name" required autocomplete="name"></div>
        <div class="field"><label for="phone">연락처 <i>*</i></label>
          <input type="tel" id="phone" name="phone" required placeholder="010-0000-0000" autocomplete="tel"></div>
      </div>

      <div class="field--row">
        <div class="field"><label for="type">문의 유형 <i>*</i></label>
          <select id="type" name="type" required>
            <option value="">선택해 주세요</option>
            <option>부동산담보대출</option>
            <option>경락잔금대출</option>
            <option>NPL 매입자금대출</option>
            <option>NPL 채권 매각 문의</option>
            <option>권리분석 상담</option>
            <option>기타</option>
          </select></div>
        <div class="field"><label for="case">사건번호 / 물건관리번호</label>
          <input type="text" id="case" name="case" placeholder="예) 2026타경12345"></div>
      </div>

      <div class="field"><label for="addr">물건 소재지</label>
        <input type="text" id="addr" name="addr" placeholder="시·군·구까지만 적으셔도 됩니다"></div>

      <div class="field"><label for="msg">문의 내용</label>
        <textarea id="msg" name="msg" placeholder="필요하신 금액, 일정, 물건 상황 등을 적어 주세요."></textarea></div>

      <div class="field">
        <label class="agree">
          <input type="checkbox" id="agree" name="agree">
          <span>개인정보 수집·이용에 동의합니다. 수집 항목은 성함·연락처·문의 내용이며,
          상담 및 상품 안내 목적으로만 사용하고 목적 달성 후 지체 없이 파기합니다.
          동의를 거부하실 수 있으나 이 경우 상담 신청이 제한됩니다.
          자세한 내용은 <a href="privacy.html">개인정보처리방침</a>을 확인해 주세요.</span>
        </label>
      </div>

      <button class="btn btn--primary" type="submit" style="width:100%">상담 신청하기</button>
      <p id="formMsg" class="formnote" role="status" aria-live="polite"></p>
      <p class="formnote" style="border-top:1px solid var(--line-2);padding-top:14px">
        신청서 제출은 대출 신청이 아니며, 접수만으로 승인이 결정되지 않습니다.
        실제 조건은 담보 평가와 상환 능력 심사 결과에 따라 정해집니다.<br>
        <b style="color:var(--orange-700)">{WARN1} {WARN2} {WARN3}</b></p>
    </form>
  </div>
 </div>
</section>
"""
build("contact.html", "상담 신청", f"{CO['brand']} 담보대출·NPL 상담 신청과 연락처 안내입니다.",
      "상담문의", body)

# ── 개인정보처리방침 ───────────────────────────────────────
body = page_hero(["개인정보처리방침"], "개인정보처리방침",
    "이용자의 개인정보를 어떻게 수집하고 다루는지 알려드립니다.") + f"""
<section class="sec"><div class="wrap"><div class="doc rv">
<p>{CO['full']}(이하 ‘회사’)는 「개인정보 보호법」, 「신용정보의 이용 및 보호에 관한 법률」,
「대부업 등의 등록 및 금융이용자 보호에 관한 법률」 등 관계 법령을 준수하며,
이용자의 개인정보를 보호하기 위해 다음과 같은 처리방침을 두고 있습니다.</p>

<h2>제1조 (수집하는 개인정보 항목 및 수집 방법)</h2>
<p>회사는 다음 항목을 수집합니다.</p>
<ul>
  <li>홈페이지 상담 신청 시: 성명, 연락처, 문의 내용, 물건 정보(사건번호·소재지)</li>
  <li>대부계약 체결 시: 성명, 생년월일, 주소, 연락처, 직업·소득 정보, 재산 및 부채 현황,
    신용정보, 계좌 정보, 담보 물건에 관한 정보</li>
  <li>자동 수집 항목: 접속 IP, 브라우저 종류, 방문 일시, 서비스 이용 기록</li>
</ul>
<p>수집 방법은 홈페이지 입력, 서면 양식, 전화·이메일 상담, 신용정보집중기관 조회입니다.</p>

<h2>제2조 (개인정보의 처리 목적)</h2>
<ol>
  <li>상담 접수 및 응대, 상품 안내</li>
  <li>대부계약 체결 여부 판단을 위한 상환 능력 확인 및 심사</li>
  <li>대부계약의 체결·유지·이행·관리, 채권 회수</li>
  <li>법령상 의무 이행 및 감독기관 보고</li>
  <li>민원 처리 및 분쟁 대응</li>
</ol>

<h2>제3조 (개인정보의 보유 및 이용기간)</h2>
<p>수집·이용 목적이 달성되면 지체 없이 파기합니다. 다만 관계 법령에 따라 보존이 필요한 경우
아래 기간 동안 보관합니다.</p>
<ul>
  <li>대부계약서 및 계약 관계 서류: 채무 변제일 이후 2년 (대부업법)</li>
  <li>신용정보 관련 기록: 관계 법령이 정한 기간</li>
  <li>계약 또는 청약철회 등에 관한 기록: 5년 (전자상거래법)</li>
  <li>소비자 불만 또는 분쟁 처리에 관한 기록: 3년 (전자상거래법)</li>
  <li>상담 신청 정보(계약 미체결 시): {F % '접수일로부터 00개월'}</li>
</ul>

<h2>제4조 (개인정보의 제3자 제공)</h2>
<p>회사는 이용자의 동의가 있거나 법령에 특별한 규정이 있는 경우를 제외하고 개인정보를
제3자에게 제공하지 않습니다. 제공이 필요한 경우 제공받는 자, 제공 목적, 제공 항목,
보유 기간을 알리고 별도로 동의를 받습니다.</p>

<h2>제5조 (개인정보 처리의 위탁)</h2>
<p>회사는 서비스 제공을 위해 필요한 범위에서 업무를 위탁할 수 있으며, 위탁 시 수탁자와
개인정보 보호에 관한 사항을 계약으로 정하고 관리·감독합니다.
위탁 내용이 변경되면 이 방침을 통해 알려드립니다.</p>
<ul>
  <li>{F % '수탁자 및 위탁 업무 내용을 기재해 주세요 (예: 등기 대행, 문자 발송, 서버 호스팅)'}</li>
</ul>

<h2>제6조 (정보주체의 권리와 행사 방법)</h2>
<p>이용자는 언제든지 개인정보의 열람, 정정, 삭제, 처리정지를 요구할 수 있습니다.
요구는 서면, 전화, 이메일로 하실 수 있으며 회사는 지체 없이 조치합니다.
다만 법령에 따라 보존 의무가 있는 정보는 삭제가 제한될 수 있습니다.</p>

<h2>제7조 (개인정보의 파기)</h2>
<p>보유기간이 지나거나 처리 목적이 달성되면 지체 없이 파기합니다.
전자적 파일은 복구할 수 없는 방법으로 삭제하고, 종이 문서는 분쇄하거나 소각합니다.</p>

<h2>제8조 (개인정보의 안전성 확보 조치)</h2>
<ul>
  <li>개인정보 취급 직원의 최소화 및 정기 교육</li>
  <li>접근 권한 관리 및 접속기록 보관</li>
  <li>고유식별정보 등 중요 정보의 암호화 저장·전송</li>
  <li>백신 프로그램 설치 및 주기적 점검</li>
  <li>개인정보 보관 장소에 대한 물리적 접근 통제</li>
</ul>

<h2>제9조 (쿠키의 사용)</h2>
<p>회사는 이용 편의를 위해 쿠키를 사용할 수 있습니다. 이용자는 브라우저 설정에서
쿠키 저장을 거부할 수 있으며, 이 경우 일부 기능 이용에 제한이 있을 수 있습니다.</p>

<h2>제10조 (개인정보 보호책임자)</h2>
<ul>
  <li>개인정보 보호책임자: {PIC}</li>
  <li>연락처: {CO['tel']} / {CO['email']}</li>
  <li>주소: {CO['addr']}</li>
</ul>

<h2>제11조 (권익침해 구제 방법)</h2>
<p>개인정보 침해로 인한 상담이나 신고가 필요하시면 아래 기관에 문의하실 수 있습니다.</p>
<ul>
  <li>개인정보분쟁조정위원회 1833-6972 (www.kopico.go.kr)</li>
  <li>개인정보침해신고센터 국번없이 118 (privacy.kisa.or.kr)</li>
  <li>대검찰청 사이버수사과 국번없이 1301</li>
  <li>경찰청 사이버수사국 국번없이 182</li>
</ul>

<h2>제12조 (방침의 변경)</h2>
<p>이 방침은 {F % '0000년 00월 00일'}부터 적용됩니다.
법령이나 회사 정책 변경에 따라 내용이 바뀌는 경우 시행 7일 전부터 홈페이지에 공지합니다.</p>
</div></div></section>
"""
build("privacy.html", "개인정보처리방침", f"{CO['full']} 개인정보처리방침입니다.", "", body)

# ── 이용약관 ───────────────────────────────────────────────
body = page_hero(["이용약관"], "이용약관",
    "홈페이지 이용에 관한 기본적인 사항을 정합니다.") + f"""
<section class="sec"><div class="wrap"><div class="doc rv">
<h2>제1조 (목적)</h2>
<p>이 약관은 {CO['full']}(이하 ‘회사’)가 운영하는 홈페이지의 이용 조건과 절차,
회사와 이용자의 권리·의무를 정하는 것을 목적으로 합니다.</p>

<h2>제2조 (약관의 효력과 변경)</h2>
<p>이 약관은 홈페이지에 게시함으로써 효력이 발생합니다. 회사는 필요한 경우 관계 법령을 위반하지 않는
범위에서 약관을 변경할 수 있으며, 변경 시 시행일과 변경 내용을 사전에 공지합니다.</p>

<h2>제3조 (홈페이지 정보의 성격)</h2>
<ol>
  <li>홈페이지에 게시된 상품 정보는 일반적인 안내이며, 특정인에 대한 대출 승인이나
    조건을 확정하는 것이 아닙니다.</li>
  <li>실제 대출 조건은 담보 평가와 상환 능력 심사 결과에 따라 개별적으로 결정됩니다.</li>
  <li>경매·공매·NPL에 관한 설명은 이해를 돕기 위한 일반적인 내용이며,
    개별 사건에 대한 법률 자문이나 투자 권유가 아닙니다.</li>
</ol>

<h2>제4조 (이용자의 의무)</h2>
<ol>
  <li>이용자는 상담 신청 시 사실에 부합하는 정보를 제공해야 합니다.</li>
  <li>타인의 명의나 정보를 도용해서는 안 됩니다.</li>
  <li>홈페이지의 게시물을 무단으로 복제·배포하거나 상업적으로 이용해서는 안 됩니다.</li>
</ol>

<h2>제5조 (회사의 의무)</h2>
<p>회사는 관계 법령과 이 약관이 정하는 바에 따라 안정적으로 서비스를 제공하며,
이용자의 개인정보를 보호하기 위해 노력합니다.</p>

<h2>제6조 (게시물의 저작권)</h2>
<p>홈페이지에 게시된 콘텐츠의 저작권은 회사에 있습니다.
회사의 사전 동의 없이 이를 복제, 전송, 출판, 배포할 수 없습니다.</p>

<h2>제7조 (면책)</h2>
<ol>
  <li>회사는 천재지변, 통신 장애 등 불가항력으로 서비스를 제공할 수 없는 경우 책임을 지지 않습니다.</li>
  <li>이용자가 홈페이지의 일반적인 정보를 근거로 내린 판단의 결과에 대해서는
    회사가 책임을 지지 않습니다. 개별 사안은 반드시 상담과 심사를 거쳐 주시기 바랍니다.</li>
</ol>

<h2>제8조 (분쟁의 해결)</h2>
<p>이 약관과 관련한 분쟁은 대한민국 법령을 준거법으로 하며,
회사의 본점 소재지를 관할하는 법원을 관할 법원으로 합니다.</p>

<h2>부칙</h2>
<p>이 약관은 {F % '0000년 00월 00일'}부터 시행합니다.</p>
</div></div></section>
"""
build("terms.html", "이용약관", f"{CO['full']} 홈페이지 이용약관입니다.", "", body)
