# 어려운 일 세션 인수인계 (6 → 7, 2026-12-06)

어려운 일 6(session_01CejgdE8Qt2meJuAnKK4CXH)이 대화가 길어져 멈추며 적은 것. 규칙은 CLAUDE.md, 전체 상태는 docs/HANDOFF.md.

## 남은 일
- 케이 걷기 고침은 0.217로 배포·확인 끝(사용자 "완벽"). 케이 달리기 고침(사용자 선택 1번: 시속 30km, 튐 줄임)은 `claude/kay-run-hard7`로 배포 요청함(어려운 일 7). 후보를 다시 낼 때는 `node tools/tests/kay_run_video.js <저장.mp4> [주소] '[후보 JSON]'`으로 실제 속도 영상을 만들어 보여 줄 것(멈춘 화면으로는 튐을 못 봄)
- 유키 치마 한 통(사용자 선택 2번): `claude/yuki-skirt2-hard6` @ d8b5470 을 유키6(session_01CejgdBdCf6CRRs6YJK7dLC)에 넘김. 게임 코드에는 아직 안 넣음(걷기 코드에 skirtFix 계산, shorts의 col 지원 필요). 자세한 것은 docs/HANDOFF_YUKI.md 맨 아래(유키 브랜치)
- K 반영 1(session_01CejgdBBteRXKX7QumQJ4We)이 출렁임 세기(JIG.walk 0.6, JIG.acc 0.2)를 사용자에게 물어볼 수 있음. 바꾸라는 연락이 오면 index.html의 JIG 값만 고치면 됨

## 오늘 끝난 일(모두 배포·실제 주소 확인)
- 0.200 Room1009 지퍼 니트 가슴골 피부 얼룩: 옷의 몸 변형(morph)만 새 몸에서 다시 만든 값으로 교체(tools/room1009/hi/remorph.py, README)
- 0.206 케이 달리기(KR), 0.209 운전석 케이(kayModel·kayInst·kaySeat·kayReach·kayDrive, KS), 0.212 달릴 때 쥔 손(KR.fist 45), 0.214 가슴 출렁임(kayJig, JIG), 0.215 케이 1.1배(KSC .11)와 운전석 다리 자세

## 케이 게임 코드 지도(index.html, `grep -n`으로 찾기)
- `kayModel`(모델·그림 한 번 받기) → `kayInst`(인스턴스. 걷는 케이와 운전석 케이가 geometry·material 공유) → `loadKay`(걷는 케이), `kaySeat`/`kayDrive`/`kayReach`(운전석)
- 옷 랜덤: `kayFit`(list.json에서 모양→색 고르기, `?fit=<id>`로 지정, 고른 것은 window.__kayFit) → `kayModel`이 티·반바지를 빼고 몸 삼각형 hide를 뺀 뒤 옷·살 조각을 붙임. 옷 파일 chars/kay/outfits/, 만드는 도구 tools/characters/makehuman/outfits/game_outfit.py(K 의상 세션 담당)
- 값: `KSC` 크기, `KS` 운전석 자리, `KR` 달리기, `KW` 걷기(walk 브랜치), `JIG` 출렁임. KR·KW·JIG는 window.__KR·__KW·__JIG로 시험에서 바꿀 수 있음
- 한 줄 끝에 `//` 주석을 붙일 때 같은 줄 뒤에 다른 선언이 있으면 통째로 주석이 됨(출렁임 작업 때 실제로 겪음). 주석은 줄을 따로

## 확인 도구
- `node tools/tests/kay_shot.js <접두어> [주소] [1|0] [hour] [city]`: 걷기·달리기 화면
- `node tools/tests/kay_drive_shot.js …`: 운전 화면. `CLOSE=1`이면 가까이 6각도(low·under는 차 밑으로 발이 나오는지 보는 컷)
- `node tools/tests/kay_run_video.js <저장.mp4> [주소] '[후보 JSON 최대 4]'`: 달리기 후보를 2×2 영상으로(뒤 3초·옆 3초, 소리 포함). `kay_run_meas.js '[후보]'`는 한 주기 골반·발 높이(cm)
- `node tools/tests/kay_run_sheet.js <폴더> [주소] '[후보 JSON]'`: 자세를 멈춰 8박자×뒤·옆·앞. `SP=1.6`이면 걷기, 후보에 `"W":{…}`로 걷기 값
- 로컬 서버: 저장소 맨 위에서 `python3 -m http.server 8802 --bind 127.0.0.1`(끝나면 끌 것)

## 배운 것
- 시안은 후보 3~4개를 한 장에, 멈춘 자세라 움직임을 못 봤으면 그렇게 말할 것. 사용자가 숫자 하나만 답하면 첫 질문에만 적용하고 나머지는 다시 물을 것
- 배포 세션이 그 사이 main을 올리면 CHANGELOG만 충돌함: 양쪽 줄을 남기고 우리 줄을 맨 아래로
- claude/kay-outfits는 main과 차이가 수백 파일이라 통째로 합치지 말고 필요한 파일만 `git checkout <브랜치> -- <파일>`로 가져올 것
