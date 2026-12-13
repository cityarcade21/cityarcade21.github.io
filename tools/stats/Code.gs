// 시티 아케이드 플레이어 데이터 받는 곳 (구글 시트 Apps Script)
// 쓰는 법: docs/STATS.md 참고. 시트의 확장 프로그램 > Apps Script에 이 코드를 통째로 붙여 넣고,
// ADMIN_KEY를 아무도 모르는 긴 글자로 바꾼 뒤 웹 앱으로 배포한다(실행: 나, 액세스: 모든 사용자).
// 저장소에는 키를 넣지 않는다(공개 저장소이므로).
// 키는 처음 한 번 넣으면 스크립트 속성(ADMIN_KEY)에 저장된다. 그 뒤로 이 코드를 새로 붙여 넣어
// 아래 줄이 'PUT_ADMIN_KEY_HERE'로 돌아가도 저장된 키가 그대로 쓰인다(2026-12-11 사용자 요청).
const ADMIN_KEY = 'PUT_ADMIN_KEY_HERE';
function adminKey_() {
  const pr = PropertiesService.getScriptProperties(), saved = pr.getProperty('ADMIN_KEY');
  if (ADMIN_KEY && ADMIN_KEY !== 'PUT_ADMIN_KEY_HERE') { if (saved !== ADMIN_KEY) pr.setProperty('ADMIN_KEY', ADMIN_KEY); return ADMIN_KEY; }
  return saved || '';
}
function keyOk_(e) { const k = adminKey_(); return !!(k && e.parameter.key && e.parameter.key === k); }

// 시트 두 장. 파이어베이스로 옮길 때 players/{pid}, sessions/{sid} 문서로 그대로 옮기면 된다
// 열은 뒤에만 더한다(앞 열 순서를 바꾸면 예전 줄이 어긋난다). 2026-12-04: 접속 환경·경로·플레이 내용·방문·클로드 테스트(test) 추가
const COLS = {
  players:  ['pid','name','country','age','device','lang','firstSeen','lastSeen','sessions','playSec','bestCash',
             'browser','screen','tz','ref','test','char','admin'],
  sessions: ['sid','pid','city','device','version','startedAt','updatedAt','playSec','cashStart','cashEnd','earned',
             'browser','screen','orient','tz','localHour','ref','jobs','jobsDelivery','jobsWalk','jobsRace','jobsEscape','jobsOther',
             'busted','maxStars','distKm','goal','test','char'],
  visits:   ['visId','vid','pid','city','version','at','updatedAt','stage','staySec','device','browser','screen','orient','tz','lang','ref','test','ev'],
};
const STAGES = ['title','signup','started'];
const AGES = ['u14','14-19','20s','30s','40s','50+'];
const CHARS = ['kay','jack'];   // 고른 캐릭터(2026-12-07). 캐릭터를 늘리면 여기에도 더한다

function sheet_(name) {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(name);
  if (!sh) { sh = ss.insertSheet(name); sh.appendRow(COLS[name]); sh.setFrozenRows(1); }
  else if (sh.getLastColumn() < COLS[name].length) sh.getRange(1, 1, 1, COLS[name].length).setValues([COLS[name]]);   // 새 열 제목 붙이기
  return sh;
}
function out_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function id_(v) { v = String(v || ''); return /^[a-z0-9]{8,32}$/.test(v) ? v : null; }
function num_(v, max) { v = Math.round(Number(v) || 0); return Math.max(0, Math.min(max, v)); }
// 수식으로 해석되지 않게 맨 앞 = + - @ 를 지우고, 글자 수를 자른다
function txt_(v, n) { return String(v || '').replace(/[\u0000-\u001f<>]/g, '').replace(/^[=+\-@\s]+/, '').trim().slice(0, n); }

function findRow_(sh, key) {
  const last = sh.getLastRow();
  if (last < 2) return 0;
  const c = sh.getRange(2, 1, last - 1, 1).createTextFinder(key).matchEntireCell(true).findNext();
  return c ? c.getRow() : 0;
}
function read_(sh, row) { const n = sh.getLastColumn(), v = sh.getRange(row, 1, 1, n).getValues()[0]; const o = {}; sh.getRange(1, 1, 1, n).getValues()[0].forEach((k, i) => { if (k) o[k] = v[i]; }); return o; }
function write_(sh, name, row, o) { const v = [COLS[name].map(k => o[k] === undefined ? '' : o[k])]; if (row) sh.getRange(row, 1, 1, v[0].length).setValues(v); else sh.appendRow(v[0]); }

// 같은 플레이어가 1분에 40번 넘게 보내면 무시(장난 막기)
function tooMany_(pid) {
  const c = CacheService.getScriptCache(), k = 'r' + pid, n = Number(c.get(k) || 0);
  if (n > 40) return true;
  c.put(k, String(n + 1), 60);
  return false;
}

// 접속 환경 값(플레이어·판·방문 공통)
function env_(o, d) {
  o.device = txt_(d.device, 30); o.browser = txt_(d.browser, 20); o.screen = txt_(d.screen, 12);
  o.tz = txt_(d.tz, 40); o.ref = txt_(d.ref, 40);
  if (d.test) o.test = 1;
}

function doPost(e) {
  let d;
  try { d = JSON.parse(e.postData.contents); } catch (err) { return out_({ ok: false }); }
  if (d.test) return out_({ ok: true });   // 클로드 테스트 기록은 저장하지 않는다(2026-12-13 사용자 선택, 시트가 시험 기록으로 가득 찼음)
  if (d.type === 'visit') return visit_(d);
  const pid = id_(d.pid);
  if (!pid || tooMany_(pid)) return out_({ ok: false });
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const now = new Date();
    const P = sheet_('players');
    const pr = findRow_(P, pid);
    const p = pr ? read_(P, pr) : { pid: pid, firstSeen: now, sessions: 0, playSec: 0, bestCash: 0 };
    p.lastSeen = now;
    if (d.type === 'player') {
      const name = txt_(d.name, 16), country = /^[A-Z]{2}$/.test(d.country) ? d.country : '', age = AGES.indexOf(d.age) >= 0 ? d.age : '';
      if (!name) return out_({ ok: false });   // 닉네임만 필수
      p.name = name; p.country = country; p.age = age; p.char = CHARS.indexOf(d.char) >= 0 ? d.char : '';
      env_(p, d); p.lang = txt_(d.lang, 12);
      write_(P, 'players', pr, p);
      return out_({ ok: true });
    }
    if (d.type === 'session') {
      const sid = id_(d.sid);
      if (!sid) return out_({ ok: false });
      const S = sheet_('sessions');
      const sr = findRow_(S, sid);
      const s = sr ? read_(S, sr) : { sid: sid, pid: pid, startedAt: now, playSec: 0, cashStart: num_(d.cashStart, 1e9) };
      if (String(s.pid) !== pid) return out_({ ok: false });
      const play = num_(d.playSec, 86400), before = Number(s.playSec) || 0;
      s.city = txt_(d.city, 20); s.version = txt_(d.version, 10); env_(s, d);
      s.orient = d.orient === 'landscape' ? 'landscape' : 'portrait'; s.localHour = num_(d.localHour, 23);
      ['jobs','jobsDelivery','jobsWalk','jobsRace','jobsEscape','jobsOther','busted'].forEach(k => s[k] = num_(d[k], 9999));
      s.maxStars = num_(d.maxStars, 5); s.distKm = Math.max(0, Math.min(99999, Number(d.distKm) || 0)); s.goal = d.goal ? 1 : 0; s.char = CHARS.indexOf(d.char) >= 0 ? d.char : '';
      s.updatedAt = now; s.playSec = Math.max(before, play);
      s.cashEnd = num_(d.cash, 1e9); s.earned = Math.max(0, s.cashEnd - (Number(s.cashStart) || 0));
      write_(S, 'sessions', sr, s);
      if (!sr) p.sessions = (Number(p.sessions) || 0) + 1;
      p.playSec = (Number(p.playSec) || 0) + Math.max(0, s.playSec - before);
      p.bestCash = Math.max(Number(p.bestCash) || 0, s.cashEnd);
      if (!p.device) p.device = s.device;
      write_(P, 'players', pr, p);
      return out_({ ok: true });
    }
    return out_({ ok: false });
  } finally { lock.releaseLock(); }
}

// 방문: 페이지를 열 때마다 한 줄(visId). 입력 전 방문자도 vid로 남는다
function visit_(d) {
  const vid = id_(d.vid), visId = id_(d.visId);
  if (!vid || !visId || tooMany_(vid)) return out_({ ok: false });
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const now = new Date(), V = sheet_('visits'), r = findRow_(V, visId);
    const v = r ? read_(V, r) : { visId: visId, vid: vid, at: now };
    if (String(v.vid) !== vid) return out_({ ok: false });
    v.updatedAt = now; v.pid = id_(d.pid) || v.pid || ''; v.city = txt_(d.city, 20); v.version = txt_(d.version, 10);
    const st = STAGES.indexOf(d.stage);   // 단계는 앞으로만(title → signup → started)
    if (st > STAGES.indexOf(String(v.stage))) v.stage = d.stage; else if (!v.stage) v.stage = 'title';
    if (d.ev) v.ev = String(d.ev).replace(/[^a-z_0-9@.,]/g, '').slice(0, 200);
    v.staySec = Math.max(Number(v.staySec) || 0, num_(d.staySec, 86400));
    env_(v, d); v.orient = d.orient === 'landscape' ? 'landscape' : 'portrait'; v.lang = txt_(d.lang, 12);
    write_(V, 'visits', r, v);
    return out_({ ok: true });
  } finally { lock.releaseLock(); }
}

// 관리자 페이지가 읽어 가는 곳. 키가 맞아야만 준다
function doGet(e) {
  // 게임이 "이 플레이어가 관리자인가"만 묻는다(키 없이, 참/거짓만 돌려줌). 관리자는 옷 변경 메뉴가 보인다(2026-12-10)
  if (e.parameter.act === 'me') {
    const pid = id_(e.parameter.pid);
    if (!pid) return out_({ ok: true, admin: false });
    const P = sheet_('players'), r = findRow_(P, pid);
    return out_({ ok: true, admin: !!(r && Number(read_(P, r).admin) === 1) });
  }
  // 관리자 페이지가 플레이어를 관리자로 지정·해제한다(키 필요)
  if (e.parameter.act === 'setAdmin') {
    if (!keyOk_(e)) return out_({ ok: false, error: 'key' });
    const pid = id_(e.parameter.pid), lock = LockService.getScriptLock();
    if (!pid) return out_({ ok: false });
    lock.waitLock(10000);
    try {
      const P = sheet_('players'), r = findRow_(P, pid);
      if (!r) return out_({ ok: false });
      const p = read_(P, r); p.admin = e.parameter.v === '1' ? 1 : ''; write_(P, 'players', r, p);
      return out_({ ok: true, admin: p.admin === 1 });
    } finally { lock.releaseLock(); }
  }
  if (!keyOk_(e)) return out_({ ok: false, error: 'key' });
  const rows = name => {
    const sh = sheet_(name), last = sh.getLastRow();
    if (last < 2) return [];
    const from = Math.max(2, last - 20000 + 1);   // 너무 많으면 최근 2만 줄만
    const head = COLS[name];
    return sh.getRange(from, 1, last - from + 1, head.length).getValues().map(r => { const o = {}; head.forEach((k, i) => o[k] = r[i] instanceof Date ? r[i].toISOString() : r[i]); return o; });
  };
  return out_({ ok: true, players: rows('players'), sessions: rows('sessions'), visits: rows('visits'), at: new Date().toISOString() });
}
