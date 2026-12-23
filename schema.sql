-- =====================================================================
--  HMK대부 (에이치엠케이엠엔엘대부 주식회사)
--  Cloudflare D1 스키마
--  ---------------------------------------------------------------
--  Cloudflare 대시보드 → Workers & Pages → D1 → hmkdaebu → Console 에
--  이 파일 내용을 그대로 붙여넣고 실행하면 됩니다.
--  여러 번 실행해도 안전합니다 (IF NOT EXISTS).
-- =====================================================================

-- ── 관리자 ────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS admins (
  id            INTEGER PRIMARY KEY AUTOINCREMENT,
  email         TEXT    NOT NULL UNIQUE,
  name          TEXT    NOT NULL,
  pass_hash     TEXT    NOT NULL,
  role          TEXT    NOT NULL DEFAULT 'staff',   -- owner | manager | staff
  is_active     INTEGER NOT NULL DEFAULT 1,
  last_login_at TEXT,
  created_at    TEXT    NOT NULL DEFAULT (datetime('now'))
);

-- ── 회원 ──────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS members (
  id            INTEGER PRIMARY KEY AUTOINCREMENT,
  email         TEXT    NOT NULL UNIQUE,
  name          TEXT    NOT NULL,
  phone         TEXT    NOT NULL,
  pass_hash     TEXT    NOT NULL,
  member_type   TEXT    NOT NULL DEFAULT 'individual', -- individual | corporate
  company       TEXT,                                   -- 법인명
  biz_no        TEXT,                                   -- 사업자등록번호
  interest      TEXT,                                   -- 관심분야 (쉼표 구분)
  region        TEXT,                                   -- 주요 활동 지역
  experience    TEXT,                                   -- none | under1 | 1to3 | over3
  source        TEXT,                                   -- 유입경로
  agree_privacy INTEGER NOT NULL DEFAULT 1,
  agree_marketing INTEGER NOT NULL DEFAULT 0,
  status        TEXT    NOT NULL DEFAULT 'active',      -- active | dormant | withdrawn
  memo          TEXT,                                   -- 관리자 메모
  last_login_at TEXT,
  created_at    TEXT    NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX IF NOT EXISTS idx_members_created ON members(created_at);
CREATE INDEX IF NOT EXISTS idx_members_status  ON members(status);

-- ── 세션 (회원 + 관리자 공용) ─────────────────────────────────────
CREATE TABLE IF NOT EXISTS sessions (
  token      TEXT PRIMARY KEY,
  kind       TEXT    NOT NULL,              -- member | admin
  user_id    INTEGER NOT NULL,
  expires_at TEXT    NOT NULL,
  ip         TEXT,
  created_at TEXT    NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX IF NOT EXISTS idx_sessions_expires ON sessions(expires_at);

-- ── 상담 신청 ─────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS consults (
  id            INTEGER PRIMARY KEY AUTOINCREMENT,
  member_id     INTEGER,                    -- 비회원이면 NULL
  name          TEXT    NOT NULL,
  phone         TEXT    NOT NULL,
  email         TEXT,
  type          TEXT    NOT NULL,           -- 문의 유형
  case_no       TEXT,                       -- 사건번호 / 물건관리번호
  property_addr TEXT,                       -- 물건 소재지
  amount        INTEGER,                    -- 희망 금액 (원)
  message       TEXT,

  -- 운영 상태
  status        TEXT    NOT NULL DEFAULT 'new',
                -- new | contacted | reviewing | proposed | executed | rejected | dropped
  assignee      TEXT,                       -- 담당자
  priority      TEXT    NOT NULL DEFAULT 'normal',  -- high | normal | low
  reject_reason TEXT,                       -- 부결 사유
  admin_memo    TEXT,

  -- 유입 분석
  source        TEXT,                       -- naver | google | direct | referral | ad | etc
  referrer      TEXT,
  landing_page  TEXT,
  user_agent    TEXT,
  ip            TEXT,

  -- 응답 속도 측정
  first_reply_at TEXT,
  closed_at      TEXT,
  created_at     TEXT   NOT NULL DEFAULT (datetime('now')),
  updated_at     TEXT   NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX IF NOT EXISTS idx_consults_created ON consults(created_at);
CREATE INDEX IF NOT EXISTS idx_consults_status  ON consults(status);
CREATE INDEX IF NOT EXISTS idx_consults_member  ON consults(member_id);

-- ── 딜 파이프라인 (물건 단위) ─────────────────────────────────────
CREATE TABLE IF NOT EXISTS deals (
  id             INTEGER PRIMARY KEY AUTOINCREMENT,
  consult_id     INTEGER,                   -- 연결된 상담
  title          TEXT    NOT NULL,          -- 물건 표시명
  channel        TEXT    NOT NULL DEFAULT 'auction', -- auction(경매) | onbid(공매) | npl | direct
  case_no        TEXT,
  property_type  TEXT,                      -- apartment|officetel|retail|factory|land|etc
  address        TEXT,

  -- 금액 (원 단위)
  appraised      INTEGER,                   -- 감정가
  min_bid        INTEGER,                   -- 최저매각가격
  bid_price      INTEGER,                   -- 낙찰가 / 매입가
  senior_debt    INTEGER,                   -- 선순위 채권액
  burden         INTEGER,                   -- 인수 부담 환산액
  loan_amount    INTEGER,                   -- 실행 금액
  rate           REAL,                      -- 약정이자율 (연 %)

  fail_count     INTEGER DEFAULT 0,         -- 유찰 횟수
  special_rights TEXT,                      -- 유치권/법정지상권 등

  stage          TEXT    NOT NULL DEFAULT 'review',
                 -- review(검토) | analysis(권리분석) | approved(승인) | executed(실행)
                 -- | repaid(상환완료) | rejected(부결)
  reject_reason  TEXT,                      -- collateral|rights|repayment|withdraw|etc
  assignee       TEXT,
  memo           TEXT,

  executed_at    TEXT,                      -- 실행일
  maturity_at    TEXT,                      -- 만기일
  repaid_at      TEXT,                      -- 상환일
  overdue_days   INTEGER DEFAULT 0,         -- 연체일수
  created_at     TEXT    NOT NULL DEFAULT (datetime('now')),
  updated_at     TEXT    NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX IF NOT EXISTS idx_deals_stage    ON deals(stage);
CREATE INDEX IF NOT EXISTS idx_deals_created  ON deals(created_at);
CREATE INDEX IF NOT EXISTS idx_deals_maturity ON deals(maturity_at);

-- ── 방문·이벤트 로그 (KPI 유입 분석) ──────────────────────────────
CREATE TABLE IF NOT EXISTS events (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  kind       TEXT NOT NULL,                 -- pageview | cta | form_start | form_submit
  path       TEXT,
  source     TEXT,
  referrer   TEXT,
  visitor    TEXT,                          -- 익명 방문자 식별자 (쿠키)
  meta       TEXT,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX IF NOT EXISTS idx_events_created ON events(created_at);
CREATE INDEX IF NOT EXISTS idx_events_kind    ON events(kind);
CREATE INDEX IF NOT EXISTS idx_events_visitor ON events(visitor);

-- ── 관리자 활동 기록 (내부통제) ───────────────────────────────────
CREATE TABLE IF NOT EXISTS audit_log (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  admin_id   INTEGER,
  admin_name TEXT,
  action     TEXT NOT NULL,                 -- login | update_consult | delete_member ...
  target     TEXT,                          -- consults:12 / members:3
  detail     TEXT,
  ip         TEXT,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX IF NOT EXISTS idx_audit_created ON audit_log(created_at);

-- ── 공지사항 (어드민에서 직접 관리) ───────────────────────────────
CREATE TABLE IF NOT EXISTS notices (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  category   TEXT NOT NULL DEFAULT '공지',   -- 공지 | 중요
  title      TEXT NOT NULL,
  body       TEXT,
  is_public  INTEGER NOT NULL DEFAULT 1,
  posted_at  TEXT NOT NULL DEFAULT (date('now')),
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

-- ── 제출 제한 (스팸 방지) ─────────────────────────────────────────
CREATE TABLE IF NOT EXISTS rate_limit (
  key        TEXT PRIMARY KEY,
  count      INTEGER NOT NULL DEFAULT 1,
  window_at  TEXT    NOT NULL DEFAULT (datetime('now'))
);
