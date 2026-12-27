// 앱 설치 조건(옛 크롬·삼성 인터넷은 서비스 워커가 있어야 설치가 뜬다). 저장은 하지 않는다: 큰 파일은 lines.js가 따로 저장하고, 새로 올린 판을 가리지 않게
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',()=>{});
