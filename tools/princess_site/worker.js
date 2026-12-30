// princess.recordish.com: cityarcade21.com/princess/ 의 "Talk with Princess"를 맨 위 주소(/)에서 그대로 보여 준다. 배포하면 몇 분 안에 여기도 바뀐다.
// 화면이 쓰는 폴더 밖 파일(OUT: lib, dance, chars/bess, tools/characters/mouth.js, talk의 귀·tone·opus)은 같은 길로, 나머지 주소는 /princess/ 아래에서 찾는다. 없으면 404
const SRC = 'https://cityarcade21.com';
const OUT = [/^\/lib\/three\.min\.js$/, /^\/dance\/(dance|facenorm|clothfix|sleevefix)\.js$/, /^\/tools\/characters\/mouth\.js$/, /^\/chars\/bess\//, /^\/talk\/(tone\.js|ear\.js|ear\/|opus\/)/];
export default {
  async fetch(req) {
    const u = new URL(req.url);
    if (u.protocol === 'http:') { u.protocol = 'https:'; return Response.redirect(u.href, 301); }
    if (req.method !== 'GET' && req.method !== 'HEAD') return new Response('', { status: 405 });
    // 예전 주소 /princess/… 는 맨 위 주소로 보낸다(2026-12-30 사용자 "princess.recordish.com/ 이거임")
    if (/^\/princess(\/|$)/.test(u.pathname)) return Response.redirect(u.origin + (u.pathname.slice(9) || '/') + u.search, 301);
    if (u.pathname === '/favicon.ico') u.pathname = '/icon/favicon-32.png';
    if (u.pathname.includes('..') || /%/.test(u.pathname)) return new Response('없는 주소입니다', { status: 404, headers: { 'content-type': 'text/plain; charset=utf-8' } });
    const path = OUT.some(a => a.test(u.pathname)) ? u.pathname : '/princess' + (u.pathname === '/index.html' ? '/' : u.pathname);
    // 판 번호(?ver)가 붙은 녹음 묶음은 오래, 나머지는 짧게 둔다
    const age = /^\/lines\/.+\.(bin|wasm|js|mjs)$/.test(u.pathname) && u.search ? 604800 : /\/$|\.html$|lines\.json$/.test(path) ? 60 : 600;
    const r = await fetch(SRC + path + u.search, { method: req.method, cf: { cacheTtlByStatus: { '200-299': age, '300-599': 0 }, cacheEverything: true } });
    if (r.status === 404) return new Response('없는 주소입니다', { status: 404, headers: { 'content-type': 'text/plain; charset=utf-8', 'cache-control': 'no-store' } });
    if (!r.ok) return new Response('잠시 뒤 다시 열어 주세요', { status: 502, headers: { 'content-type': 'text/plain; charset=utf-8', 'cache-control': 'no-store' } });
    const h = new Headers({ 'content-type': r.headers.get('content-type') || 'application/octet-stream', 'cache-control': 'public, max-age=' + age, 'x-content-type-options': 'nosniff' });
    return new Response(r.body, { headers: h });
  }
};
