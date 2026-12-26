// Room1009 푸시 알림 받기(2026-12-22 사용자 선택: 1시간 쉼이 끝나면(2026-12-22 2시간→1시간) 알림, 글은 다음에 나올 인물 말투로 무작위)
// 서버(tools/push/worker.js)는 내용 없는 푸시만 보낸다. 누가 나올지는 게임(index.html)이 캐시 'r9push'의 'next'에 적어 둔다.
const LINES={
 kay:{n:'K',l:["Door's unlocked. Don't make it weird.","Coffee's on. Knock if you're coming.","I'm up. Old records, no plans. 1009.","You can stop waiting now."]},
 mayparker:{n:'May',l:["Room 1009 is ready for your check-up.","Your table's open. Feeling lucky?","Visiting hours just started, sweetheart.","I've dealt you in. Come knock."]},
 midori:{n:'Midori',l:["I'm wearing something new. Come see it on me.","Door's open. I'm not waiting long.","Finished my fitting. Want to be the first to look?","1009. Come knock, I'll be ready."]}
};
async function nextChar(){try{const c=await caches.open('r9push'),r=await c.match('next');if(r){const j=await r.json();if(LINES[j.c])return j.c}}catch(e){}return 'kay'}
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('push',e=>e.waitUntil((async()=>{
 const c=LINES[await nextChar()],line=c.l[Math.random()*c.l.length|0];
 await self.registration.showNotification(c.n,{body:line,icon:'icon/favicon-192.png',tag:'r9door',renotify:true,data:{url:'./'}});
})()));
self.addEventListener('notificationclick',e=>{e.notification.close();e.waitUntil((async()=>{
 const url=new URL('./',self.registration.scope).href,L=await self.clients.matchAll({type:'window',includeUncontrolled:true});
 for(const w of L)if(w.url.startsWith(url)&&'focus' in w){try{await w.navigate(url)}catch(x){}return w.focus()}
 return self.clients.openWindow(url);
})())});
self.addEventListener('fetch',()=>{});   // 앱 설치 조건(옛 크롬)
