# 인수인계 문서 (시티 아케이드)

새 대화에서 먼저 읽는 문서입니다. 작업 규칙은 `CLAUDE.md`에 있습니다.
**이 문서만 읽고 시작하고, 아래 "주제별 문서"는 그 주제를 고칠 때만 읽습니다.** 2026-12-26에 짧게 줄였고, 줄이기 전 전체 내용은 `docs/HANDOFF_ARCHIVE.md`에 한 글자도 빼지 않고 있습니다.

## 페이블38 → 페이블39 (2026-12-27 03:50, 대화가 길어져 넘김)
- 브랜치 `claude/dance-poke-fable36`(최신 main 합침). 값·상태는 CHANGELOG 맨 아래와 실제 주소로 다시 확인할 것
- **① 카지노 배경음악(끝)**: 20곡 무작위 복구 배포 0.647 확인. 갤럭시 S21에서만 계속 지직 → 사용자 "그대로 두기". 다시 하게 되면 남은 후보는 실시간 리버브(2.6초 컨볼버)·군중 소리 부담 줄이기(32kHz→기기 속도 버퍼는 PC 측정으로 차이 없었음)
- **② 미진 팔 올린 자세(배포 요청 보냄, 실제 주소 확인 남음)**: 미진6이 넘긴 일. 사용자 C 고름 → dance/dance.js `ACLC.mijin=[-30,.65,52]`(K.acl, hips.js·moves.js가 읽음). 브랜치 `claude/funny-cray-4y0w2f` 8752d2f(미진 172cm 몸 포함)를 시티배포6에 배포 요청함(2026-12-27, 사용자 "2"). 할 일: `git fetch origin main` 뒤 CHANGELOG로 반영 확인 → `node tools/dance_check.js https://cityarcade21.com/dance/` → 실제 주소에서 미진 두 팔 위 자세 확인. **확인 못 한 것**: 옷(티·레이스) 입은 팔 올린 자세 사진 — 어깨선이 깨지면 사용자에게 사실대로 말할 것. Room1009 쇄골 올림은 따로라 안 들어감. 자세한 기록 tools/characters/makehuman/mijin/README.md 맨 아래
- 어려운 일 받는 곳은 페이블39로 바꿈(2026-12-27, 사용자 "1"). 페이블39 브랜치 `claude/youthful-ride-wwbzb4`

## 이 문서 쓰는 법

- 크기는 20KB 안쪽으로 둔다. 같은 일감의 새 인수인계를 적을 때는 예전 것을 `docs/HANDOFF_ARCHIVE.md` 맨 아래로 옮기고, 여기에는 일감마다 최신 것 하나만 남긴다
- 보관 문서는 통째로 읽지 않는다. 제목을 찾고(`grep -n '^## .*카지노' docs/HANDOFF_ARCHIVE.md`) 그 줄 범위만 읽는다
- **어떤 일감을 고치기 전에는 보관 문서에서 그 일감의 "바꾸지 않기"·"사용자 결정" 줄을 먼저 찾는다**(`grep -nE '바꾸지 않기|사용자 결정' docs/HANDOFF_ARCHIVE.md | grep 카지노 | cut -c1-300`)
- 여기 적힌 배포 상태는 적을 때 기준이다. 지금 상태는 CHANGELOG 맨 아래와 실제 주소의 VERSION으로 확인한다

## 배포

- 실제 주소 https://cityarcade21.com/ (GitHub Pages, `main` 브랜치 맨 위 폴더). 버전은 index.html의 `VERSION`
- 배포 세션은 **시티배포7**(session_01CejgdE7YYRLPimvGPjCaZD). 시티배포2·3·4·5·6에는 보내지 않는다. 배포 요청은 사용자가 하라고 할 때만
- **대화 페이지(talk/) 대답·알아듣기는 토크3 세션**이 맡음(화면 모양은 토크디자인1). 상황·대답 수와 정확도는 `node tools/talk_lines/eval.cjs <작업 폴더>`로 잰다. 만드는 순서: restore.cjs → A~I.jsonl 고치기(I: 실용 질문 p_*, 묻는 말의 짝 q_*. pair·both는 lines.js asking 주석) → rec.py → acc.cjs → build.cjs → eval.cjs → ask.cjs(묻는 말) → phone.cjs(각 파일 첫 줄에 쓰는 법). test.jsonl의 문장은 q에 옮기지 않는다. 말끝 높낮이는 tone.js(컴퓨터만), 앱 설치는 manifest.json·sw.js. 아직 정하지 않은 것: 받는 용량(약 110MB) 줄이기, 실제 휴대폰 기록으로 고치기
- 시티배포6 → 7 (2026-12-27): 마지막 main 0.683(/talk/). 0.680~0.682는 다른 세션이 main에 바로 올림
- 페이블38 미진 배포 요청은 시티배포6에서 사용자가 "보류". 그런데 페이블38이 0.682로 main에 바로 올려 비치는 레이스 속옷(dance/index.html mijin fits의 lace_gray)이 실제 사이트에 있음. 빼는 것은 사용자에게 물었고 답 대기
- 시티배포5 → 6 (2026-12-27 00:14): 마지막 main 0.678. 시티배포5가 거절한 요청 2건(옷 없는 인물·비치는 속옷이 화면에 나옴) — ① 메이 레이스 속옷·카지노 맨몸 무작위(claude/cool-cray-tt6nl8 63dcb34, 머리 변경만 0.675로 올림) ② 카지노 블랙잭 카메라(f1d064f) — ②는 그 뒤 다른 세션이 0.678로 main에 바로 올림
- 시험 화면에서 카지노 블랙잭 딜러(미도리)와 손님 1명이 옷 없이 보였음. 옷 입히는 안을 사용자에게 물었고 답 대신 새 세션을 요청함
- 버전 번호는 main에 올리는 쪽만 붙인다. 작업 브랜치에서는 `VERSION`을 바꾸지 않고 CHANGELOG에도 번호 없이 적는다. 0.99 다음은 0.100, 0.101…
- 요청 직전에 최신 main을 합치고 그 커밋 번호를 보낸다. main과의 차이가 버전 표기뿐이면 이미 배포된 것이다
- 배포 순서: 요청 브랜치 fetch → main 대비 바뀐 것·겹침 표시 확인 → `git merge --no-ff --no-commit` → 시험 서버로 바뀐 게임을 열어 봄(댄스·옷이면 `node tools/dance_check.js`) → `VERSION` 올림 + CHANGELOG '배포' 줄 → 푸시 직전 main이 움직였는지 다시 봄 → 커밋·푸시 → 3분쯤 뒤 실제 주소에서 확인
- main 푸시가 자동 안전 검사에 막힌 적이 있어, 배포마다 사용자에게 번호로 승인을 받는다(승인은 그 배포에만 해당)
- 사용자가 "직접배포"라고 하면 그 세션이 위 순서로 main에 바로 올린다

## 미진2 → 미진4 (2026-12-25, 사용자 "끝나면 미진4세션만들고 이어서")
- 브랜치 `claude/mijin-1`. **카지노의 미진은 당분간 옷 없이**(사용자 결정, 바꾸지 않기): casino/kay.js 49줄이 `mijin_game.json`(맨몸)을 받음. 옷 입히려면 그 줄 주석대로 `ch==='mijin'?'tee':ch`. 댄스의 미진 옷(크롭티·요가팬츠)은 그대로
- 미진4 할 일: 사용자가 옮겨 오면 다음 할 일을 번호로 물음(2026-12-26 표정 10개·세계관 직업·사는 곳·결핍 끝. 아직 없는 것: Room1009, 유진 말고 다른 인물과의 관계)

## 진행 중인 일 (일감마다 최신 것 하나)

### 화성 게임 두 개 (2026-12-28, 0.699로 배포)

- **Red Sand**(예전 이름 붉은 모래, 2026-12-28 사용자가 바꿈. 첫 창에 BETA 표시) `mars/index.html`(1인칭 화성 생존, 세션 RedSand1 → RedSand2 → RedSand3 → RedSand4). 영화 '마션'의 설정만 바탕으로 하고 이름·인물·줄거리는 쓰지 않음(사용자 결정). 시험은 `window.G`(S·P·endSol·start)
- 사용자 결정(2026-12-28 "1"): 진짜처럼 보이게 하는 기법 8가지를 넣는다 — 절차적 노이즈, 노멀 맵, 거칠기, 주변 그늘, 하늘, 부드러운 그림자, 입자, 색 보정. 평면 반사·속 비침·잔상·빛줄기 4가지는 넣지 않는다
- 남은 일: 첫 화면 메뉴에 넣기(아직 묻지 않음), 실제 휴대폰 속도 재기, 20솔을 사람이 끝까지 해 보기
- 그림 고칠 때: 하늘·안개 색은 `SKYF`와 `SKY` 표, 땅 색은 `ground()`, 재질은 `mat()`. 느리면 `pace()`가 화면 촘촘함을 낮추니 시안은 `?q=fix`로 찍는다
- 사용자 결정(2026-12-28 "5" 전부): 바위 충돌, 사건 5가지(`EV`·`pickEv`), 자동 난이도(`hard`), 헬멧 소리·숨소리(`hear`), 흔들림(`hit`), 기록 5장(`LG`), 결말 7개(`END`, localStorage `redsand_end`), 할 일 안내(`goal`), 거리별 단순화(`lod`)를 넣음(0.701로 배포). 시험은 `window.G`의 IT·run·finish·pickEv
- 사용자 결정(2026-12-28): 기지 안은 A "다섯 사람이 살던 집"(침대 다섯 중 하나만 펴짐, 컵·옷걸이 다섯, 우주복 한 벌). 버린 시안 B 온실·C 은박·D 창은 커밋 b389519의 tools/mars/. 안 움직이는 가구는 `weld()`가 한 덩어리로 합친다
- 게임만의 주소 https://redsand.recordish.com (사용자 결정 2026-12-28 "1"): Cloudflare Worker `redsand-site`(코드 `tools/redsand_site/worker.js`)가 cityarcade21.com/mars/ 를 그대로 비춘다. main에 배포하면 1분쯤 뒤 여기도 바뀐다. 게임이 새 파일을 쓰면 `MAP`에 적고 Worker를 다시 올린다(Cloudflare 커넥터 execute). `redsand.github.io`는 남이 쓰는 아이디라 안 됨
- 저장: 행동이 끝날 때마다 `keep()`(이 기기에 바로, 로그인했으면 4초 묶어 서버에도), 하루 끝·화면을 떠날 때 `save()`(서버에 바로). 행동 단추 그림은 `AI`(단추 글자 → 그림)라 새 행동 글자를 만들면 `AI`에도 넣는다. 전체화면 되돌리기는 `wantFS`
- 게임 코드에 전역 함수 이름 `open`·`close`를 쓰지 않는다(구글 단추의 새 창 열기를 가로채 화면이 잠긴다. 창은 `mOpen`·`mClose`). 진짜 구글 단추 재현은 실제 주소에서 단추 틀을 눌러 본다
- 구글 로그인(사용자 "구글로그인넣어줘"): 추천안대로 진행 저장, 붉은 모래에만, 로그인은 선택. 저장 서버 `redsand-save`(코드 `tools/redsand_save/worker.js`, KV `redsand-save`)는 Cloudflare에 올라가 있음. 게임 코드는 `gInit`·`merge`·`push`, 시험은 `node tools/redsand_save/test.js`(가짜 구글). 클라이언트 ID는 만들어 `mars/index.html`의 `GID`와 Worker `redsand-save`의 `CLIENT_ID`에 넣음(이 Worker를 다시 올릴 때 `SECRET`은 keep_bindings로 지킨다. 바뀌면 저장한 기록을 못 찾는다). 방침 페이지는 `mars/privacy.html`(새 주소에서는 /privacy). **남은 일**: ① 배포 확인: 커밋 c1f4b5b를 시티배포7에 요청해 둠(사용자 "배포해"). `redsand-site` Worker는 /privacy를 넣어 이미 다시 올림. 두 주소에서 Red Sand·BETA·로그인 단추·방침 페이지를 직접 열어 본다 ② 집 컴퓨터 세션 "Google 로그인 계속"이 구글 콘솔에 방침 주소를 넣고 앱 게시(그 전에는 테스트 사용자만 로그인됨) ③ 실제 로그인 확인. ID는 구글 계정 웹 화면에서만 만들 수 있고, 승인된 자바스크립트 원본은 `https://redsand.recordish.com`과 `https://cityarcade21.com`. `GID`가 비어 있으면 게임에 아무것도 안 보인다
- 첫 화면(사용자 결정 2026-12-28 "푸른 해넘이로"): `#mStart` 전체 그림 + 오른쪽 위 톱니바퀴(첫 화면 `#gear`, 게임 중 `#gear2`) → 설정 창 `#mSet`(구글 로그인, 로그아웃, 버전명 `VER`). 시작·이어하기·다시 시작을 누르면 `full()`이 전체화면을 연다(아이폰 사파리는 지원 안 해 그냥 시작). 배경 `mars/title_tall.webp`·`title_wide.webp`는 `tools/mars/title_mock.html`(시안 A~D)과 `title_bg.js`로 만든다. **배포할 때** `tools/redsand_site/worker.js`에 그림 두 장을 더해 놓았으니 Worker `redsand-site`도 다시 올렸다(0.707)
- **RedSand5(2026-12-29)**: 사용자가 세션 "레드샌드 게임 같이 시청"(session_01CejgdC4QDvejWt12XgHSGZ, 음성 통화)에서 말한 8가지를 모두 끝내 배포함(버전은 CHANGELOG 맨 아래, 설정 창 버전명은 `VER`). 직접 배포(main에 푸시)는 사용자가 그 통화에서 시킨 일이다.
  - 언어(사용자 결정): 기본 영어, 기기 언어가 한국어·일본어·스페인어면 그 언어, 설정에서 고르기(localStorage `redsand_lang`, 비면 기기 언어). 코드 안의 글은 한국어 그대로 두고 화면에 내보낼 때 `tr()`가 사전 `TR`(열 차례 영어·일본어·스페인어, 숫자는 `#`)로 옮긴다. **새 글을 만들면 `TR`에도 넣고** `node tools/mars/check/tr.js`가 "모두 통과"여야 한다(옮기지 못한 글 `G.MISS`, 행동 단추 글 너비, 언어 창, 설정 전체 화면을 본다). 화면에 박힌 글은 `PT` 표와 `paint()`. 게임 로직은 한국어 글자에 기대는 곳이 있으니(`finish`의 `why[0]==='산'`, `AI`의 열쇠) 글을 영어로 바꿔 쓰지 않는다
  - 언어 고르는 단추는 레코디시와 똑같이(사용자 결정): 공개 저장소 recordish/recordish.github.io의 `src/components/LanguageSelect.jsx`·`src/index.css` "화면 언어 고르기"를 옮긴 것(`.language-select`, `lOpen`, 국기 `FLAG`는 index.html 안에 넣음). 레코디시는 고르면 새로 불러오지만 여기서는 게임이 끊기지 않게 바로 바꾼다(`setLang`)
  - 설정은 화면 전체(`#mSet`, 사용자 결정), 닫기는 오른쪽 위·Esc. 맨 아래 줄은 `VER`+" · Studio Safehouse"(한국어는 "스튜디오 세이프하우스"). 새 버전 확인 코드가 `const VER='...'`를 비교하므로 스튜디오 이름은 `VER`에 넣지 않는다
  - 크기(사용자 "너무 크게 하면 안 되지. 좀 작으면서도 잘 알아볼 수 있게"): 행동 단추·계기 줄·임무판을 줄임. 지금 값은 mars/index.html의 `#act`·`#gs>div`·`#goal`
  - 조이스틱(사용자 "조이스틱 범위를 좀 좁게"): 터치도 보이는 동그라미와 그 둘레만 잡힌다(pointerdown의 `onJ`). 나머지 화면은 전부 둘러보기
  - 감자 사라짐(사용자 "감자가 왜 또 없어졌어?"): 실제 주소에서 재현된 원인은 저장이 있는데도 큰 "시작하기"를 누르면 묻지 않고 새 게임이 되어 기록을 덮는 것. 그래서 저장이 있으면 "이어하기"가 큰 첫 단추, "새로 시작"은 작은 단추에 두 번 눌러야 한다(`menu`, `#go.has`, `newT`). 이 모양은 RedSand5가 고른 것(사용자가 고른 것 아님). 남은 가능성: redsand.recordish.com과 cityarcade21.com/mars는 저장이 따로(로그인해야 합쳐짐), 첫 로그인 때 더 많은 날을 버틴 서버 기록이 이 기기 기록을 덮음(`merge`)
  - 아직 안 한 것: `mars/privacy.html`은 한국어뿐(물어본 적 없음). 진짜 구글 계정 로그인은 못 해 봄
  - **배포 전 꼭 돌릴 것**(RedSand4가 가짜 구글 단추로만 시험하고 올려 고장을 세 번 냄): `node tools/redsand_save/test.js`, `tools/mars/check/`의 tr.js(언어·설정 화면), lg.js(구글 단추가 window.open을 부르는 흉내), g2.js(게임 중 설정), n5.js(감자 저장·전체화면 되돌리기·화면 찍기), 배포 뒤에는 rg.js(실제 주소에서 진짜 구글 단추 틀을 눌러 로그인 창을 띄웠다 닫고 톱니·조이스틱 확인, `U=주소`)와 lv.js. 화면을 멈춰 놓지 않고(RAF를 막지 않고) 터치·마우스 둘 다 본다. 진짜 계정 로그인은 못 해 봄
  - 직접 배포 방법: 최신 main 합침 → 루트 `index.html`의 `const VERSION` 0.001 올림 → `mars/index.html`의 `VER` 올림 → CHANGELOG 한 줄 → 작업 브랜치와 `HEAD:main` 푸시 → 2~3분 뒤 두 주소 확인. Cloudflare 커넥터는 부를 때마다 사용자에게 승인 창이 떠서 멈추니(사용자가 매우 싫어함) 꼭 필요할 때만 쓴다. `redsand-site` Worker는 새 파일을 쓸 때만 다시 올린다(국기 SVG는 index.html 안에 넣으면 안 올려도 됨)
  - 사용자 대할 때: 시키지 않은 확인·설명으로 끊지 않기, 할 수 있는 일 떠넘기지 않기, 대충 하지 않기. 사용자 휴대폰은 아이폰이 아니다
- **화성 생존 일지** `marsian/index.html`(글 게임)는 세션 마셔너리1이 맡음. 시험은 `window.G`(S·C·dawn·night)

자세한 값·시험 방법은 괄호 안 제목을 보관 문서에서 찾아 읽는다.

### 카지노 — 카지노19, 브랜치 `claude/sweet-shannon-x2s4oj` (보관: "카지노18 → 카지노19", "카지노17 → 카지노18", "카지노16 → 카지노17")
- 최근 한 일은 CHANGELOG 2026-12-26~27 카지노 줄들. 마지막 배포 0.690(카지노19가 "직접배포"로 올림). 브랜치는 main과 같음
- 사용자 결정(바꾸지 않기):
  - 배역 고정: 블랙잭 딜러 미도리 · 바카라 딜러 오크 · VIP 블랙잭 딜러 유진(`FIXED`), 세리나·베스·메이·미진은 손님으로만(`GUEST_ONLY`). `docs/CASTING.md`
  - 휴대폰 3인칭 블랙잭·바카라 카메라는 "예전과 시안 A의 중간"(값은 casino/index.html `BJC`)
  - 휴대폰 3인칭 블랙잭(3인칭만, 1인칭은 그대로): 양옆 손님 카드는 의자 아래 높이(시안 C, `GCY`), 딜러 카드·점수는 가운데 딜러 머리 위(`body:not(.fp) #table #dLbl·#dHand`)
  - 케이는 사람(딜러·손님·바텐더·VIP) 몸에 막힘(moveKay의 `PBODY`). 예전 "딜러 몸은 그냥 지나감"은 이 결정으로 바뀜
  - 입장 화면 문 앞 미도리: 빨간 의자에 앉아 하트 A 카드를 두 팔 엇갈려 껴안음, 잔잔한 미소, 팔 얇게(84%), 카드는 80% 크기에 가슴 윗부분이 보이는 높이, 뒤 인물(세리나·잭·베스·픽시)은 뺌. 정지 그림 `casino/door_midori.webp`, 자리는 `#ttl .mid`
  - 입장 화면 배경은 아무것도 없는 짙은 파란 방 모서리(카지노19 시안 C, 네온 밤거리에서 바뀜)
  - 예전 것 그대로: 대기 중 딜러 춤(어깨 털기 반·뒤돌아 골반춤 반), 딜러는 1인칭에서만 앉음, 딜러 대사는 머리 위 흰 글씨, 음성 절반, 케이 바니걸 뺌, 테이블에서 사람 1.2배, 미도리 몸·피부 그대로
- 문 앞 미도리 그림을 다시 만들 때: 카지노 페이지에서 딜러 미도리(tables[0].g.dealer)를 따로 만든 장면에 옮겨 투명 배경으로 찍음. 팔은 손 닿을 자리를 정해 r·f·e·t 값을 거꾸로 찾고(카드 면을 지나면 벌점), 다리는 thigh·calf 뼈를 돌려 앉힘, 카드는 3D 판. 카지노18 스크래치는 사라지므로 값만 적음: 팔 l{r:-15,f:46,e:95,t:-12} r{r:-2,f:72,e:65,t:-12}(kay.js 142줄 서 있는 팔 값 자리에 임시로 넣음), 다리 th -85·sp -5·cf 85·ft -12, 카드 가운데 y 1.165·z 0.24·높이 0.288·가로 높이/1.4·기울기 8도, 표정 mouth-corner-puller .9·eye-slit .15·눈썹 안 .5 밖 .4
- 배경음악: casino/sound.js는 페이블 담당이라 고치지 않는다
- 답 못 받은 질문(다시 묻지 말고 사용자가 말하면 한다): 손님·바텐더·케이도 말할 때 입을 움직일지 / 케이 대사도 흰 글씨로 할지 / 세리나가 손님일 때도 무표정으로 할지 / 3인칭 안내 글씨를 앉은 딜러 머리 위로 옮길지 / 딜러가 일어서고 앉을 때 발이 튀는 것을 고칠지 / 블랙잭 테이블에서 일부 인물이 옷 없이 나오는 것
- 알려진 것: 걸어 다니는 손님이 케이에게 와서 겹치는 것은 막지 않음(케이가 빠져나올 수는 있음). 3인칭 바카라 카메라는 블랙잭과 같은 값을 쓰는데 바뀐 뒤 화면은 따로 찍어 보지 않음

### 미진 — 미진6(미진5의 브랜치 `claude/funny-cray-4y0w2f`에서 이어받음). 앞 세션: 미진4 `claude/mijin-1`(0.677까지 main에 들어감), 미진5 (보관: "미진2 → 미진4", "미진3", "미진2")
- **몸 172cm 슬렌더로 바꿈(미진6, 2026-12-27)**: 31.2-22.1-21.1-34.1인치, 크롭티·요가팬츠·레이스 속옷을 새 몸으로 옮김. **배포 요청 안 함.** 값·만드는 법·안 한 확인은 mijin/README.md 맨 아래 '미진6' 줄들
- **레이스 속옷(미진5, 2026-12-26)**: 메이 레이스 속옷을 미진 몸에 옮김(`chars/mijin/outfits/lace.json`, 색 = 흰색·라이트핑크 `chars/mijin/lace_top_<색>.png`·`lace_bot_lightpink.png`). **게임에는 아직 안 넣음, 배포 요청 안 함.** 서 있는 자세만 확인(춤·앉기 자세는 안 봄). 다시 만들기 `bash tools/mijin_lace_fit.sh`, 사진 `node tools/characters/makehuman/mijin/lace_shot.js <스크래치> white|lightpink`(머리말). 자세한 값·고친 흠은 mijin/README.md 맨 아래 '미진5' 줄들
  - 답 못 받은 질문(미진5): 춤·앉기 자세에서 옷 깨짐 확인 / 게임에 넣기(댄스·카지노 중 어디) / 색 더 만들기(블랙·레드 등) / 라이트핑크 색감 조정
  - 답 못 받은 질문(미진4): Room1009에 미진 넣기 / 다른 인물과의 관계 후보 고르기 / 카지노 미진 입 모양 사진 확인
- **카지노의 미진은 당분간 옷 없이**(사용자 결정, 바꾸지 않기, 0.667). 댄스의 옷(크롭티·요가팬츠)은 그대로
- 아직 없는 것: 표정 목록, Room1009. 세계관(직업·사는 곳·자매 관계)은 이 브랜치 커밋 d1722344·27d96fce에 있고 main에는 아직 없음. 만드는 법은 `tools/characters/makehuman/mijin/README.md`
- 유진 파일(chars/eugene, tools/…/eugene)은 리아 세션 것이라 고치지 않는다

### 유진 — 유진9, 브랜치 `claude/friendly-pascal-1z1eid` (자세한 값: `tools/characters/makehuman/eugene/README.md` 맨 아래 "CHICAGO 맨투맨 시안")
- 지금 모습(얼굴 43번·일자 단발·두 손 모음)은 0.665, 카지노는 손님으로만(초록 CHICAGO 맨투맨), 배포 버전은 CHANGELOG 맨 아래
- 하던 일: 초록 CHICAGO 맨투맨 옷 시안(게임에는 아직 안 넣음). 사용자 마지막 결정 = 짧게, 허리에서 밴딩, 하체는 드러나게. 짧은 시안은 아직 못 보냄
- 답 못 받은 질문: 표정 14개를 새 얼굴로 다시 볼지, 댄스에 유진을 다시 넣을지, Room1009 무작위 등장, 다른 인물과의 관계

### 어려운 일 — 페이블39 (보관: "페이블37 → 페이블38", "페이블37", "페이블36 인수인계")
- 받는 곳은 CLAUDE.md에 적힌 세션. 브랜치 `claude/dance-poke-fable36`
- 카지노 배경음악 건은 끝남(0.647, CHANGELOG "페이블38")
- 댄스 승무원 치마 앞 밑단: 사용자가 기울기를 알고 올림. 실제 주소 확인 남음

### 의상 점검 — 의상점검2, 브랜치 `claude/hopeful-gauss-yalt2i` (보관: "의상 점검 및 수정")
- 남은 흠 ④~⑨(스타킹 윗단·얼룩, 케이 목폴라 청바지 살 점, 케이 mh1239 허리단·kal 머리 위 검은 줄, 캐미솔 작은 흠, mh3440 등판 시안, 안 본 옷 점검). 일부는 페이블36·37이 고쳤으니 CHANGELOG와 화면으로 먼저 확인

### Room1009 — 룸1009호20, 브랜치 `claude/sweet-rubin-ejh84p` (보관: "룸1009호20", "룸1009호19", "룸1009호15")
- 케이·미도리·메이는 옷을 입고 나오고 셋 다 8%는 맨몸(사용자 결정). 세리나는 출연하지 않음. 재킷 벌리기는 삭제(사용자 결정)
- 답 못 받은 질문: 케이 바지 옷 4벌 영상 확인 / 메이 옷 같은 작업 / 둘 다
- 휴대폰 푸시 알림(브랜치 `claude/room1009-push`): 버튼 배포됨(0.623), Worker 주소도 `PUSH_URL`에 들어 있음. 보관 문서의 "Worker 올리기가 남음"은 지난 일(보관: "Room1009 휴대폰 푸시 알림")

### 댄스 — 댄스게임작업3 (보관: "댄스게임작업2 → 댄스게임작업3")
- 흔들림 값은 dance/index.html `danceJig`·`JG`, 점검은 `ALL=1 node tools/dance_jig_check.js`
- 답 못 받은 질문: 흔들림을 영상으로 볼지·배포할지, 미도리 목 길이가 괜찮은지

## 남은 할 일 (사용자가 아직 고르지 않은 것)

- 배고픔(HUNGRY) 시스템: 사용자가 "나중에"로 미룸(2026-12-04)
- 서울: 실제 휴대폰 확인, 간판 1.5배, 남은 명소 모양, 먼 건물 손보기(`docs/cities/seoul.md` 맨 끝)
- 잠실: `docs/cities/jamsil.md` 맨 끝
- 엔진 하나로 합치기: `docs/ENGINE_PLAN.md`(사용자가 고르면 진행)
- 실제 휴대폰에서의 운전 속도와 터치 조작감 확인, 달리기 다리 움직임 확인
- 나머지(골프, 도시 구조, 릴스 끝 문구 등)는 보관 문서 "남은 할 일"

## 보관 문서에서 찾기

- 엔진 `X.walkIn`(걸어 들어가는 가게) 쓰는 법: "어려운 일 14: X.walkIn"
- 행인 모습: "행인 디자인 개선", "어려운 일 13" / 도시 PO·엔진 결정: "PO15 → PO16" 등 PO 줄들
- 맨해튼·잠실 / 새 인물(미도리·메이·올드킹(옛 이름 오딘)·오크·공주·네이비스·세리나) / 표정·입 벌림·단체사진 / 비키니·의상공유·자산(MakeHuman 자료실) / 몸표준화·가슴 스킬: 그 낱말로 제목을 찾는다

## 주제별 문서 (필요할 때만 읽기)

- `docs/decisions.md`: 사용자와 정한 것(바꾸지 말 것). 세계관·Kay·시작 화면·도시 고르기·버튼·소리·새 차 등. 화면이나 규칙을 바꾸기 전에 해당 줄을 찾아 본다(`grep -n 키워드 docs/decisions.md`)
- `docs/game.md`: 게임 기능 상세(맨해튼 도시, 차, 행인, 특수 차량, 미션, 조작, 날씨, 네비)
- `docs/engine.md`: 자연 코스 공통 엔진 기능(city.js 키, style 키, CX.env). 계획은 `docs/NATURE_PLAN.md`, `docs/ENGINE_PLAN.md`
- `docs/cities/<도시>.md`: 도시별 작업 상태. paris, seoul, patagonia(파타고니아, 게임 안 이름 Patagonia, 실제 마을 엘 찰텐. 2026-12-04 이름 바꿈), vik(비크), valley(모뉴먼트 밸리, 게임 안 이름 Valley Road. "Monument Valley"는 같은 이름 모바일 게임의 미국 상표라 화면에 쓰지 않음), lofoten(+`docs/LOFOTEN.md`), bangkok(방콕 수쿰윗, BETA), kathmandu(카트만두 옛 시가지, 2026-12-04 시작, 2026-12-05부터 BETA), jamsil(잠실 석촌호수, 2026-12-05 시작·BETA 공개), lille(릴 대학가 빌뇌브다스크, 2026-12-09 시작·BETA 공개). 맨해튼은 `docs/game.md`
- `docs/CODEMAP.md`: index.html 구역 목차와 찾는 법
- `docs/KAY_LINES.md`: Kay 대사 목록과 규칙
- `docs/CASTING.md`: 게임 캐스팅 — 본게임·댄스·Room1009·카지노에 누가 어떤 역할로 나오는지. 인물을 넣고 빼거나 고칠 때 먼저 읽기(2026-12-20)
- `docs/WORLD.md`: 세계관 파일 하나(세계관 한 줄·악당 더 핸드·인물 9명의 나이·국적·결핍·사는 곳·취향·관계 상성·무기·러브라인). 대사·장면·이야기를 쓸 때 참고(2026-12-13 사용자 정리)
- `docs/tools.md`: tools 폴더 스크립트 주의 사항
- `docs/STATS.md`: 플레이어 데이터(처음 시작할 때 닉네임 필수·국가·연령대 선택, 플레이 기록)를 구글 시트에 쌓고 관리자 페이지(/admin/)에서 본다. `stats-config.js`, `admin/`, `tools/stats/Code.gs`. 많아지면 파이어베이스로 옮김(2026-12-03~04 사용자 승인)
- `docs/room1009.md`: Room1009(/room1009/, 1009호 문을 노크하면 K가 나와서 한마디·욕·들어오라·"어때?"(한 바퀴 돌기) 하거나 없는 척하는 작은 게임. 3D Kay, 옷 6벌이 노크마다 바뀜, 영어 자막·Bella 음성). 남은 일은 그 문서 맨 아래
- `docs/casino.md`: 카지노(/casino/, 블랙잭. 3D로 걸어 다님, 돈은 시티 아케이드와 따로, 2026-12-04)
- `docs/HANDOFF_ARCHIVE.md`: 2026-12-26까지의 인수인계 전체(찾는 법은 위 "이 문서 쓰는 법")
- `docs/CHANGELOG.md`: 개선 기록. 읽지 말고 맨 아래에 한 줄만 이어 적는다

## 파일 구성

- `index.html`: 엔진 전체(화면, 도시 생성, 차량, 인물, 미션). 통째로 읽지 말고 `docs/CODEMAP.md`대로 구역만 읽는다
- `cities/<id>/city.js`: 도시 설정(이름, 시간대, 목표 금액, 저장 키, 소개, style·features). 엔진은 `window.CITY`를 읽는다
- `cities/<id>/extras.js`: 도시 전용 코드(랜드마크 등)
- `cities/<id>/map.js`, `terrain.js`, `tiles/`: 지도 데이터(매우 큼, 읽기 금지). 도구로만 만든다(`tools/city/README.md`, `tools/nature/`)
- 도시 목록: index.html `<!--CITY-LOAD-->` 안 `ALL` 한 곳
- `lib/`: three.js r128, GLTFLoader / `sfx/`: 소리(Kay 목소리 `sfx/kay/`) / `img/cities/`: 도시 카드 사진 / `tools/`: 도구와 시험 스크립트 / `docs/mockups/`: 시안

## 확인 방법

- 배포 후에는 실제 주소를 직접 열어 확인한다. `tools/tests/live4.js`가 그 예다(버전 표기, 화면에 남은 한글, 벽에 부딪칠 때의 속도, 오류를 본다)
- 모든 도시 한 번에: `node tools/tests/cities_smoke.js [주소]`(기본 로컬 http://127.0.0.1:8802/, 저장소 맨 위에서 `python3 -m http.server 8802 --bind 127.0.0.1`). 도시 목록을 index.html에서 읽어 도시마다 오류·404·출발 뒤 차가 움직이는지·거리 이름을 보고, 하나라도 틀리면 FAIL(2026-12-03 Dev 세션). 배포 전후에 돌린다
- 새 도시 추가: `tools/city/README.md`(OSM 공통 도구 `fetch_osm.sh`·`build_osm_city.py` → `cities/<id>/map.js`·`tiles/`, 시작용 city.js). 도시 목록은 index.html `<!--CITY-LOAD-->` 안 `ALL` 한 곳(이것이 `window.CITY_LIST`가 되고 extras.js를 읽을지도 `extras:1`로 정함). 저장 칸은 도시마다 city.js `bestKey`·`resumeKey`(맨해튼 기본값 solmare-best·md-resume, 파리 paris-best·pd-resume, 서울 seoul-best·sd-resume)
- 작업 환경의 네트워크는 전부 허용 상태다. 막히면 환경 설정의 허용 목록을 본다
- 저장소에 올리는 명령이 자동 안전 검사에 막힌 적이 있다. 사용자에게 번호 선택지로 승인을 받은 뒤 올리면 통과했다

## 라이선스

- three.js: MIT License (`lib/THREE-LICENSE`)
- 지도: NYC Open Data(뉴욕시 공개 데이터). 시작 화면에 출처 표시가 있다

