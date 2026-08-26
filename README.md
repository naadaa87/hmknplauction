# HMK대부 홈페이지

에이치엠케이엠엔엘대부 주식회사 공식 홈페이지 (정적 사이트)

- 전체 20개 페이지 · 빌드 도구 없이 HTML/CSS/JS만으로 동작
- GitHub + Cloudflare Pages 배포 기준으로 만들었습니다
- 모든 링크가 상대경로라 폴더째 열어도 로컬에서 그대로 확인됩니다

---

## 1. 가장 먼저 채워야 할 값

홈페이지에 **주황색 밑줄**로 표시된 부분이 전부 미확정 값입니다.
소스에서는 `<span class="fill">…</span>` 으로 되어 있습니다.

값을 모두 확정하신 뒤에는 `assets/css/style.css` 에서 아래 규칙만 지우면
표시가 사라지고 일반 텍스트로 보입니다.

```css
.fill{
  background:var(--orange-050);
  box-shadow:inset 0 -2px 0 rgba(231,109,39,.45);
  padding:0 4px;border-radius:2px;
}
```

### 반드시 입력해야 하는 항목

| 항목 | 위치 | 비고 |
|---|---|---|
| **대부업 등록번호** | `hmksite.py` 의 `REG` | 미기재 시 과태료 대상 |
| **등록기관** | `hmksite.py` 의 `REGOR` | 금감원 / 시·도지사 |
| **등록 유효기간** | `hmksite.py` 의 `REGDT` | 등록일로부터 3년 |
| **최저 대부이자율** | `hmksite.py` 의 `RATE` | 현재 `연 0.00%` |
| **중도상환수수료율** | `hmksite.py` 안 `F % '0.00%'` | 3곳 |
| **개인정보 보호책임자** | `hmksite.py` 의 `PIC` | 성명 또는 직위 |
| 상품별 한도·기간 | `build_loan.py` | 3개 상품 |
| 연혁 실제 일자 | `build_company.py` | |
| 지하철·주차 안내, 지도 | `build_company.py` (오시는 길) | |
| 개인정보 위탁업체 | `build_support.py` (개인정보처리방침) | |
| 방침·약관 시행일 | `build_support.py` | |

`hmksite.py` 상단 값 하나만 고쳐도 20개 페이지 전체에 반영됩니다.

---

## 2. 수정하는 방법

### 방법 A — HTML을 직접 고친다 (간단한 문구 수정)

각 `.html` 파일을 메모장이나 VS Code로 열어 텍스트를 바꾸면 됩니다.
단, 상단 고지 바나 푸터처럼 **모든 페이지에 반복되는 내용**은 20개 파일을 전부
고쳐야 하므로 방법 B를 권합니다.

### 방법 B — 빌드 스크립트로 다시 생성한다 (권장)

파이썬 3만 있으면 됩니다.

```bash
cd hmkdaebu
python3 build_home.py
python3 build_company.py
python3 build_biz.py
python3 build_loan.py
python3 build_support.py
```

- `hmksite.py` — 회사 정보, 상단 고지 바, 헤더, 푸터, 내비게이션
- `build_home.py` — 메인 화면 (유찰 계단 그래프 포함)
- `build_company.py` — 회사개요 / 연혁 / 그룹 안내 / 오시는 길
- `build_biz.py` — 경매 / 공매 / NPL / 특수물건
- `build_loan.py` — 담보대출 / 경락잔금 / NPL 매입자금 / 이자율 안내
- `build_support.py` — 공지 / 보도 / FAQ / 소비자보호 / 상담 / 방침 / 약관

`.py` 파일은 배포에 필요 없습니다. GitHub에 올려두면 나중에 수정이 쉽습니다.

---

## 3. 배포

### GitHub

1. 새 저장소를 만듭니다 (예: `hmkdaebu`)
2. **폴더 전체를 드래그 앤 드롭** 합니다
   (파일 선택 버튼을 쓰면 `assets` 하위 경로가 사라집니다)
3. Commit

### Cloudflare Pages

1. Workers & Pages → Create → Pages → Connect to Git
2. 저장소 선택
3. 빌드 설정
   - Framework preset : **None**
   - Build command : **비워둠**
   - Build output directory : **`/`**
4. Save and Deploy

`_headers` 파일이 보안 헤더를 자동 적용합니다.

### 도메인

`sitemap.xml`, `robots.txt`, 각 페이지의 `og:url` / `canonical` 에
`https://hmkdaebu.pages.dev` 가 들어 있습니다.
자체 도메인을 연결하시면 `hmksite.py` 의 `CO['site']` 값을 바꾸고 다시 빌드한 뒤,
`robots.txt` 와 `sitemap.xml` 도 함께 수정해 주세요.

---

## 4. 상담 신청 폼 연결

정적 사이트라 서버가 없습니다. 지금은 제출하면 안내 문구만 표시됩니다
(`assets/js/main.js` 의 `consultForm` 부분).

실제로 받으시려면 세 가지 방법이 있습니다.

**① Formspree / Getform 등 외부 서비스** — 가장 간단합니다.
`contact.html` 의 `<form>` 태그에 `action`과 `method="POST"`를 넣고
`main.js` 의 `e.preventDefault()` 부분을 지우면 됩니다.

**② Google Forms** — 폼을 대체하거나 링크로 연결합니다.

**③ Cloudflare Pages Functions** — `/functions/api/consult.js` 를 만들어
메일 발송 API(Resend 등)와 연결합니다. 개인정보가 외부 서비스를 거치지 않아
가장 안전하지만 개발이 필요합니다.

> 상담 신청서로 개인정보를 실제로 수집하기 전에 **개인정보처리방침의 보호책임자와
> 위탁업체 항목을 반드시 채워** 주세요.

---

## 5. 대부업 광고 규제 관련 (중요)

대부업법 시행령 별표1 제1호 마목에 따라, 인터넷 광고는
**홈페이지 최초 화면에 법 제9조제2항 각 호의 사항을 모두 표시**해야 합니다.

이 사이트는 다음과 같이 처리했습니다.

- **상단 고정 고지 바** — 전 페이지 최상단. 상호·대표자, 등록번호, 대부이자율,
  연체이자율, 부대비용, 중도상환수수료 + 경고문구 3종
- **메인 화면 필수 표시 패널** — 히어로 바로 아래 상세 안내
- **전 페이지 푸터** — 등록기관·유효기간·주소·연락처까지 포함한 전체 표기

경고문구는 시행령 별표1 제2호 가목이 정한 문장을 그대로 사용했습니다.

- 과도한 빚, 고통의 시작입니다.
- 대출 시 귀하의 신용등급 또는 개인신용평점이 하락할 수 있습니다.
- 중개수수료를 요구하거나 받는 것은 불법입니다.

### 넣으면 안 되는 표현

- "누구나 대출", "당일 승인", "무심사", "신용불량자 가능"
- "최저금리", "업계 최저" 등 비교 우위 단정 표현
- 수익률·배당률을 단정하는 표현, 투자 권유로 읽힐 수 있는 문구
- 확정되지 않은 한도·금리를 단정적으로 제시하는 문구

### 배포 전 확인

- [ ] 대부업 등록번호가 등록증과 일치하는가
- [ ] 등록증 기재 영위업무와 사이트에 적힌 취급 범위가 일치하는가
- [ ] 대부이자율·연체이자율이 실제 약관과 일치하는가
- [ ] 대부채권매입추심업을 하는 경우 금융감독원 등록을 마쳤는가
- [ ] 개인정보처리방침의 보호책임자·위탁업체가 채워져 있는가

---

## 6. 디자인 기준

| 항목 | 값 |
|---|---|
| 배경 | `#F4F6F9` (연한 무채색) / 카드 `#FFFFFF` |
| 브랜드 네이비 | `#1C2A4F` · 진한 네이비 `#0F1930` |
| 포인트 오렌지 | `#E76D27` (HMK 그룹 브랜드 컬러) |
| 본문 | 17px / 행간 1.85 — 중장년 가독성 고려 |
| 서체 | Pretendard (본문·제목) + IBM Plex Mono (숫자·라벨) |
| 로고 | 그룹 로고에서 오렌지 심볼만 추출 (`assets/img/hmk-mark.png`) |

메인 화면의 **유찰 계단 그래프**는 순수 SVG입니다.
수치를 바꾸려면 `build_home.py` 의 `VALS = [100, 70, 49, 34.3, 24.0, 16.8]` 을
수정하고 다시 빌드하면 그래프가 자동으로 다시 그려집니다.
(현재는 저감률 30% 기준 5회 유찰까지)

---

## 7. 폴더 구조

```
hmkdaebu/
├── index.html                메인
├── company.html              회사개요
├── history.html              연혁
├── group.html                그룹 안내
├── location.html             오시는 길
├── biz-auction.html          부동산 경매
├── biz-onbid.html            공매
├── biz-npl.html              NPL 부실채권
├── biz-special.html          특수물건 권리분석
├── loan-mortgage.html        부동산담보대출
├── loan-balance.html         경락잔금대출
├── loan-npl.html             NPL 매입자금대출
├── loan-rates.html           대부이자율·비용 안내
├── notice.html               공지사항
├── press.html                언론보도
├── faq.html                  자주 묻는 질문
├── protection.html           금융소비자 보호
├── contact.html              상담 신청
├── privacy.html              개인정보처리방침
├── terms.html                이용약관
├── assets/
│   ├── css/style.css
│   ├── js/main.js
│   └── img/hmk-mark.png, hmk-group-logo.png
├── _headers                  Cloudflare 보안 헤더
├── robots.txt
├── sitemap.xml
└── *.py                      빌드 스크립트 (배포 불필요)
```
