/* =====================================================================
 *  HMK대부 API  —  Cloudflare Pages Functions
 *  ---------------------------------------------------------------
 *  바인딩 (Cloudflare 대시보드 → Pages → 설정 → Functions)
 *    D1 데이터베이스 바인딩 이름 : DB
 *  환경변수 (설정 → 환경 변수)
 *    ADMIN_SETUP_KEY  최초 관리자 계정을 만들 때 쓰는 1회용 열쇠 (필수)
 *    RESEND_API_KEY   상담 접수 알림 메일 발송용 (선택)
 *    NOTIFY_EMAIL     알림 받을 주소 (선택)
 *  ===================================================================== */

const JSON_HEADERS = { 'content-type': 'application/json; charset=utf-8' };

const ok = (data, init = {}) =>
  new Response(JSON.stringify({ ok: true, ...data }), { ...init, headers: { ...JSON_HEADERS, ...(init.headers || {}) } });

const fail = (message, status = 400, extra = {}) =>
  new Response(JSON.stringify({ ok: false, message, ...extra }), { status, headers: JSON_HEADERS });

/* ── 한국 시간 기준 날짜 유틸 ───────────────────────────────────── */
const KST = 9 * 60 * 60 * 1000;
function kstNow() { return new Date(Date.now() + KST); }
function kstDate(offsetDays = 0) {
  const d = kstNow();
  d.setUTCDate(d.getUTCDate() + offsetDays);
  return d.toISOString().slice(0, 10);
}
/** D1 의 datetime('now') 은 UTC 이므로, KST 기준 날짜 경계를 UTC 문자열로 변환 */
function kstBoundaryUTC(dateStr) {
  return new Date(new Date(dateStr + 'T00:00:00Z').getTime() - KST).toISOString().slice(0, 19).replace('T', ' ');
}

/* ── 비밀번호 해시 (PBKDF2-SHA256) ──────────────────────────────── */
const ITER = 100000;
const enc = new TextEncoder();

function b64(buf) {
  return btoa(String.fromCharCode(...new Uint8Array(buf)));
}
function unb64(s) {
  return Uint8Array.from(atob(s), c => c.charCodeAt(0));
}

async function hashPassword(password, saltBytes) {
  const salt = saltBytes || crypto.getRandomValues(new Uint8Array(16));
  const key = await crypto.subtle.importKey('raw', enc.encode(password), 'PBKDF2', false, ['deriveBits']);
  const bits = await crypto.subtle.deriveBits({ name: 'PBKDF2', salt, iterations: ITER, hash: 'SHA-256' }, key, 256);
  return `pbkdf2$${ITER}$${b64(salt)}$${b64(bits)}`;
}

async function verifyPassword(password, stored) {
  try {
    const [, iter, saltB64, hashB64] = stored.split('$');
    const key = await crypto.subtle.importKey('raw', enc.encode(password), 'PBKDF2', false, ['deriveBits']);
    const bits = await crypto.subtle.deriveBits(
      { name: 'PBKDF2', salt: unb64(saltB64), iterations: Number(iter), hash: 'SHA-256' }, key, 256);
    const a = new Uint8Array(bits), b = unb64(hashB64);
    if (a.length !== b.length) return false;
    let diff = 0;
    for (let i = 0; i < a.length; i++) diff |= a[i] ^ b[i];   // 타이밍 공격 방지
    return diff === 0;
  } catch { return false; }
}

/* ── 세션 ───────────────────────────────────────────────────────── */
const SESSION_DAYS = { member: 14, admin: 1 };

function cookieName(kind) { return kind === 'admin' ? 'hmk_adm' : 'hmk_sid'; }

function readCookie(request, name) {
  const raw = request.headers.get('cookie') || '';
  for (const part of raw.split(';')) {
    const [k, ...v] = part.trim().split('=');
    if (k === name) return decodeURIComponent(v.join('='));
  }
  return null;
}

function setCookie(name, value, maxAgeSec) {
  return `${name}=${encodeURIComponent(value)}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=${maxAgeSec}`;
}

async function createSession(db, kind, userId, ip) {
  const token = b64(crypto.getRandomValues(new Uint8Array(32))).replace(/[+/=]/g, '');
  const days = SESSION_DAYS[kind];
  const expires = new Date(Date.now() + days * 86400000).toISOString().slice(0, 19).replace('T', ' ');
  await db.prepare('INSERT INTO sessions (token, kind, user_id, expires_at, ip) VALUES (?,?,?,?,?)')
    .bind(token, kind, userId, expires, ip).run();
  return { token, maxAge: days * 86400 };
}

async function getSession(db, request, kind) {
  const token = readCookie(request, cookieName(kind));
  if (!token) return null;
  const row = await db.prepare(
    `SELECT * FROM sessions WHERE token = ? AND kind = ? AND expires_at > datetime('now')`
  ).bind(token, kind).first();
  return row || null;
}

async function currentMember(db, request) {
  const s = await getSession(db, request, 'member');
  if (!s) return null;
  return await db.prepare(
    `SELECT id, email, name, phone, member_type, company, status, created_at
       FROM members WHERE id = ? AND status != 'withdrawn'`
  ).bind(s.user_id).first();
}

async function currentAdmin(db, request) {
  const s = await getSession(db, request, 'admin');
  if (!s) return null;
  return await db.prepare(
    `SELECT id, email, name, role FROM admins WHERE id = ? AND is_active = 1`
  ).bind(s.user_id).first();
}

async function audit(db, admin, action, target, detail, ip) {
  try {
    await db.prepare(
      'INSERT INTO audit_log (admin_id, admin_name, action, target, detail, ip) VALUES (?,?,?,?,?,?)'
    ).bind(admin?.id ?? null, admin?.name ?? null, action, target ?? null, detail ?? null, ip ?? null).run();
  } catch { /* 기록 실패가 본 작업을 막지 않도록 */ }
}

/* ── 입력 검증 ──────────────────────────────────────────────────── */
const clean = (v, max = 500) => (typeof v === 'string' ? v.trim().slice(0, max) : '');
const isEmail = v => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);
const isPhone = v => /^0\d{1,2}-?\d{3,4}-?\d{4}$/.test(v.replace(/\s/g, ''));
const toInt = v => { const n = parseInt(String(v).replace(/[^\d-]/g, ''), 10); return Number.isFinite(n) ? n : null; };
const toNum = v => { const n = parseFloat(v); return Number.isFinite(n) ? n : null; };

/* ── 제출 횟수 제한 ─────────────────────────────────────────────── */
async function rateLimit(db, key, limit, windowMin) {
  const now = kstNow().toISOString();
  const row = await db.prepare('SELECT count, window_at FROM rate_limit WHERE key = ?').bind(key).first();
  if (!row) {
    await db.prepare('INSERT INTO rate_limit (key, count, window_at) VALUES (?,1,?)').bind(key, now).run();
    return true;
  }
  const elapsedMin = (Date.parse(now) - Date.parse(row.window_at)) / 60000;
  if (elapsedMin > windowMin) {
    await db.prepare('UPDATE rate_limit SET count = 1, window_at = ? WHERE key = ?').bind(now, key).run();
    return true;
  }
  if (row.count >= limit) return false;
  await db.prepare('UPDATE rate_limit SET count = count + 1 WHERE key = ?').bind(key).run();
  return true;
}

/* ── 유입경로 판별 ──────────────────────────────────────────────── */
function detectSource(referrer, explicit) {
  if (explicit) return clean(explicit, 40);
  if (!referrer) return 'direct';
  const r = referrer.toLowerCase();
  if (r.includes('naver.')) return 'naver';
  if (r.includes('google.')) return 'google';
  if (r.includes('daum.') || r.includes('kakao')) return 'daum';
  if (r.includes('bing.')) return 'bing';
  if (r.includes('chatgpt') || r.includes('perplexity') || r.includes('claude')) return 'ai';
  if (r.includes('hmkholdings') || r.includes('hmkpartner') || r.includes('hmkstorage')) return 'group';
  try {
    const host = new URL(referrer).hostname;
    if (host && !host.includes('hmknplauction')) return 'referral';
  } catch { /* noop */ }
  return 'direct';
}

/* ── 알림 메일 (Resend, 선택) ───────────────────────────────────── */
async function notifyEmail(env, subject, html) {
  if (!env.RESEND_API_KEY || !env.NOTIFY_EMAIL) return;
  try {
    await fetch('https://api.resend.com/emails', {
      method: 'POST',
      headers: { 'content-type': 'application/json', authorization: `Bearer ${env.RESEND_API_KEY}` },
      body: JSON.stringify({
        from: 'HMK대부 <onboarding@resend.dev>',
        to: [env.NOTIFY_EMAIL], subject, html,
      }),
    });
  } catch { /* 메일 실패가 접수를 막지 않도록 */ }
}

/* =====================================================================
 *  라우터
 * ===================================================================== */
export async function onRequest(context) {
  const { request, env, params } = context;
  const db = env.DB;
  const path = '/' + (Array.isArray(params.path) ? params.path.join('/') : (params.path || ''));
  const method = request.method.toUpperCase();
  const ip = request.headers.get('cf-connecting-ip') || '';

  if (method === 'OPTIONS') return new Response(null, { status: 204 });
  if (!db) return fail('데이터베이스가 연결되지 않았습니다. Cloudflare Pages 설정에서 D1 바인딩 이름을 DB 로 등록해 주세요.', 500);

  let body = {};
  if (method === 'POST' || method === 'PATCH' || method === 'PUT') {
    try { body = await request.json(); } catch { body = {}; }
  }
  const url = new URL(request.url);
  const q = url.searchParams;

  try {
    /* ─────────────────────────────────────────────────────────────
     *  공개 API
     * ───────────────────────────────────────────────────────────── */

    /* 방문·이벤트 수집 */
    if (path === '/track' && method === 'POST') {
      const kind = clean(body.kind, 20) || 'pageview';
      if (!['pageview', 'cta', 'form_start', 'form_submit'].includes(kind)) return ok({});
      const referrer = clean(body.referrer, 300);
      await db.prepare(
        'INSERT INTO events (kind, path, source, referrer, visitor, meta) VALUES (?,?,?,?,?,?)'
      ).bind(kind, clean(body.path, 200), detectSource(referrer, body.source),
             referrer, clean(body.visitor, 40), clean(body.meta, 200)).run();
      return ok({});
    }

    /* 상담 신청 접수 */
    if (path === '/consult' && method === 'POST') {
      const name = clean(body.name, 40);
      const phone = clean(body.phone, 20);
      const type = clean(body.type, 40);
      if (!name || !phone || !type) return fail('성함, 연락처, 문의 유형은 반드시 입력해 주세요.');
      if (!isPhone(phone)) return fail('연락처 형식을 확인해 주세요. 예) 010-0000-0000');
      if (body.agree !== true) return fail('개인정보 수집·이용에 동의해 주셔야 접수가 가능합니다.');
      if (clean(body.website, 50)) return ok({ id: 0 });          // 허니팟 (봇 차단)

      if (!await rateLimit(db, `consult:${ip}`, 5, 60)) {
        return fail('잠시 후 다시 시도해 주세요. 짧은 시간에 접수가 너무 많습니다.', 429);
      }

      const member = await currentMember(db, request);
      const referrer = clean(body.referrer, 300);
      const res = await db.prepare(
        `INSERT INTO consults
           (member_id, name, phone, email, type, case_no, property_addr, amount, message,
            source, referrer, landing_page, user_agent, ip)
         VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)`
      ).bind(
        member?.id ?? null, name, phone, clean(body.email, 120) || member?.email || null,
        type, clean(body.case_no, 60) || null, clean(body.property_addr, 200) || null,
        toInt(body.amount), clean(body.message, 2000) || null,
        detectSource(referrer, body.source), referrer || null,
        clean(body.landing_page, 200) || null,
        clean(request.headers.get('user-agent') || '', 300), ip
      ).run();

      await notifyEmail(env, `[HMK대부] 새 상담 신청 — ${name} / ${type}`,
        `<p><b>${name}</b> (${phone})</p><p>유형: ${type}</p>
         <p>사건번호: ${clean(body.case_no, 60) || '-'}</p>
         <p>소재지: ${clean(body.property_addr, 200) || '-'}</p>
         <p>내용: ${clean(body.message, 2000) || '-'}</p>`);

      return ok({ id: res.meta.last_row_id });
    }

    /* 공개 공지사항 */
    if (path === '/notices' && method === 'GET') {
      const { results } = await db.prepare(
        'SELECT id, category, title, body, posted_at FROM notices WHERE is_public = 1 ORDER BY posted_at DESC, id DESC LIMIT 30'
      ).all();
      return ok({ items: results || [] });
    }

    /* ─────────────────────────────────────────────────────────────
     *  회원
     * ───────────────────────────────────────────────────────────── */

    if (path === '/auth/signup' && method === 'POST') {
      const email = clean(body.email, 120).toLowerCase();
      const name = clean(body.name, 40);
      const phone = clean(body.phone, 20);
      const password = typeof body.password === 'string' ? body.password : '';

      if (!email || !name || !phone || !password) return fail('필수 항목을 모두 입력해 주세요.');
      if (!isEmail(email)) return fail('이메일 형식을 확인해 주세요.');
      if (!isPhone(phone)) return fail('연락처 형식을 확인해 주세요. 예) 010-0000-0000');
      if (password.length < 8) return fail('비밀번호는 8자 이상으로 설정해 주세요.');
      if (body.agree_privacy !== true) return fail('개인정보 수집·이용에 동의해 주셔야 가입이 가능합니다.');

      const dup = await db.prepare('SELECT id FROM members WHERE email = ?').bind(email).first();
      if (dup) return fail('이미 가입된 이메일입니다. 로그인해 주세요.', 409);

      if (!await rateLimit(db, `signup:${ip}`, 5, 60)) return fail('잠시 후 다시 시도해 주세요.', 429);

      const memberType = body.member_type === 'corporate' ? 'corporate' : 'individual';
      const interest = Array.isArray(body.interest) ? body.interest.slice(0, 8).join(',') : clean(body.interest, 200);
      const referrer = clean(body.referrer, 300);

      const res = await db.prepare(
        `INSERT INTO members
           (email, name, phone, pass_hash, member_type, company, biz_no,
            interest, region, experience, source, agree_privacy, agree_marketing)
         VALUES (?,?,?,?,?,?,?,?,?,?,?,1,?)`
      ).bind(
        email, name, phone, await hashPassword(password), memberType,
        clean(body.company, 80) || null, clean(body.biz_no, 20) || null,
        interest || null, clean(body.region, 40) || null, clean(body.experience, 20) || null,
        detectSource(referrer, body.source), body.agree_marketing === true ? 1 : 0
      ).run();

      const { token, maxAge } = await createSession(db, 'member', res.meta.last_row_id, ip);
      await notifyEmail(env, `[HMK대부] 신규 회원가입 — ${name}`,
        `<p><b>${name}</b> (${email} / ${phone})</p><p>유형: ${memberType === 'corporate' ? '법인' : '개인'}</p>`);

      return ok({ name }, { headers: { 'set-cookie': setCookie('hmk_sid', token, maxAge) } });
    }

    if (path === '/auth/login' && method === 'POST') {
      const email = clean(body.email, 120).toLowerCase();
      const password = typeof body.password === 'string' ? body.password : '';
      if (!email || !password) return fail('이메일과 비밀번호를 입력해 주세요.');
      if (!await rateLimit(db, `login:${ip}`, 10, 15)) return fail('로그인 시도가 너무 많습니다. 15분 후 다시 시도해 주세요.', 429);

      const m = await db.prepare('SELECT * FROM members WHERE email = ?').bind(email).first();
      if (!m || !await verifyPassword(password, m.pass_hash)) return fail('이메일 또는 비밀번호가 맞지 않습니다.', 401);
      if (m.status === 'withdrawn') return fail('탈퇴 처리된 계정입니다.', 403);

      await db.prepare(`UPDATE members SET last_login_at = datetime('now') WHERE id = ?`).bind(m.id).run();
      const { token, maxAge } = await createSession(db, 'member', m.id, ip);
      return ok({ name: m.name }, { headers: { 'set-cookie': setCookie('hmk_sid', token, maxAge) } });
    }

    if (path === '/auth/logout' && method === 'POST') {
      const t = readCookie(request, 'hmk_sid');
      if (t) await db.prepare('DELETE FROM sessions WHERE token = ?').bind(t).run();
      return ok({}, { headers: { 'set-cookie': setCookie('hmk_sid', '', 0) } });
    }

    if (path === '/auth/me' && method === 'GET') {
      const m = await currentMember(db, request);
      return ok({ member: m || null });
    }

    if (path === '/auth/consults' && method === 'GET') {
      const m = await currentMember(db, request);
      if (!m) return fail('로그인이 필요합니다.', 401);
      const { results } = await db.prepare(
        `SELECT id, type, case_no, property_addr, status, created_at
           FROM consults WHERE member_id = ? ORDER BY id DESC LIMIT 50`
      ).bind(m.id).all();
      return ok({ items: results || [] });
    }

    if (path === '/auth/profile' && method === 'POST') {
      const m = await currentMember(db, request);
      if (!m) return fail('로그인이 필요합니다.', 401);
      const phone = clean(body.phone, 20);
      if (phone && !isPhone(phone)) return fail('연락처 형식을 확인해 주세요.');
      await db.prepare(
        'UPDATE members SET name = ?, phone = ?, region = ?, interest = ?, agree_marketing = ? WHERE id = ?'
      ).bind(
        clean(body.name, 40) || m.name, phone || m.phone,
        clean(body.region, 40) || null,
        Array.isArray(body.interest) ? body.interest.slice(0, 8).join(',') : clean(body.interest, 200) || null,
        body.agree_marketing === true ? 1 : 0, m.id
      ).run();
      return ok({});
    }

    if (path === '/auth/password' && method === 'POST') {
      const m = await currentMember(db, request);
      if (!m) return fail('로그인이 필요합니다.', 401);
      const row = await db.prepare('SELECT pass_hash FROM members WHERE id = ?').bind(m.id).first();
      if (!await verifyPassword(String(body.current || ''), row.pass_hash)) return fail('현재 비밀번호가 맞지 않습니다.', 401);
      const next = String(body.next || '');
      if (next.length < 8) return fail('새 비밀번호는 8자 이상으로 설정해 주세요.');
      await db.prepare('UPDATE members SET pass_hash = ? WHERE id = ?').bind(await hashPassword(next), m.id).run();
      return ok({});
    }

    /* ─────────────────────────────────────────────────────────────
     *  관리자
     * ───────────────────────────────────────────────────────────── */

    /* 최초 관리자 생성 — admins 테이블이 비어 있을 때만 동작 */
    if (path === '/admin/bootstrap' && method === 'POST') {
      const cnt = await db.prepare('SELECT COUNT(*) AS c FROM admins').first();
      if (cnt.c > 0) return fail('이미 관리자 계정이 있습니다. 로그인해 주세요.', 409);
      if (!env.ADMIN_SETUP_KEY) return fail('ADMIN_SETUP_KEY 환경변수가 설정되지 않았습니다.', 500);
      if (clean(body.setup_key, 200) !== env.ADMIN_SETUP_KEY) return fail('설치 열쇠가 맞지 않습니다.', 403);

      const email = clean(body.email, 120).toLowerCase();
      const password = String(body.password || '');
      if (!isEmail(email)) return fail('이메일 형식을 확인해 주세요.');
      if (password.length < 10) return fail('관리자 비밀번호는 10자 이상으로 설정해 주세요.');

      const res = await db.prepare(
        `INSERT INTO admins (email, name, pass_hash, role) VALUES (?,?,?,'owner')`
      ).bind(email, clean(body.name, 40) || '관리자', await hashPassword(password)).run();
      await audit(db, { id: res.meta.last_row_id, name: clean(body.name, 40) || '관리자' }, 'bootstrap', null, email, ip);
      return ok({});
    }

    if (path === '/admin/login' && method === 'POST') {
      const email = clean(body.email, 120).toLowerCase();
      const password = String(body.password || '');
      if (!await rateLimit(db, `adminlogin:${ip}`, 8, 15)) return fail('로그인 시도가 너무 많습니다. 15분 후 다시 시도해 주세요.', 429);

      const a = await db.prepare('SELECT * FROM admins WHERE email = ? AND is_active = 1').bind(email).first();
      if (!a || !await verifyPassword(password, a.pass_hash)) {
        await audit(db, null, 'login_failed', null, email, ip);
        return fail('이메일 또는 비밀번호가 맞지 않습니다.', 401);
      }
      await db.prepare(`UPDATE admins SET last_login_at = datetime('now') WHERE id = ?`).bind(a.id).run();
      const { token, maxAge } = await createSession(db, 'admin', a.id, ip);
      await audit(db, a, 'login', null, null, ip);
      return ok({ name: a.name, role: a.role }, { headers: { 'set-cookie': setCookie('hmk_adm', token, maxAge) } });
    }

    if (path === '/admin/logout' && method === 'POST') {
      const t = readCookie(request, 'hmk_adm');
      if (t) await db.prepare('DELETE FROM sessions WHERE token = ?').bind(t).run();
      return ok({}, { headers: { 'set-cookie': setCookie('hmk_adm', '', 0) } });
    }

    if (path === '/admin/status' && method === 'GET') {
      const cnt = await db.prepare('SELECT COUNT(*) AS c FROM admins').first();
      const me = await currentAdmin(db, request);
      return ok({ installed: cnt.c > 0, admin: me || null });
    }

    /* 여기서부터 관리자 인증 필수 */
    if (path.startsWith('/admin/')) {
      const me = await currentAdmin(db, request);
      if (!me) return fail('관리자 로그인이 필요합니다.', 401);

      /* ── KPI 대시보드 ──────────────────────────────────────── */
      if (path === '/admin/kpi' && method === 'GET') {
        const days = Math.min(Math.max(toInt(q.get('days')) || 30, 7), 365);
        const since = kstBoundaryUTC(kstDate(-days + 1));
        const todayStart = kstBoundaryUTC(kstDate(0));
        const prevSince = kstBoundaryUTC(kstDate(-days * 2 + 1));

        const stmt = (sql, b) => (b.length ? db.prepare(sql).bind(...b) : db.prepare(sql));
        const one = async (sql, ...b) => (await stmt(sql, b).first()) || {};
        const many = async (sql, ...b) => ((await stmt(sql, b).all()).results || []);

        /* 요약 */
        const consultTotal = await one('SELECT COUNT(*) AS c FROM consults WHERE created_at >= ?', since);
        const consultPrev = await one('SELECT COUNT(*) AS c FROM consults WHERE created_at >= ? AND created_at < ?', prevSince, since);
        const consultToday = await one('SELECT COUNT(*) AS c FROM consults WHERE created_at >= ?', todayStart);
        const memberTotal = await one('SELECT COUNT(*) AS c FROM members WHERE created_at >= ?', since);
        const memberAll = await one(`SELECT COUNT(*) AS c FROM members WHERE status = 'active'`);
        const pending = await one(`SELECT COUNT(*) AS c FROM consults WHERE status IN ('new','contacted')`);
        const unanswered = await one(`SELECT COUNT(*) AS c FROM consults WHERE status = 'new'`);
        const visitors = await one(
          `SELECT COUNT(DISTINCT visitor) AS c FROM events WHERE kind = 'pageview' AND created_at >= ?`, since);

        /* 평균 1차 응답 시간 (시간 단위) */
        const reply = await one(
          `SELECT AVG((julianday(first_reply_at) - julianday(created_at)) * 24) AS h
             FROM consults WHERE first_reply_at IS NOT NULL AND created_at >= ?`, since);

        /* 전환 퍼널 */
        const f = await one(
          `SELECT
             COUNT(*) AS inquiry,
             SUM(CASE WHEN status IN ('contacted','reviewing','proposed','executed') THEN 1 ELSE 0 END) AS contacted,
             SUM(CASE WHEN status IN ('reviewing','proposed','executed') THEN 1 ELSE 0 END) AS reviewing,
             SUM(CASE WHEN status IN ('proposed','executed') THEN 1 ELSE 0 END) AS proposed,
             SUM(CASE WHEN status = 'executed' THEN 1 ELSE 0 END) AS executed
           FROM consults WHERE created_at >= ?`, since);

        /* 일별 추이 (KST) */
        const daily = await many(
          `SELECT date(datetime(created_at, '+9 hours')) AS d, COUNT(*) AS c
             FROM consults WHERE created_at >= ? GROUP BY d ORDER BY d`, since);
        const dailyVisit = await many(
          `SELECT date(datetime(created_at, '+9 hours')) AS d, COUNT(DISTINCT visitor) AS c
             FROM events WHERE kind = 'pageview' AND created_at >= ? GROUP BY d ORDER BY d`, since);

        /* 분포 */
        const byType = await many(
          'SELECT type AS k, COUNT(*) AS c FROM consults WHERE created_at >= ? GROUP BY k ORDER BY c DESC', since);
        const bySource = await many(
          `SELECT COALESCE(source,'direct') AS k, COUNT(*) AS c FROM consults WHERE created_at >= ? GROUP BY k ORDER BY c DESC`, since);
        const byStatus = await many(
          'SELECT status AS k, COUNT(*) AS c FROM consults GROUP BY k');
        const topPages = await many(
          `SELECT path AS k, COUNT(*) AS c FROM events WHERE kind='pageview' AND created_at >= ?
             GROUP BY k ORDER BY c DESC LIMIT 8`, since);

        /* 딜 파이프라인 */
        const dealStage = await many('SELECT stage AS k, COUNT(*) AS c FROM deals GROUP BY k');
        const dealChannel = await many('SELECT channel AS k, COUNT(*) AS c FROM deals GROUP BY k');
        const dealReject = await many(
          `SELECT COALESCE(reject_reason,'미기재') AS k, COUNT(*) AS c
             FROM deals WHERE stage = 'rejected' GROUP BY k ORDER BY c DESC`);
        const portfolio = await one(
          `SELECT
             COUNT(*) AS cnt,
             COALESCE(SUM(loan_amount),0) AS balance,
             AVG(rate) AS avg_rate,
             AVG(CASE WHEN appraised > 0 AND loan_amount > 0
                      THEN loan_amount * 100.0 / appraised END) AS avg_ltv
           FROM deals WHERE stage = 'executed'`);
        const executedPeriod = await one(
          `SELECT COUNT(*) AS cnt, COALESCE(SUM(loan_amount),0) AS amt
             FROM deals WHERE stage IN ('executed','repaid') AND executed_at >= ?`, kstDate(-days + 1));
        const overdue = await one(
          `SELECT COUNT(*) AS cnt, COALESCE(SUM(loan_amount),0) AS amt
             FROM deals WHERE stage = 'executed' AND overdue_days > 0`);
        const maturing = await many(
          `SELECT id, title, maturity_at, loan_amount FROM deals
             WHERE stage = 'executed' AND maturity_at IS NOT NULL
               AND maturity_at BETWEEN ? AND ? ORDER BY maturity_at LIMIT 10`,
          kstDate(0), kstDate(30));

        const recent = await many(
          `SELECT id, name, phone, type, status, created_at FROM consults ORDER BY id DESC LIMIT 8`);

        return ok({
          range: { days, from: kstDate(-days + 1), to: kstDate(0) },
          summary: {
            consult: consultTotal.c || 0,
            consultPrev: consultPrev.c || 0,
            consultToday: consultToday.c || 0,
            member: memberTotal.c || 0,
            memberAll: memberAll.c || 0,
            pending: pending.c || 0,
            unanswered: unanswered.c || 0,
            visitors: visitors.c || 0,
            avgReplyHours: reply.h != null ? Math.round(reply.h * 10) / 10 : null,
          },
          funnel: {
            visitor: visitors.c || 0,
            inquiry: f.inquiry || 0,
            contacted: f.contacted || 0,
            reviewing: f.reviewing || 0,
            proposed: f.proposed || 0,
            executed: f.executed || 0,
          },
          daily, dailyVisit, byType, bySource, byStatus, topPages,
          deal: {
            stage: dealStage, channel: dealChannel, reject: dealReject,
            balance: portfolio.balance || 0,
            count: portfolio.cnt || 0,
            avgRate: portfolio.avg_rate != null ? Math.round(portfolio.avg_rate * 100) / 100 : null,
            avgLtv: portfolio.avg_ltv != null ? Math.round(portfolio.avg_ltv * 10) / 10 : null,
            executedCount: executedPeriod.cnt || 0,
            executedAmount: executedPeriod.amt || 0,
            overdueCount: overdue.cnt || 0,
            overdueAmount: overdue.amt || 0,
            maturing,
          },
          recent,
        });
      }

      /* ── 상담 관리 ─────────────────────────────────────────── */
      if (path === '/admin/consults' && method === 'GET') {
        const status = clean(q.get('status'), 20);
        const kw = clean(q.get('q'), 60);
        const limit = Math.min(toInt(q.get('limit')) || 50, 200);
        const offset = toInt(q.get('offset')) || 0;
        const where = [], bind = [];
        if (status && status !== 'all') { where.push('status = ?'); bind.push(status); }
        if (kw) { where.push('(name LIKE ? OR phone LIKE ? OR case_no LIKE ? OR property_addr LIKE ?)');
                  bind.push(`%${kw}%`, `%${kw}%`, `%${kw}%`, `%${kw}%`); }
        const w = where.length ? 'WHERE ' + where.join(' AND ') : '';
        const total = await db.prepare(`SELECT COUNT(*) AS c FROM consults ${w}`).bind(...bind).first();
        const { results } = await db.prepare(
          `SELECT * FROM consults ${w} ORDER BY id DESC LIMIT ? OFFSET ?`
        ).bind(...bind, limit, offset).all();
        return ok({ items: results || [], total: total.c || 0 });
      }

      if (path.startsWith('/admin/consults/') && method === 'PATCH') {
        const id = toInt(path.split('/').pop());
        if (!id) return fail('잘못된 요청입니다.');
        const cur = await db.prepare('SELECT * FROM consults WHERE id = ?').bind(id).first();
        if (!cur) return fail('해당 상담을 찾을 수 없습니다.', 404);

        const status = clean(body.status, 20) || cur.status;
        const valid = ['new', 'contacted', 'reviewing', 'proposed', 'executed', 'rejected', 'dropped'];
        if (!valid.includes(status)) return fail('상태 값이 올바르지 않습니다.');

        /* 처음으로 new 를 벗어나는 순간을 1차 응답 시각으로 기록 */
        const firstReply = cur.first_reply_at || (cur.status === 'new' && status !== 'new'
          ? new Date().toISOString().slice(0, 19).replace('T', ' ') : null);
        const closed = ['executed', 'rejected', 'dropped'].includes(status)
          ? (cur.closed_at || new Date().toISOString().slice(0, 19).replace('T', ' ')) : null;

        await db.prepare(
          `UPDATE consults SET status=?, assignee=?, priority=?, reject_reason=?, admin_memo=?,
             first_reply_at=?, closed_at=?, updated_at=datetime('now') WHERE id=?`
        ).bind(
          status, clean(body.assignee, 40) || cur.assignee,
          clean(body.priority, 10) || cur.priority,
          body.reject_reason !== undefined ? clean(body.reject_reason, 100) : cur.reject_reason,
          body.admin_memo !== undefined ? clean(body.admin_memo, 2000) : cur.admin_memo,
          firstReply, closed, id
        ).run();
        await audit(db, me, 'update_consult', `consults:${id}`, `${cur.status} → ${status}`, ip);
        return ok({});
      }

      if (path.startsWith('/admin/consults/') && method === 'DELETE') {
        const id = toInt(path.split('/').pop());
        await db.prepare('DELETE FROM consults WHERE id = ?').bind(id).run();
        await audit(db, me, 'delete_consult', `consults:${id}`, null, ip);
        return ok({});
      }

      /* ── 회원 관리 ─────────────────────────────────────────── */
      if (path === '/admin/members' && method === 'GET') {
        const kw = clean(q.get('q'), 60);
        const limit = Math.min(toInt(q.get('limit')) || 50, 200);
        const offset = toInt(q.get('offset')) || 0;
        const w = kw ? 'WHERE name LIKE ? OR email LIKE ? OR phone LIKE ? OR company LIKE ?' : '';
        const bind = kw ? [`%${kw}%`, `%${kw}%`, `%${kw}%`, `%${kw}%`] : [];
        const total = await db.prepare(`SELECT COUNT(*) AS c FROM members ${w}`).bind(...bind).first();
        const { results } = await db.prepare(
          `SELECT id, email, name, phone, member_type, company, biz_no, interest, region,
                  experience, source, status, memo, agree_marketing, last_login_at, created_at
             FROM members ${w} ORDER BY id DESC LIMIT ? OFFSET ?`
        ).bind(...bind, limit, offset).all();
        return ok({ items: results || [], total: total.c || 0 });
      }

      if (path.startsWith('/admin/members/') && method === 'PATCH') {
        const id = toInt(path.split('/').pop());
        const status = clean(body.status, 20);
        if (status && !['active', 'dormant', 'withdrawn'].includes(status)) return fail('상태 값이 올바르지 않습니다.');
        await db.prepare('UPDATE members SET status = COALESCE(?, status), memo = COALESCE(?, memo) WHERE id = ?')
          .bind(status || null, body.memo !== undefined ? clean(body.memo, 1000) : null, id).run();
        await audit(db, me, 'update_member', `members:${id}`, status || 'memo', ip);
        return ok({});
      }

      /* ── 딜 파이프라인 ─────────────────────────────────────── */
      if (path === '/admin/deals' && method === 'GET') {
        const stage = clean(q.get('stage'), 20);
        const w = stage && stage !== 'all' ? 'WHERE stage = ?' : '';
        const bind = stage && stage !== 'all' ? [stage] : [];
        const { results } = await db.prepare(
          `SELECT * FROM deals ${w} ORDER BY id DESC LIMIT 200`).bind(...bind).all();
        return ok({ items: results || [] });
      }

      if (path === '/admin/deals' && method === 'POST') {
        const title = clean(body.title, 120);
        if (!title) return fail('물건 표시명을 입력해 주세요.');
        const res = await db.prepare(
          `INSERT INTO deals
             (consult_id, title, channel, case_no, property_type, address,
              appraised, min_bid, bid_price, senior_debt, burden, loan_amount, rate,
              fail_count, special_rights, stage, reject_reason, assignee, memo,
              executed_at, maturity_at)
           VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)`
        ).bind(
          toInt(body.consult_id), title, clean(body.channel, 20) || 'auction',
          clean(body.case_no, 60) || null, clean(body.property_type, 30) || null,
          clean(body.address, 200) || null,
          toInt(body.appraised), toInt(body.min_bid), toInt(body.bid_price),
          toInt(body.senior_debt), toInt(body.burden), toInt(body.loan_amount), toNum(body.rate),
          toInt(body.fail_count) || 0, clean(body.special_rights, 200) || null,
          clean(body.stage, 20) || 'review', clean(body.reject_reason, 60) || null,
          clean(body.assignee, 40) || null, clean(body.memo, 2000) || null,
          clean(body.executed_at, 10) || null, clean(body.maturity_at, 10) || null
        ).run();
        await audit(db, me, 'create_deal', `deals:${res.meta.last_row_id}`, title, ip);
        return ok({ id: res.meta.last_row_id });
      }

      if (path.startsWith('/admin/deals/') && method === 'PATCH') {
        const id = toInt(path.split('/').pop());
        const cur = await db.prepare('SELECT * FROM deals WHERE id = ?').bind(id).first();
        if (!cur) return fail('해당 물건을 찾을 수 없습니다.', 404);
        const fields = {
          title: clean(body.title, 120) || cur.title,
          channel: clean(body.channel, 20) || cur.channel,
          case_no: body.case_no !== undefined ? clean(body.case_no, 60) : cur.case_no,
          property_type: body.property_type !== undefined ? clean(body.property_type, 30) : cur.property_type,
          address: body.address !== undefined ? clean(body.address, 200) : cur.address,
          appraised: body.appraised !== undefined ? toInt(body.appraised) : cur.appraised,
          min_bid: body.min_bid !== undefined ? toInt(body.min_bid) : cur.min_bid,
          bid_price: body.bid_price !== undefined ? toInt(body.bid_price) : cur.bid_price,
          senior_debt: body.senior_debt !== undefined ? toInt(body.senior_debt) : cur.senior_debt,
          burden: body.burden !== undefined ? toInt(body.burden) : cur.burden,
          loan_amount: body.loan_amount !== undefined ? toInt(body.loan_amount) : cur.loan_amount,
          rate: body.rate !== undefined ? toNum(body.rate) : cur.rate,
          fail_count: body.fail_count !== undefined ? (toInt(body.fail_count) || 0) : cur.fail_count,
          special_rights: body.special_rights !== undefined ? clean(body.special_rights, 200) : cur.special_rights,
          stage: clean(body.stage, 20) || cur.stage,
          reject_reason: body.reject_reason !== undefined ? clean(body.reject_reason, 60) : cur.reject_reason,
          assignee: body.assignee !== undefined ? clean(body.assignee, 40) : cur.assignee,
          memo: body.memo !== undefined ? clean(body.memo, 2000) : cur.memo,
          executed_at: body.executed_at !== undefined ? clean(body.executed_at, 10) : cur.executed_at,
          maturity_at: body.maturity_at !== undefined ? clean(body.maturity_at, 10) : cur.maturity_at,
          repaid_at: body.repaid_at !== undefined ? clean(body.repaid_at, 10) : cur.repaid_at,
          overdue_days: body.overdue_days !== undefined ? (toInt(body.overdue_days) || 0) : cur.overdue_days,
        };
        await db.prepare(
          `UPDATE deals SET title=?, channel=?, case_no=?, property_type=?, address=?,
             appraised=?, min_bid=?, bid_price=?, senior_debt=?, burden=?, loan_amount=?, rate=?,
             fail_count=?, special_rights=?, stage=?, reject_reason=?, assignee=?, memo=?,
             executed_at=?, maturity_at=?, repaid_at=?, overdue_days=?,
             updated_at=datetime('now') WHERE id=?`
        ).bind(...Object.values(fields), id).run();
        await audit(db, me, 'update_deal', `deals:${id}`, `${cur.stage} → ${fields.stage}`, ip);
        return ok({});
      }

      if (path.startsWith('/admin/deals/') && method === 'DELETE') {
        const id = toInt(path.split('/').pop());
        await db.prepare('DELETE FROM deals WHERE id = ?').bind(id).run();
        await audit(db, me, 'delete_deal', `deals:${id}`, null, ip);
        return ok({});
      }

      /* ── 공지사항 관리 ─────────────────────────────────────── */
      if (path === '/admin/notices' && method === 'GET') {
        const { results } = await db.prepare('SELECT * FROM notices ORDER BY posted_at DESC, id DESC LIMIT 100').all();
        return ok({ items: results || [] });
      }
      if (path === '/admin/notices' && method === 'POST') {
        const title = clean(body.title, 160);
        if (!title) return fail('제목을 입력해 주세요.');
        const res = await db.prepare(
          'INSERT INTO notices (category, title, body, is_public, posted_at) VALUES (?,?,?,?,?)'
        ).bind(clean(body.category, 10) || '공지', title, clean(body.body, 5000) || null,
               body.is_public === false ? 0 : 1, clean(body.posted_at, 10) || kstDate(0)).run();
        await audit(db, me, 'create_notice', `notices:${res.meta.last_row_id}`, title, ip);
        return ok({ id: res.meta.last_row_id });
      }
      if (path.startsWith('/admin/notices/') && method === 'DELETE') {
        const id = toInt(path.split('/').pop());
        await db.prepare('DELETE FROM notices WHERE id = ?').bind(id).run();
        await audit(db, me, 'delete_notice', `notices:${id}`, null, ip);
        return ok({});
      }

      /* ── 활동 기록 ─────────────────────────────────────────── */
      if (path === '/admin/audit' && method === 'GET') {
        const { results } = await db.prepare(
          'SELECT * FROM audit_log ORDER BY id DESC LIMIT 100').all();
        return ok({ items: results || [] });
      }

      /* ── 관리자 계정 ───────────────────────────────────────── */
      if (path === '/admin/accounts' && method === 'GET') {
        const { results } = await db.prepare(
          'SELECT id, email, name, role, is_active, last_login_at, created_at FROM admins ORDER BY id').all();
        return ok({ items: results || [] });
      }
      if (path === '/admin/accounts' && method === 'POST') {
        if (me.role !== 'owner') return fail('관리자 계정 추가는 최고관리자만 할 수 있습니다.', 403);
        const email = clean(body.email, 120).toLowerCase();
        const password = String(body.password || '');
        if (!isEmail(email)) return fail('이메일 형식을 확인해 주세요.');
        if (password.length < 10) return fail('비밀번호는 10자 이상으로 설정해 주세요.');
        const dup = await db.prepare('SELECT id FROM admins WHERE email = ?').bind(email).first();
        if (dup) return fail('이미 등록된 이메일입니다.', 409);
        const role = ['manager', 'staff'].includes(body.role) ? body.role : 'staff';
        await db.prepare('INSERT INTO admins (email, name, pass_hash, role) VALUES (?,?,?,?)')
          .bind(email, clean(body.name, 40) || '담당자', await hashPassword(password), role).run();
        await audit(db, me, 'create_admin', null, `${email} (${role})`, ip);
        return ok({});
      }

      /* ── CSV 내보내기 ──────────────────────────────────────── */
      if (path === '/admin/export' && method === 'GET') {
        const what = clean(q.get('type'), 20) || 'consults';
        const map = {
          consults: {
            sql: `SELECT id, created_at AS 접수일시, name AS 성함, phone AS 연락처, email AS 이메일,
                         type AS 문의유형, case_no AS 사건번호, property_addr AS 소재지,
                         status AS 상태, assignee AS 담당자, source AS 유입경로, admin_memo AS 메모
                    FROM consults ORDER BY id DESC`,
            file: 'consults',
          },
          members: {
            sql: `SELECT id, created_at AS 가입일시, name AS 성함, email AS 이메일, phone AS 연락처,
                         member_type AS 회원유형, company AS 법인명, interest AS 관심분야,
                         region AS 지역, experience AS 경험, source AS 유입경로, status AS 상태
                    FROM members ORDER BY id DESC`,
            file: 'members',
          },
          deals: {
            sql: `SELECT id, created_at AS 등록일, title AS 물건명, channel AS 채널, case_no AS 사건번호,
                         appraised AS 감정가, bid_price AS 매입가, loan_amount AS 실행금액, rate AS 이자율,
                         stage AS 단계, reject_reason AS 부결사유, executed_at AS 실행일, maturity_at AS 만기일
                    FROM deals ORDER BY id DESC`,
            file: 'deals',
          },
        };
        const conf = map[what] || map.consults;
        const { results } = await db.prepare(conf.sql).all();
        const rows = results || [];
        const cols = rows.length ? Object.keys(rows[0]) : [];
        const esc = v => `"${String(v ?? '').replace(/"/g, '""')}"`;
        const csv = '\uFEFF' + [cols.join(','), ...rows.map(r => cols.map(c => esc(r[c])).join(','))].join('\r\n');
        await audit(db, me, 'export', conf.file, `${rows.length}건`, ip);
        return new Response(csv, {
          headers: {
            'content-type': 'text/csv; charset=utf-8',
            'content-disposition': `attachment; filename="hmk_${conf.file}_${kstDate(0)}.csv"`,
          },
        });
      }
    }

    return fail('요청하신 주소를 찾을 수 없습니다.', 404);

  } catch (e) {
    return fail('처리 중 문제가 발생했습니다. 잠시 후 다시 시도해 주세요.', 500,
      { detail: String(e && e.message || e).slice(0, 200) });
  }
}
