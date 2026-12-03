// 시티 아케이드 플레이어 데이터 받는 곳 (구글 시트 Apps Script)
// 쓰는 법: docs/STATS.md 참고. 시트의 확장 프로그램 > Apps Script에 이 코드를 통째로 붙여 넣고,
// ADMIN_KEY를 아무도 모르는 긴 글자로 바꾼 뒤 웹 앱으로 배포한다(실행: 나, 액세스: 모든 사용자).
// 저장소에는 키를 넣지 않는다(공개 저장소이므로).
const ADMIN_KEY = 'PUT_ADMIN_KEY_HERE';

// 시트 두 장. 파이어베이스로 옮길 때 players/{pid}, sessions/{sid} 문서로 그대로 옮기면 된다
const COLS = {
  players:  ['pid','name','country','age','device','lang','firstSeen','lastSeen','sessions','playSec','bestCash'],
  sessions: ['sid','pid','city','device','version','startedAt','updatedAt','playSec','cashStart','cashEnd','earned'],
};
const AGES = ['u14','14-19','20s','30s','40s','50+'];

function sheet_(name) {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(name);
  if (!sh) { sh = ss.insertSheet(name); sh.appendRow(COLS[name]); sh.setFrozenRows(1); }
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
function read_(sh, row) { const v = sh.getRange(row, 1, 1, sh.getLastColumn()).getValues()[0]; const o = {}; sh.getRange(1, 1, 1, v.length).getValues()[0].forEach((k, i) => o[k] = v[i]); return o; }
function write_(sh, name, row, o) { const v = [COLS[name].map(k => o[k] === undefined ? '' : o[k])]; if (row) sh.getRange(row, 1, 1, v[0].length).setValues(v); else sh.appendRow(v[0]); }

// 같은 플레이어가 1분에 40번 넘게 보내면 무시(장난 막기)
function tooMany_(pid) {
  const c = CacheService.getScriptCache(), k = 'r' + pid, n = Number(c.get(k) || 0);
  if (n > 40) return true;
  c.put(k, String(n + 1), 60);
  return false;
}

function doPost(e) {
  let d;
  try { d = JSON.parse(e.postData.contents); } catch (err) { return out_({ ok: false }); }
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
      if (!name || !country || !age) return out_({ ok: false });
      p.name = name; p.country = country; p.age = age;
      p.device = txt_(d.device, 30); p.lang = txt_(d.lang, 12);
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
      s.city = txt_(d.city, 20); s.device = txt_(d.device, 30); s.version = txt_(d.version, 10);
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

// 관리자 페이지가 읽어 가는 곳. 키가 맞아야만 준다
function doGet(e) {
  if (!e.parameter.key || ADMIN_KEY === 'PUT_ADMIN_KEY_HERE' || e.parameter.key !== ADMIN_KEY) return out_({ ok: false, error: 'key' });
  const rows = name => {
    const sh = sheet_(name), last = sh.getLastRow();
    if (last < 2) return [];
    const from = Math.max(2, last - 20000 + 1);   // 너무 많으면 최근 2만 줄만
    const head = COLS[name];
    return sh.getRange(from, 1, last - from + 1, head.length).getValues().map(r => { const o = {}; head.forEach((k, i) => o[k] = r[i] instanceof Date ? r[i].toISOString() : r[i]); return o; });
  };
  return out_({ ok: true, players: rows('players'), sessions: rows('sessions'), at: new Date().toISOString() });
}
