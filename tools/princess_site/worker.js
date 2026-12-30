// princess.recordish.com: cityarcade21.com/princess/ 의 "Talk with Princess"를 그대로 보여 준다. 배포하면 몇 분 안에 여기도 바뀐다.
// 화면은 폴더 밖 파일(lib, dance, chars/bess, tools/characters/mouth.js, talk)도 쓰므로 그 길만 골라 비춘다. 나머지 주소는 404
const SRC = 'https://cityarcade21.com';
const ALLOW = [/^\/princess\//, /^\/lib\/three\.min\.js$/, /^\/dance\/(dance|facenorm|clothfix|sleevefix)\.js$/, /^\/tools\/characters\/mouth\.js$/, /^\/chars\/bess\//, /^\/talk\/(tone\.js|ear\.js|ear\/|opus\/)/];
export default {
  async fetch(req) {
    const u = new URL(req.url);
    if (u.protocol === 'http:') { u.protocol = 'https:'; return Response.redirect(u.href, 301); }
    if (req.method !== 'GET' && req.method !== 'HEAD') return new Response('', { status: 405 });
    // 화면의 '../lib/…' 길이 그대로 맞도록 첫 주소를 /princess/ 로 보낸다
    if (u.pathname === '/' || u.pathname === '/index.html' || u.pathname === '/princess') return Response.redirect(u.origin + '/princess/' + u.search, 302);
    if (u.pathname === '/favicon.ico') u.pathname = '/princess/icon/favicon-32.png';
    if (u.pathname.includes('..') || /%/.test(u.pathname) || !ALLOW.some(a => a.test(u.pathname))) return new Response('없는 주소입니다', { status: 404, headers: { 'content-type': 'text/plain; charset=utf-8' } });
    // 판 번호(?ver)가 붙은 녹음 묶음은 오래, 나머지는 짧게 둔다
    const age = /^\/princess\/lines\/.+\.(bin|wasm|js|mjs)$/.test(u.pathname) && u.search ? 604800 : /\/$|\.html$|lines\.json$/.test(u.pathname) ? 60 : 600;
    const r = await fetch(SRC + u.pathname + u.search, { method: req.method, cf: { cacheTtlByStatus: { '200-299': age, '300-599': 0 }, cacheEverything: true } });
    if (r.status === 404) return new Response('없는 주소입니다', { status: 404, headers: { 'content-type': 'text/plain; charset=utf-8', 'cache-control': 'no-store' } });
    if (!r.ok) return new Response('잠시 뒤 다시 열어 주세요', { status: 502, headers: { 'content-type': 'text/plain; charset=utf-8', 'cache-control': 'no-store' } });
    const h = new Headers({ 'content-type': r.headers.get('content-type') || 'application/octet-stream', 'cache-control': 'public, max-age=' + age, 'x-content-type-options': 'nosniff' });
    return new Response(r.body, { headers: h });
  }
};
