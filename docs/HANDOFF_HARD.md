# 어려운 일 세션 인수인계 (7 → 8, 2026-12-07)

어려운 일 7(session_01CejgdCKFhPh3aeoXrWoQuH)이 사용자 요청으로 어려운 일 8로 옮기며 적은 것(그 앞은 어려운 일 6). 규칙은 CLAUDE.md, 전체 상태는 docs/HANDOFF.md.

## 남은 일
- **케이 옷 랜덤 + 낮 밝기 75% 배포 확인**: `claude/kay-light-hard7`(옷 랜덤 `claude/kay-outfit-game-hard7` 포함)로 배포 세션에 요청함. 완료 알림은 어려운 일 7 주소로 갈 수 있으니, 실제 주소 index.html에 `function kayFit`·`function kayLit`이 있는지 직접 보고, `FIT=cocktail_05 node tools/tests/kay_shot.js <접두어> https://cityarcade21.github.io/ 1 14 seoul`(낮)과 hour 22(밤)를 찍어 본 뒤 사용자에게 완료를 알릴 것. 끝나면 케이12(session_01CejgdDgKVN1USSjz6q6Tk1, 밝기 제보를 넘긴 곳)와 K 의상 9(session_01Cejgd9qjftoDiCqgfSY1YQ, 옷을 넘긴 곳)에도 알릴 것
- **사용자 답 대기(묻지 않은 채 진행하지 말 것)**: ① 달리기 0.218이 괜찮은지(아직 튀면 더 매끈한 후보, 더 빠르게면 33·36km 후보를 kay_run_video.js 영상으로) ② 와이드 팬츠(knitwide)를 그대로 둘지, 고쳐질 때까지 뺄지(달릴 때 접힌 다리 쪽 바지 아래가 통째로 들림. 옷 파일 문제라 K 의상 9에 알림. 빼려면 kayFit에서 shape 'knitwide'를 거르면 됨)
- 실제 휴대폰 성능은 못 쟀음(옷을 입으면 케이 삼각형 약 0.7만 → 1.9만). 사용자가 느려졌다고 하면 옷 파일의 skin 조각 줄이기(game_outfit.py, K 의상 쪽)
- 끝난 것: 케이 걷기 0.217(사용자 "완벽"), 케이 달리기 0.218(사용자 선택 1번: 시속 30km·튐 줄임, 실제 주소 확인)
- 유키 치마 한 통(사용자 선택 2번): `claude/yuki-skirt2-hard6` @ d8b5470 을 유키6(session_01CejgdBdCf6CRRs6YJK7dLC)에 넘김. 게임 코드에는 아직 안 넣음(걷기 코드에 skirtFix 계산, shorts의 col 지원 필요). 자세한 것은 docs/HANDOFF_YUKI.md 맨 아래(유키 브랜치)
- K 반영 1(session_01CejgdBBteRXKX7QumQJ4We)이 출렁임 세기(JIG.walk 0.6, JIG.acc 0.2)를 사용자에게 물어볼 수 있음. 바꾸라는 연락이 오면 index.html의 JIG 값만 고치면 됨

## 오늘 끝난 일(모두 배포·실제 주소 확인)
- 0.200 Room1009 지퍼 니트 가슴골 피부 얼룩: 옷의 몸 변형(morph)만 새 몸에서 다시 만든 값으로 교체(tools/room1009/hi/remorph.py, README)
- 0.206 케이 달리기(KR), 0.209 운전석 케이(kayModel·kayInst·kaySeat·kayReach·kayDrive, KS), 0.212 달릴 때 쥔 손(KR.fist 45), 0.214 가슴 출렁임(kayJig, JIG), 0.215 케이 1.1배(KSC .11)와 운전석 다리 자세

## 케이 게임 코드 지도(index.html, `grep -n`으로 찾기)
- `kayModel`(모델·그림 한 번 받기) → `kayInst`(인스턴스. 걷는 케이와 운전석 케이가 geometry·material 공유) → `loadKay`(걷는 케이), `kaySeat`/`kayDrive`/`kayReach`(운전석)
- 옷 랜덤: `kayFit`(list.json에서 모양→색 고르기, `?fit=<id>`로 지정, 고른 것은 window.__kayFit) → `kayModel`이 티·반바지를 빼고 몸 삼각형 hide를 뺀 뒤 옷·살 조각을 붙임. 옷 파일 chars/kay/outfits/, 만드는 도구 tools/characters/makehuman/outfits/game_outfit.py(K 의상 세션 담당)
- 낮 밝기: `kayLit(day)`(setEnv 쪽 `kayLit(k.day)`에서 부름. 낮일수록 케이 재질 바탕색 75%까지, 발광 .204→.05. 재질 목록 kayLit.M). 후보 비교 `node tools/tests/kay_light_sheet.js <저장.png> [주소] [city] [hour] [wx] '[{e,c}]'`. 원인은 발광이 아니라 햇빛 합이 넘쳐서였음(발광만 줄여서는 안 바뀜)
- 값: `KSC` 크기, `KS` 운전석 자리, `KR` 달리기, `KW` 걷기(walk 브랜치), `JIG` 출렁임. KR·KW·JIG는 window.__KR·__KW·__JIG로 시험에서 바꿀 수 있음
- 한 줄 끝에 `//` 주석을 붙일 때 같은 줄 뒤에 다른 선언이 있으면 통째로 주석이 됨(출렁임 작업 때 실제로 겪음). 주석은 줄을 따로

## 확인 도구
- `node tools/tests/kay_shot.js <접두어> [주소] [1|0] [hour] [city]`: 걷기·달리기 화면
- `node tools/tests/kay_drive_shot.js …`: 운전 화면. `CLOSE=1`이면 가까이 6각도(low·under는 차 밑으로 발이 나오는지 보는 컷)
- `node tools/tests/kay_run_video.js <저장.mp4> [주소] '[후보 JSON 최대 4]'`: 달리기 후보를 2×2 영상으로(뒤 3초·옆 3초, 소리 포함). `kay_run_meas.js '[후보]'`는 한 주기 골반·발 높이(cm)
- `node tools/tests/kay_run_sheet.js <폴더> [주소] '[후보 JSON]'`: 자세를 멈춰 8박자×뒤·옆·앞. `SP=1.6`이면 걷기, 후보에 `"W":{…}`로 걷기 값
- 로컬 서버: 저장소 맨 위에서 `python3 -m http.server 8802 --bind 127.0.0.1`(끝나면 끌 것)

## 배운 것
- 움직임 시안은 멈춘 화면 말고 영상으로(kay_run_video.js). 가짜 시계는 처음부터 켜야 함(중간에 켜면 게임 시간이 튀어 화면이 빔). 걷는 방향은 화면 기준이라 옆에서 찍을 때는 옆 방향 키를 눌러야 함
- 시험 서버(8802)는 명령 하나 안에서 켜고 끌 것(백그라운드로 남기지 않기)
- 시안은 후보 3~4개를 한 장에, 멈춘 자세라 움직임을 못 봤으면 그렇게 말할 것. 사용자가 숫자 하나만 답하면 첫 질문에만 적용하고 나머지는 다시 물을 것
- 배포 세션이 그 사이 main을 올리면 CHANGELOG만 충돌함: 양쪽 줄을 남기고 우리 줄을 맨 아래로
- claude/kay-outfits는 main과 차이가 수백 파일이라 통째로 합치지 말고 필요한 파일만 `git checkout <브랜치> -- <파일>`로 가져올 것
