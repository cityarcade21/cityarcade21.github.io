# 댄스게임 인수인계

댄스게임(`dance/index.html`, `dance/dance.js`)만의 인수인계 문서다. 이 게임을 고치기 전에 끝까지 읽고, 새 인수인계도 여기에 적는다. 공통 규칙은 `CLAUDE.md`, 배포 방법·다른 게임은 `docs/HANDOFF.md`.
2026-12-29에 `docs/HANDOFF.md`에서 나눴다(사용자 요청). 배포 상태는 적을 때 기준이니 `docs/CHANGELOG.md` 맨 아래와 실제 주소로 다시 확인한다.

- 주소: https://cityarcade21.com/dance/
- 브랜치 `claude/dance-auto-1797600888`(댄스게임작업2가 넘길 때 적은 것) · 마지막 세션: 댄스게임작업3

## 지금 상태·남은 질문 (댄스게임작업3)

- 흔들림 값은 dance/index.html `danceJig`·`JG`, 점검은 `ALL=1 node tools/dance_jig_check.js`
- 답 못 받은 질문: 흔들림을 영상으로 볼지·배포할지, 미도리 목 길이가 괜찮은지

## 다른 세션이 남긴 댄스 일

- **② 미진 팔 올린 자세(끝)**: 미진6이 넘긴 일. 사용자 C 고름 → dance/dance.js `ACLC.mijin=[-30,.65,52]`(K.acl, hips.js·moves.js가 읽음). 사용자 "직접배포"로 페이블38이 main에 0.682로 바로 올림(미진 172cm 몸 포함). 실제 주소 VERSION·ACLC·dance_check 문제 없음 확인, 티 차림 두 팔 위 사진은 올린 코드로 로컬에서 확인(깨짐 없음). 레이스 옷 팔 올린 자세는 사진으로 안 봄. Room1009 쇄골 올림은 따로라 안 들어감. 찍을 때는 tools/characters/makehuman/mijin/up_shot.js를 쓸 것(K.B 뼈 자리로 재면 쉬는 자세 값이 나와 틀림)
- 댄스 승무원 치마 앞 밑단: 사용자가 기울기를 알고 올림. 실제 주소 확인 남음
- 페이블38 미진 배포 요청은 시티배포6에서 사용자가 "보류". 그런데 페이블38이 0.682로 main에 바로 올려 비치는 레이스 속옷(dance/index.html mijin fits의 lace_gray)이 실제 사이트에 있음. 빼는 것은 사용자에게 물었고 답 대기
- 미진의 댄스 옷은 크롭티·요가팬츠. 몸·옷 기록은 `docs/HANDOFF.md`의 미진 항목
- 유진을 댄스에 다시 넣을지는 답 못 받음(`docs/HANDOFF.md`의 유진 항목)
- main에 안 들어간 브랜치 `claude/practical-dijkstra-9q9zgs`: 화질 자동 낮추기

## 확인

- 인물 옷·목록을 바꾸면 `node tools/dance_check.js`가 "문제 없음"이어야 한다. 배포 뒤에는 `node tools/dance_check.js https://cityarcade21.com/dance/`

## 더 볼 문서

- `docs/CASTING.md` "2. 댄스게임": 고를 수 있는 인물·관객
- 지난 인수인계: `docs/HANDOFF_ARCHIVE.md`에서 "댄스게임작업2 → 댄스게임작업3", "댄스게임 작업 → 댄스게임작업2", 그 앞은 "댄스게임"
