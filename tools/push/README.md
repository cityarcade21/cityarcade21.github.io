# Room1009 휴대폰 푸시 알림 (2026-12-22)

사용자 선택: 1시간 쉼이 끝나면(2026-12-22 2시간→1시간) 그 사람에게만 알림, 서버는 Cloudflare Worker, 버튼은 시안 A(금테), 알림 글은 다음 방문 인물 말투로 무작위.

- `worker.js`: 예약 받기(`POST /sub {sub, at}`), 지우기(`/unsub`), 바로 한 번 보내기(`/test`), 5분마다 때가 된 것 보내기(cron). 내용 없는 푸시 + VAPID 서명만 함
- `room1009/sw.js`: 푸시를 받으면 캐시 `r9push/next`의 인물로 알림 글을 고름(대사 목록도 여기)
- `room1009/index.html`: `PUSH_URL`·`PUSH_PUB`, 왼쪽 위 종 그림 + 스위치 `#ntf`, 다음 방문 인물 `r9_nextChar`(VISIT 누르면 지움)
- 올린 곳: Worker `room1009-push`(https://room1009-push.avecvalse.workers.dev), KV `room1009-push-PUSH`, 비밀 값 VAPID_JWK. Cloudflare 커넥터(Workers Scripts·KV 편집 권한)로 올림
- `PUSH_URL`이 빈 글자면 버튼이 안 보인다(서버를 올리기 전 안전장치)

## 올리기
1. `npx wrangler kv namespace create PUSH` → 나온 id를 `wrangler.toml`의 `KV_ID` 자리에
2. 개인키를 비밀 값으로: `npx wrangler secret put VAPID_JWK` (값은 공개키 `PUB`와 짝인 P-256 JWK 글자. 저장소에 넣지 않음)
3. `npx wrangler deploy` → 나온 주소를 `room1009/index.html`의 `PUSH_URL`에
- 키를 새로 만들면 `worker.js`의 `PUB`와 `index.html`의 `PUSH_PUB`를 같이 바꾸고, 이미 켠 사람은 구독이 끊긴다

## 시험
- 서명 확인: 실제 크롬 구독에 `/test` → FCM이 201이면 서명 맞음
- 알림 글 확인: 크롬 개발자 도구 `ServiceWorker.deliverPushMessage`로 넣고 `getNotifications()`
