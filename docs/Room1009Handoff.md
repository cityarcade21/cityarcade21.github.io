# Room1009 인수인계

Room1009(`room1009/index.html`)만의 인수인계 문서다. 이 게임을 고치기 전에 끝까지 읽고, 새 인수인계도 여기에 적는다. 공통 규칙은 `CLAUDE.md`, 배포 방법·다른 게임은 `docs/HANDOFF.md`.
2026-12-29에 `docs/HANDOFF.md`에서 나눴다(사용자 요청). 배포 상태는 적을 때 기준이니 `docs/CHANGELOG.md` 맨 아래와 실제 주소로 다시 확인한다.

- 주소: https://cityarcade21.com/room1009/
- 작업 브랜치: `claude/sweet-rubin-ejh84p` · 마지막 세션: 룸1009호20 → 룸1009호21(2026-12-27)

## 지금 상태·사용자 결정·남은 질문 (룸1009호21)

- 케이·미도리·메이는 옷을 입고 나오고 셋 다 8%는 맨몸(사용자 결정). 세리나는 출연하지 않음. 재킷 벌리기는 삭제(사용자 결정)
- 답 못 받은 질문: 케이 바지 옷 4벌 영상 확인 / 메이 옷 같은 작업 / 둘 다
- 보여주기 확률: room1009/index.html `BOOB.p`(가슴)·`BOOB.pb`(엉덩이)가 대사 때 값, 춤은 `DL` 목록에서 고르게. 말없이·한 바퀴·"들어와"·샤워 대사 때는 안 나옴. 빠지는 옷은 `JX`·`NOB`·`NOH`·`NS`. 문 열릴 확률은 `const open=`
- 쉬는 중 화면 알림 단추: 왼쪽 위 종 그림 + 스위치(`#ntf`·`ntfShow`, 사용자 시안 B). 실제 휴대폰에서 눌러 켜지는지는 확인 안 함
- 휴대폰 푸시 알림(브랜치 `claude/room1009-push`): 버튼 배포됨(0.623), Worker 주소도 `PUSH_URL`에 들어 있음. 보관 문서의 "Worker 올리기가 남음"은 지난 일(보관: "Room1009 휴대폰 푸시 알림")

## 다른 세션이 남긴 Room1009 일

- 미진을 Room1009에 넣을지, 유진의 Room1009 무작위 등장은 답 못 받음(`docs/HANDOFF.md`의 미진·유진 항목)
- 댄스의 미진 쇄골 올림(`ACLC`)은 Room1009에는 안 들어감
- main에 안 들어간 브랜치 `claude/practical-dijkstra-9q9zgs`: 화질 자동 낮추기

## 더 볼 문서

- `docs/room1009.md`: Room1009(/room1009/, 1009호 문을 노크하면 K가 나와서 한마디·욕·들어오라·"어때?"(한 바퀴 돌기) 하거나 없는 척하는 작은 게임. 3D Kay, 옷 6벌이 노크마다 바뀜, 영어 자막·Bella 음성). 남은 일은 그 문서 맨 아래
- `docs/room1009_outfits.md`: 옷 / `docs/room1009_lines.md`·`docs/room1009_lines_v2.md`: 대사 / `docs/CASTING.md`: 누가 나오는지
- 지난 인수인계: `docs/HANDOFF_ARCHIVE.md`에서 "룸1009호20", "룸1009호19", "룸1009호15", "Room1009 휴대폰 푸시 알림"
