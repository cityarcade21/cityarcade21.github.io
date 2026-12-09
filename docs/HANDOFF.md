# 인수인계 문서 (시티 아케이드)

새 대화에서 먼저 읽는 문서입니다. 작업 규칙은 `CLAUDE.md`에 있습니다.
2026-12-04에 사용량을 줄이려고 짧게 나눴습니다. **이 문서만 읽고 시작하고, 아래 "주제별 문서"는 그 주제를 고칠 때만 읽습니다.**

## 어려운 일 11 → 12 인수인계 (2026-12-09)

- 어려운 일을 받는 세션: "어려운 일 12 (Fable)"(session_01CejgdCsMzCtHkxAGACb5V7). 11(session_01CejgdBW53UjZoZ2Sq6yqdT)은 사용자가 "어려운 일 12로"라고 해서 멈춤
- 11이 끝낸 것 두 가지는 바로 아래 구역 맨 위 두 줄(보도 턱, K 하이힐 옷). 보도 턱은 커밋 c645ba9로 배포 세션에 배포 요청을 보냄(반영 확인 안 함: `git fetch origin main` 후 CHANGELOG나 실제 주소로 확인)
- 사용자가 아직 고르지 않은 것(고르지 않으면 하지 않음): ① 자연 코스 6곳(비크·로포텐·파타고니아·밸리·피지·카트만두)의 보도 턱: 지금처럼 끔 / 카트만두만 켬 / 6곳 모두 켬(켠 모습은 확인 안 함, city.js features.curb:true) ② K 하이힐 옷 결과(브랜치 ccr-5f71f659-525y55 @ c7efe47)를 K 의상 16(session_01CejgdAvH3Ge3bhMs2Rp1QB)에 알리기: 11이 보낸 send_message는 권한 검사에서 거부됨. 사용자가 허락하면 다시 보내거나, K 의상 16이 git fetch로 확인하거나, 사용자가 직접 알림
- 보도 턱에서 사용자에게 알린 승인과 다른 점: 보도 전체를 올리지 않고 테두리 뒤 1.2m를 비스듬히 이음, 돌색을 #d8d2c4 → #cfc8b8로 조금 낮춤(낮 햇빛에 흰색으로 보여서). 사용자 반응은 아직 없음

## 서버번 → 콜로라도 픽업 인수인계 (2026-12-09)

- 브랜치 `claude/range-rover`. 큰 검정 SUV(TYPES.suburban)를 FBI 차 닮게 다시 그려 게임에 넣음(커밋 8322877, 배포 세션에 요청함). **실제 주소 확인이 남음**: 오류 없이 출발하고, 길 차 중 큰 검정 SUV에 빨강·파랑 경광등이 깜박이는지. 결정은 `docs/decisions.md` "큰 검정 SUV" 줄
- (콜로라도 세션이 한 일) 픽업을 쉐보레 콜로라도(이전 세대 2015~2022) 닮게 바꿈: 사용자가 시안 1에서 연식 이전·후보 3·지금 픽업 바꾸기를 고르고, "보닛 많이 짧게·프레임(창 테두리) 두껍게" → 시안 2 후보 2(중간)를 고름. index.html에 coParts·coWheel, TYPES.pickup에 co·fr(win()이 T.fr만큼 유리를 줄임). 신형(g:'n')·오프로드(zr) 갈래도 coParts 안에 남겨 둠(지금은 안 씀). 시험 도구 tools/tests/newcars/pk_shot.js·pk_patch.js·pk_types.txt·co_sheet1·2.js. 스모크 12도시 통과, 배포 세션에 요청함. 실제 주소 확인 남음(길 픽업이 4도어 콜로라도로 보이는지)
- 사용자가 좋아한 방식: 실제 사진을 구해 **왼쪽 실제 · 오른쪽 그린 것**으로 줄마다 나란히, 같은 각도로. 후보 3가지를 한 장에. 게임 색과 모양 비교용 흰색 둘 다
- 실제 사진 구하기: 위키미디어 API는 요청 제한에 걸림. 영어 위키백과 문서 HTML(`en.wikipedia.org/wiki/Chevrolet_Colorado`)에서 `thumb.wikimedia.org/...` 주소를 grep하고 `…/960px-파일이름`으로 받는다. 저작자·라이선스는 commons 파일 쪽에서 확인해 `docs/mockups/<차>_ref/CREDIT.txt`에 적는다
- 도구(`tools/tests/newcars/`): `sub_shot.js <폴더> [주소] [배율] [종류들]`가 index.html에 `sub_patch.js`(바꿈 쌍)와 `sub_types.txt`(시안 종류)를 끼워 차만 찍는다(색 `SUB_COLOR=eeeeec`, 보기 pf·pf2·pr·side·front·rear). 지금 게임 모습만 찍으려면 두 파일을 비우고 찍는다. 한 장으로 묶기는 `sub_sheet2.js`~`sub_sheet6.js`가 예. 픽업용으로 복사해 쓰면 됨(서버 8802, 끝나면 끔)
- 차 전용 부품을 넣는 틀: TYPES에 전용 키(`rr`, `sb`)를 두고 carGeo에서 `rrParts`/`sbParts`를 부름, 휠은 `makeAxle`의 인자, 깜박이는 등은 `parts.flash`(updateSpecials에서 번갈아 켬). 상표 글자·로고는 그리지 않는다

## 어려운 일 10 → 11 인수인계 (2026-12-08)

- (어려운 일 11이 한 일) 보도 턱·돌 테두리·둥근 모서리: index.html '연석' 블록을 새로 씀(사용자 승인 2안, docs/decisions.md 맨 아래). 차도 끝에 15cm 턱 + 폭 30cm 돌색(0xcfc8b8) 윗면, 교차로 모서리 반지름 3m(깎인 자리는 차도로 칠함), 그림만 바뀜. 엔진이 높이 0 전제라 보도 전체는 올리지 않고 테두리 뒤 1.2m를 비스듬히 내려 예전 높이에 이음(건물·사람·소품 높이는 그대로). 다른 길 위에 걸치는 조각·폭 1.5m 안 되는 분리대는 뺌. 켜진 도시: 맨해튼·파리·서울·잠실·방콕·호놀룰루(FEAT.curb 기본값 = 오프로드·지형 없는 도시). 꺼진 도시: 비크·로포텐·파타고니아·밸리·피지·카트만두(자연 길·지형이라 뺌. 켜려면 city.js features.curb:true, 사용자에게 물어야 함). 시험: `node tools/tests/curb_shot.js <접두어> <도시들>`(Q='&wide=1' 넓은 길, Q='&nofeat=curb' 끄기), 사진 docs/mockups/curb_cities.jpg. 스모크 12도시 통과, 서울 불러오기 +0.4초. 안 한 것: 실제 휴대폰 확인, 턱 바로 옆(1.2m 안)을 걷는 사람 발이 경사에 최대 15cm 묻히는 것 올려 주기, 비·눈 때 턱 색 바꾸기
- (어려운 일 11이 한 일) 운전게임 K 하이힐 옷: 브랜치 `ccr-5f71f659-525y55` @ c7efe47에 올림(배포 전, 사용자 승인 전). 내용·남은 흠은 그 브랜치 docs/CHANGELOG.md 맨 아래 줄, 시안 docs/mockups/kay_heels_game_kal.jpg·kay_heels_game_bunny.jpg. K 의상 16에 보내는 메시지는 권한 검사에서 거부되어 못 보냄(K 의상 16이 git fetch로 확인하거나 사용자가 알려 줘야 함)

- 잭 어깨·팔(브랜치 `claude/po2-passenger-mission`, 배포 전, 사용자 확인 중). 한 일: ① 캐릭터 고르기 카드(`chars/idle.js`)에도 아래팔 18도 안쪽 접기(fz) ② 셔츠만 좌우 맞춤(화면 오른쪽 팔 = 잭의 왼쪽을 거울로 뒤집음, 벨트·바지는 그대로) ③ 케이 어깨의 뼈 묶임을 잭 셔츠 어깨에 옮김(사용자 "케이어깨 참조") ④ 어깨 끝만 살짝 다듬기(사용자 선택 "후보 2의 절반": 4번·반경 .35~.8). 다시 만드는 순서: `python3 tools/characters/jack_mirror.py l` → `python3 tools/characters/jack_shoulder.py` → `python3 tools/characters/jack_shoulder_morph.py -9 -8 4 0.35 0.8 1` → `python3 tools/characters/jack_pants_loops.py chars/jack/jack_game.json`(2026-12-09 바지 가로 줄, 달리기 천막 고침). 원본은 `tools/characters/makehuman/jack/game/jack_game.json`(손대지 않음), 결과는 `chars/jack/jack_game.json`. 모서리 이동량(`suit.mph`)은 팔을 내린 만큼 섞음(index.html `kayShoulder`·`SHF`, idle.js `shw`)
- 잭 남은 것: 운전석에 앉은 잭 확인 안 함(kay_seat_shot.js는 케이 옷용). 가슴 사선 주름이 좌우에 생겨 게임 정면에서 V자로 보임(펴면 셔츠가 안으로 들어가 되돌림). 달릴 때 가랑이 천 늘어짐은 원래 모델부터 있던 것. 잭은 셔츠 속에 어깨·팔 몸이 없음(목·가슴 위와 손만). 손바닥이 앞을 향함·손가락 펴짐·걸을 때 손 모양은 사용자가 아직 고르지 않음. 배포 요청은 사용자가 고르면 보냄
- 받은 어려운 일(끝남, 위 줄 참고): "K 의상 16"(session_01CejgdAvH3Ge3bhMs2Rp1QB) 요청, 브랜치 `ccr-5f71f659-525y55` @ 048280c. 운전게임(index.html)의 걷는·운전석 K가 하이힐 옷을 입게 하기: casino/kay.js의 noBase(기본 운동화 빼기, 25줄)·heel {foot:40, lift:0.083}(g2 높이 올림 39줄, heelFeet로 발끝 세움 84·94·101줄)·하이힐 색 무작위(list.json heels, fit())를 index.html로 옮김. 그다음 승무원(kal_01~03)·가능하면 바니걸(bunny_01·02)을 운전게임에서 시험(list.json casinoOnly: true라 index.html 약 4091줄 `Ls.filter(o=>!o.casinoOnly)`에서 빠짐. casinoOnly 빼기는 사용자 승인 뒤). 확인: `node tools/tests/kay_seat_shot.js <접두어> kal_01,kal_02,bunny_01`(서버 8802) + 걷는 K(발끝·몸 높이, 운동화 안 겹침). 운전석에서 치마 밑단·무릎이 뚫리면 game_calf_back.py·game_lap_crease.py. 결과 사진은 K 의상 16에 send_message로 보내면 그 세션이 사용자에게 시안으로 보여 줌(요청 세션이 그렇게 부탁함). K 의상 16은 그동안 index.html을 건드리지 않음

- (K 의상 18, 2026-12-09) 게임 하이힐 모양을 다시 만들 때는 kal·bunny뿐 아니라 cocktail·longtee·offknit·turtleneck·officer.json에도 game_heels_pump.py를 돌릴 것(이 다섯 벌도 같은 펌프스를 신음)

## 지금 상태

- 실행 주소: https://cityarcade21.github.io/ (2026-12-03에 trimarrai/nightdrive에서 옮김. 저장소 cityarcade21/cityarcade21.github.io. 예전 주소 trimarrai.github.io/nightdrive/와 /nightdrive/paris/는 새 주소로 넘겨 준다. 넘겨 주는 페이지는 새 저장소를 만들지 않고 사용자의 기존 사이트 저장소 trimarrai/trimarrai.github.io의 nightdrive/ 폴더에 두었다(새 저장소는 비공개로만 만들 수 있어 무료 Pages가 안 되므로). 예전 주소에 저장된 돈은 넘어가지 않는다)
- 버전 표기: MANHATTAN · PROTOTYPE 0.170 (2026-12-05 기준. 숫자는 index.html의 `VERSION`, 앞의 도시 이름은 city.js의 `label`) (시작 화면 맨 아래 작은 글씨 `#ver`, 지도 출처 옆. 앞의 MANHATTAN은 지금 도시 이름)
- 배포는 "배포" 세션이 전담한다(2026-12-03, 사용자 요청. 처음엔 맨해튼 세션이었으나 바꿈. 여러 세션이 동시에 main에 올려 부딪치지 않게). 다른 세션은 작업 브랜치에 올리고 배포 세션에 넘긴다. 맨해튼 세션도 이제 main에 올리지 않는다. 다른 세션에서 배포 요청이 오면 사용자 승인 없이 배포한다(2026-12-03, 사용자 요청). 여러 요청이 겹치면 충돌 없게 합쳐서 올리고, 문제가 생길 때만 사용자에게 말한다. 저장소를 옮긴 뒤 새 배포 세션은 제목 "배포"인 세션이다(session_01CejgdBMB12DMDaFzW4JBMx). 작업 브랜치에 올린 뒤 그 세션에 브랜치 이름, 커밋 번호, 확인할 항목을 보낸다
- 공통 엔진(index.html 공통 기능)·구조 결정은 PO 세션이 맡는다(2026-12-07 사용자 결정, Dev아키텍트 역할을 PO가 겸함). 지금 PO 세션은 "PO3"(session_01CejgdEFZz4hoy44z8v4LTP, 2026-12-08 PO2에서 옮김). 도시 세션의 엔진 요청은 PO 세션에 보낸다. 어려운 일을 Fable 세션에 넘기는 기준(CLAUDE.md)은 그대로
- 버전 번호는 배포 세션만 붙인다(2026-12-03, 사용자 요청. 세션마다 따로 올리다 0.31이 겹친 일이 있었음). 다른 세션은 작업 브랜치에서 버전 표기(index.html의 `VERSION`과 시작 화면 eyebrow)를 바꾸지 않고, 개선 기록에도 번호 없이 적어 넘긴다. 배포 세션이 main에 올릴 때 다음 번호를 붙인다. 0.99 다음은 1.00이 아니라 0.100, 0.101…로 이어 간다(2026-12-04 사용자 선택)
- 배포 요청 전에 main을 먼저 합친다(2026-12-03, 사용자 요청. 이미 배포된 커밋을 다시 요청하는 일이 있었음). 요청 직전에 `git fetch origin main`으로 최신 main을 작업 브랜치에 합치고, 합친 커밋 번호를 보낸다. 배포 세션은 요청 커밋과 main의 차이가 버전 표기뿐이면 다시 배포하지 않고 "이미 배포됨"으로 답한다
- 배포 완료 알림 안 보냄(2026-12-07 사용자 요청, 사용량 아끼기): 배포 세션은 배포가 끝나도 요청한 세션에 완료 메시지를 보내지 않는다. 요청 세션은 완료 소식을 기다리지 말고, 필요하면 `git fetch origin main` 후 개선 기록(CHANGELOG)이나 실제 주소의 VERSION으로 직접 확인한다. 문제가 생겼을 때만 배포 세션이 사용자에게 말한다
- 배포 방식: GitHub Pages, `main` 브랜치의 `/(root)`. `main`에 올리면 1분쯤 뒤 사이트에 반영된다.
- 게임 글자는 모두 영어다. 예외: 서울 거리 간판(가게·층 간판·창문 글씨·세로 간판·네온·아파트 동 번호·회사 이름)과 미니맵 명소 이름은 한글(2026-12-04 사용자 승인), 길 위 초록 방향 표지판은 한글+영어 함께(2026-12-04 사용자 선택). 안내·미션 글("near ○○" 포함)은 서울도 영어. 방콕도 간판·미니맵 명소 이름에 태국 글자를 섞는다(2026-12-04 사용자 선택, `docs/cities/bangkok.md`). 이 문서, `README.md`, `CLAUDE.md`는 한글이다.

## 주제별 문서 (필요할 때만 읽기)

- `docs/decisions.md`: 사용자와 정한 것(바꾸지 말 것). 세계관·Kay·시작 화면·도시 고르기·버튼·소리·새 차 등. 화면이나 규칙을 바꾸기 전에 해당 줄을 찾아 본다(`grep -n 키워드 docs/decisions.md`)
- `docs/game.md`: 게임 기능 상세(맨해튼 도시, 차, 행인, 특수 차량, 미션, 조작, 날씨, 네비)
- `docs/engine.md`: 자연 코스 공통 엔진 기능(city.js 키, style 키, CX.env). 계획은 `docs/NATURE_PLAN.md`, `docs/ENGINE_PLAN.md`
- `docs/cities/<도시>.md`: 도시별 작업 상태. paris, seoul, patagonia(파타고니아, 게임 안 이름 Patagonia, 실제 마을 엘 찰텐. 2026-12-04 이름 바꿈), vik(비크), valley(모뉴먼트 밸리, 게임 안 이름 Valley Road. "Monument Valley"는 같은 이름 모바일 게임의 미국 상표라 화면에 쓰지 않음), lofoten(+`docs/LOFOTEN.md`), bangkok(방콕 수쿰윗, BETA), kathmandu(카트만두 옛 시가지, 2026-12-04 시작, 2026-12-05부터 BETA), jamsil(잠실 석촌호수, 2026-12-05 시작·BETA 공개). 맨해튼은 `docs/game.md`
- `docs/CODEMAP.md`: index.html 구역 목차와 찾는 법
- `docs/KAY_LINES.md`: Kay 대사 목록과 규칙
- `docs/tools.md`: tools 폴더 스크립트 주의 사항
- `docs/STATS.md`: 플레이어 데이터(처음 시작할 때 닉네임 필수·국가·연령대 선택, 플레이 기록)를 구글 시트에 쌓고 관리자 페이지(/admin/)에서 본다. `stats-config.js`, `admin/`, `tools/stats/Code.gs`. 많아지면 파이어베이스로 옮김(2026-12-03~04 사용자 승인)
- `docs/room1009.md`: Room1009(/room1009/, 1009호 문을 노크하면 K가 나와서 한마디·욕·들어오라·"어때?"(한 바퀴 돌기) 하거나 없는 척하는 작은 게임. 3D Kay, 옷 6벌이 노크마다 바뀜, 영어 자막·Bella 음성). 남은 일은 그 문서 맨 아래
- `docs/casino.md`: 카지노(/casino/, 블랙잭. 3D로 걸어 다님, 돈은 시티 아케이드와 따로, 2026-12-04)
- `docs/CHANGELOG.md`: 개선 기록. 읽지 말고 맨 아래에 한 줄만 이어 적는다

## 파일 구성

- `index.html`: 엔진 전체(화면, 도시 생성, 차량, 인물, 미션). 통째로 읽지 말고 `docs/CODEMAP.md`대로 구역만 읽는다
- `cities/<id>/city.js`: 도시 설정(이름, 시간대, 목표 금액, 저장 키, 소개, style·features). 엔진은 `window.CITY`를 읽는다
- `cities/<id>/extras.js`: 도시 전용 코드(랜드마크 등)
- `cities/<id>/map.js`, `terrain.js`, `tiles/`: 지도 데이터(매우 큼, 읽기 금지). 도구로만 만든다(`tools/city/README.md`, `tools/nature/`)
- 도시 목록: index.html `<!--CITY-LOAD-->` 안 `ALL` 한 곳
- `lib/`: three.js r128, GLTFLoader / `sfx/`: 소리(Kay 목소리 `sfx/kay/`) / `img/cities/`: 도시 카드 사진 / `tools/`: 도구와 시험 스크립트 / `docs/mockups/`: 시안

## 맨해튼5 → 맨해튼6 인수인계 (2026-12-09)

- 브랜치 `claude/cool-meitner-e3u47p`. 마지막 배포 요청 커밋 deb1da6(main 0.311 합침, city.js v=68, extras.js v=71). 이 안에 아직 실제 주소 확인 안 한 세 가지: ① 전광판 글꼴(시안 `docs/mockups/ny_tsq_font.png` 2안) ② 원 타임스스퀘어를 실제 103m 건물로 + 12m 화면 받침(시안 `ny_ots.png` 2안, 게임 화면 `ny_ots_ingame.jpg`) ③ 걷는 사람 130명 + 명소 5곳 둘레 몰림(city.js style.crowd)
- 확인 방법: `curl -s https://cityarcade21.github.io/cities/manhattan/city.js | grep -c crowdShare` 가 1이면 반영됨. 찍기(cam_shot 5번째 인자에 실제 주소): `at=-73.9855,40.7580` 밤(21) 광장 [-150,4,480]→[-140,25,628], 받침 [-118,3,585]→[-137,9,620], 위에서 [-125,25,570]→[-135,20,630]. cam_shot은 구글 글꼴을 막으므로 글꼴까지 보려면 cam_shot의 route 정규식에서 `fonts\.|`를 뺀 임시 사본을 쓴다(끝나면 지움)
- 0.304 타임스퀘어 개선(밤 바닥 빛·전광판·TKTS·소품)은 실제 주소 확인 끝
- 걷는 사람은 늘 내 차 반경 약 100m 안에만 생기고, crowd는 그 안에서 명소 쪽 길을 더 고르게 함. 둘레 길이 적은 곳(콜럼버스 서클)을 넣으면 한곳에 쏠림(128/130) → 뺌. 휴대폰 성능은 실제 기기로 확인 안 함
- 사용자에게 물었으나 답 없음(답 없으면 하지 않음): 1 배포 반영 확인 2 명소 앞에 멈춰 서서 구경·사진 찍는 무리(시안 먼저, 실제 사진 참조) 3 원 타임스스퀘어 1층 로비 불빛·입구 4 새 명소 5곳 아쉬운 점(플라자 뾰족 지붕, 탑 꼭대기 빛 띠, 원57 계단) 5 전부
- 새 규칙(CLAUDE.md 2026-12-09): 실제 장소는 실제 사진을 찾아 참조해 시안·모양을 만든다

## 맨해튼5 진행 (2026-12-09)

- 명소 5곳(53de37f)은 0.302로 실제 주소 반영 확인, 낮·밤 사진 `docs/mockups/ny_next5_live.jpg`
- 타임스퀘어 개선: 시안 `docs/mockups/ny_tsq_*.png`(5항목×3안), 사용자가 추천 조합(밤 바닥 2·전광판 3·TKTS 3·원 타임스스퀘어 3·소품 2) 고름 → 넣음. 게임 화면 `docs/mockups/ny_tsq_ingame.jpg`. 커밋 edadf22 배포 요청함(extras.js v=67). 배포 뒤 실제 주소 확인 필요: extras.js에 'tsqFace' 있는지 curl → 찍기 `at=-73.9855,40.7580` 밤 [-150,4,480]→[-140,25,628], TKTS [-180,2.5,350]→[-188,3,321], 원 타임스스퀘어 [-125,3,545]→[-139,55,625]
- 코드: extras.js 끝 "2026-12-09 타임스퀘어" 블록. 엔진은 상점 면마다 CX.tsqFace를 부르고, XAPI에 TSQ·PLAZAS·carRoad(광장 뺀 차도 이름). 더피 광장의 지도 상자 건물(4m)은 CX.building으로 안 그리고 계단을 세움. 광장은 지도상 도로라 roadD 대신 carRoad로 7번가·가로를 피함
- 성능: perf.js 화면 안 삼각형 220k→227k

## 잠실8 상태 (2026-12-09)

- 브랜치 `claude/jamsil`. 더 스피어 건너편 블록(시안 4번 식당 7동 + 오피스텔)을 넣음: `docs/cities/jamsil.md` "더 스피어 건너편 블록" 절. 배포 세션에 요청함. **실제 주소 확인 아직**: ?city=jamsil에서 window.__sblock.n===8, signs===7이고 스피어 앞에서 길 건너 간판이 보이면 완료
- 남은 선택지(답 없음 = 안 함): 휴대폰 속도 재기, 산책로 벚나무 분홍 줄이기, 길 건너 넓어진 보도 손보기

## 잠실7 → 잠실8 인수인계 (2026-12-09)

- 브랜치 `claude/jamsil`. 잠실7이 한 일은 `docs/cities/jamsil.md` "더 스피어"·"호숫가 큰길 당기기" 절: 더 스피어(9m LED 공·화면 29종·밤 바닥 빛, 0.314 배포), 숲 30m 그대로·큰길을 물가 쪽으로 최대 33m 당김(&nopull=1, main에 들어감), 시작 화면 카메라 titleR·titleH(엔진에 추가), 시작 방향 북쪽(start.face, 커밋 cb9ec32 배포 요청함, 반영 확인 아직)
- **바로 할 일**: 더 스피어 건너편(석촌호수로 남쪽·송파대로 서쪽·송파대로49길 북쪽 블록, 원본 지도에 건물이 없어 비어 있음) 채우기. 사용자가 시안 `docs/mockups/jamsil_sphere_block.html` **4번 "식당 줄 + 뒤 오피스텔"** 을 고름: 앞(석촌호수로 쪽) 2~3층 식당 7동(1층 간판·차양, 이름은 지어낸 것), 뒤(49길 쪽) 12층 오피스텔 1동. 실제 사진은 못 찾음(실제 가게: 나리식당 석촌호수로 240 2층, 정원 송파나루 234, 제주 은희네 해장국 송파대로49길 10)
- 만들 때: 큰길 당기기 뒤라 블록 북쪽 끝이 바뀜 → 게임 안 X.roadD로 자리 잡기. map.js 건물 추가는 extras.js 맨 위 지도 손질 블록처럼 M.bld에 넣거나 CX.init에서 직접 세움. 끝나면 실제 주소에서 확인
- 남은 선택지(답 없음 = 안 함): 휴대폰 속도 재기, 산책로 벚나무 분홍 줄이기, 길 건너 넓어진 보도 손보기
- 시험 요령: 시작 화면에서는 CX.tick이 안 돌아 스피어 화면이 안 바뀜 → window.__sphere.show(k)로 고정해 찍음. 게임 시작은 #tapStart → #chGo → #idName(ClaudeTest) → #start

## 잠실6 → 잠실7 인수인계 (2026-12-09)

- 브랜치 `claude/jamsil`. 한 일은 `docs/cities/jamsil.md` "호숫가 숲"·"로딩 사진" 절: 낮은 산책로 7→14m, 옹벽 위~차도 사이 숲(잎 그림 판 X자, 짙은 초록 75%, 120m 구역마다 합침, &noforest=1로 끄기), 길가 줄만 꽃, 산책로 벚나무 벽 쪽+벤치, 숲 앞 보도 절반(차도 1.7m부터), 로딩·카드 사진을 게임 속 상공 화면으로(tools/shots/jamsil_air_shots.js)
- 커밋 81846d8(main 0.311 합침)로 배포 요청함(앞 7cc5de7 요청 대신). **실제 주소 반영 확인 아직**: VERSION이 0.311보다 오르고, ?city=jamsil에서 window.__forest.trees>1500, 로딩 사진이 게임 화면인지 본 뒤에만 완료라고 말한다. 0.311에는 처음의 무거운 분홍 숲이 올라가 있음
- 사용자에게 물은 것(답 없음 = 하지 않음): 1 배포 반영 확인 2 산책로 벚나무 분홍 줄이기 3 휴대폰 속도 재기 4 전부
- 시험 요령: 자동 시험 브라우저는 느려 하늘이 2초마다 바뀌는 게 늦음 → 찍기 전에 오래 기다리지 않으면 밤처럼 찍힘. 숲 보도 시점 카메라 (263.1,1.7,-140.2)→(291,0.6,-168.8), 위에서 (150,25,-60)→(230,0,-170)

## 맨해튼4 → 맨해튼5 인수인계 (2026-12-09)

- 브랜치 `claude/cool-meitner-e3u47p`. 명소 5곳(카네기·라디오 시티·플라자·억만장자 거리 탑 셋·허스트, 시안 `docs/mockups/ny_next5_*.png` 3안) 커밋 53de37f(main 합침, city.js v=66, extras.js v=65) 배포 요청함. **실제 주소 반영 확인 아직**: city.js에 'steinway:1'이 있는지 curl → 있으면 아래 "맨해튼4가 한 것" 좌표로 낮(15)·밤(21) 찍어 보고, 없으면 send_later 60분
- 코드: extras.js 끝 "2026-12-08 명소 5곳" 블록(wbox·canvasMat, lmWall 감싸기, CX.landmark 감싸기, 플라자만 CX.mansard·roofMat). 탑 꼭대기 빛은 밤 안개에 묻혀 fog:false
- 사용자에게 물었으나 아직 답 없음(답 없으면 하지 않음): 1 아쉬운 점 고치기(플라자 탑 뾰족 지붕 작음, 탑 꼭대기 빛 띠가 낮에도 하얀 줄, 원57 네모 계단→둥글게) 2 기존 명소 밤 조명(그랜드 센트럴·MetLife·월도프) 3 쉬기 4 전부

## 맨해튼3 → 맨해튼4 인수인계 (2026-12-08)

- 브랜치 `claude/cool-meitner-e3u47p`. 콜럼버스 서클 B안·월도프 계단식은 실제 주소 반영 확인함(사진 보고 끝)
- 이번에 넣은 것(사용자 시안 3·6·8, 시안 `docs/mockups/ny_stpat.png`·`ny_chrysler.png`·`ny_nypl.png`, 게임 화면 `ny_368_ingame.png`): 세인트 패트릭 하얀 대리석·금 십자가·밤 조명, 크라이슬러(지도 밖 렉싱턴 동쪽, city.js landmarks `chrysler`, 받침 70m→탑→왕관 6단→바늘 319m, 밤 삼각 창), 공공도서관(지도 밖 42번가 남쪽, `nypl`, 정면·사자·분수). 커밋 008ae2d(main 합침, city.js v=64, extras.js v=62) 0.298에 배포됨, 실제 주소에서 세 곳 찍어 확인함(2026-12-08 22시)
- 밤에만 켜는 것: extras.js `NIGHT`(mats는 emissiveIntensity, spr는 스프라이트 opacity)를 맨해튼 `CX.env(k)`에서 k.win으로 조절. 엔진 `CX.tiledMats`에 넣으면 먼 건물 단색 처리와 섞여 하얗게 뭉개지니 넣지 않는다
- 찍기 좌표(서버 8765, 실제 주소는 cam_shot.js 5번째 인자): 성당 `at=-73.9772,40.7570` `[["sp2",[420,4,48],[520,40,20]]]`, 크라이슬러 `at=-73.9760,40.7540` `[["z",[860,250,560],[937,262,645]]]`, 도서관 같은 at `[["ny",[425,4,705],[385,9,775]]]`. 맨해튼 좌표: 동쪽 +x, 북쪽 -z, 5번가 x≈425~440, 파크 애비뉴 x≈738, 렉싱턴 x≈895, 42번가 z≈687
- 맨해튼4가 한 것: 사용자가 3번(다른 명소 시안) → 5곳 전부 3안(실제 모양+밤 불빛)을 고름(시안 `docs/mockups/ny_next5_*.png`). 카네기·라디오 시티·플라자·억만장자 거리 탑 셋·허스트를 extras.js 끝 블록(lmWall 감싸기, CX.mansard·roofMat는 플라자만)에 넣고 배포 요청함. 실제 주소 확인: city.js에 'steinway:1'이 있는지 curl. 찍기 좌표(로컬·실제 같음): 카네기 at=-73.98032,40.76518 [-160,5,-390]→[-120,24,-475], 라디오 at=-73.98022,40.76018 [100,5,75]→[140,8,15], 플라자 at=-73.97391,40.76424 [420,20,-645]→[330,55,-642], 탑 셋 at=-73.97898,40.76511 [-80,90,-790]→[-80,300,-560], 허스트 at=-73.98315,40.76637 [-425,4,-390]→[-476,80,-475]
- 남은 후보: 1 기존 명소 밤 조명 손보기(그랜드 센트럴·MetLife·월도프) 2 쉬기

## 맨해튼2 → 맨해튼3 인수인계 (2026-12-08)

- 브랜치 `claude/cool-meitner-e3u47p`. 최신 main 합침
- 콜럼버스 서클 B안(c6ba6b96)은 배포 요청만 됨. 사용자가 "그대로 배포 대기"를 고름. 실제 주소 `cities/manhattan/extras.js`에 ccircle이 들어갔는지 확인하고, 들어갔으면 화면 보고(작업 브랜치 화면은 이미 보여 줌)
- 월도프 앞 파란 빌딩(지도 bld 735, 175m, 실제 299 파크 애비뉴)은 낮추지 않기로 함. 대신 월도프를 실제 높이로: 사용자가 시안 `docs/mockups/waldorf_tall.png` 1번 계단식을 고름 → 넣음(city.js h:62 받침 + extras.js 계단 3단·쌍둥이 탑, 끝 약 200m). 게임 화면 `docs/mockups/waldorf_tall_ingame.png`. 이번 커밋으로 배포 요청함. 배포 뒤 실제 주소에서 확인 필요
- 화면 찍기: `node tools/tests/cam_shot.js '?city=manhattan&hour=15&at=-73.9739,40.7564' '[["n",[740,3,-60],[805,95,100]]]' 저장앞글자` (서버 8765, 끝나면 끔). 카메라가 건물 안에 있으면 한 색으로만 나옴 → 파크 애비뉴 가운데(x≈738)에 둔다

## 맨해튼 → 맨해튼2 인수인계 (2026-12-08)

- 브랜치 `claude/cool-meitner-e3u47p`. 맨해튼 명소 코드는 `cities/manhattan/extras.js`(landmark·afterLandmarks), 목록은 `cities/manhattan/city.js` landmarks. 엔진 LANDMARKS에 `free`(건물에 안 붙이고 빈 자리에 세움) 있음
- 이번에 넣은 것(모두 배포됨, 0.112~0.141): MetLife·헬름슬리·그랜드 센트럴, 월도프(높이 70m, 탑은 파크 애비뉴 쪽), 세인트 바트 돔, 애플 큐브, 퓰리처 분수, 록펠러 스케이트장(트리 늘 켬). 립스틱 빌딩은 지도 밖이라 뺌
- 하던 일: 콜럼버스 서클 B안(가운데 기둥·분수·벤치·나무, 서쪽 쌍둥이 유리 탑, 북쪽 지구본, 메인 기념비). 커밋 c6ba6b96 배포 요청함(city.js v=57, extras.js v=51). **실제 주소에서 화면 확인은 아직 안 함** — 8번가에서 북쪽으로 들어가면 정면에 기둥, 센트럴 파크 사우스에서 서쪽을 보면 기둥 뒤 유리 탑
- 화면 확인 요령: 실제 주소는 `?at=lon,lat`로 출발하면 가까운 길 한가운데에 놓여 원하는 방향이 잘 안 나온다. 로컬에서는 index.html의 `placeOnEdge(player,e7,...)` 뒤에 임시로 `xzTMP=x,z&hdTMP=각도`(앞 방향 = sin h, cos h; h=3.14가 북쪽) 코드를 넣고 찍은 뒤 커밋 전에 꼭 지운다. 시작 화면은 `window.__cityReady` 뒤 `#start`를 click()
- 주의: extras.js?v 번호는 모든 도시가 같이 쓴다. main을 합칠 때 번호가 겹치면 하나 올린다. CHANGELOG 합칠 때 이미 번호 붙은 줄이 번호 없이 중복으로 남지 않게 본다

## PO4 → PO5 인수인계 (2026-12-08)

- PO4가 끝낸 것
  - 1인칭 차: 눈 1.62m·기울기 .12, 세로 화면 3D 핸들 숨김, 앞유리 위 틀 올림, 보닛 번짐 고침(1인칭 동안 내 차 재질을 복사해 반사 끔. 원인: 2초마다 낮밤 광택 조정이 원본 광택을 되돌림). 커밋 fbbd159
  - 걷기 1인칭(시안 docs/mockups/walk_fpv.png 1안): 어려운 일 10이 만듦(814e21a3). 걷기 1인칭 조작은 좌우=몸 돌리기, 앞뒤=걷기
  - 화면 도시 이름 Seoul→Seoul Gangnam, Jamsil→Seoul Jamsil(주소·저장 이름은 그대로, 사용자 선택). 도시 카드 긴 이름 두 줄(시안 city_name_long 2안)
  - 위 셋은 배포 세션에 c5242a38로 배포 요청함(반영 확인 안 함)
  - 플레이어 정보 화면 캐릭터 칸 지우고 STEP 옆 ‹ Back(커밋 2dafdf0). **배포 요청 안 함** → 다음 묶음과 같이 요청할 것
- 넘긴 일(완료 메시지 안 옴, git으로 확인)
  - 보도 15cm·30cm 밝은 돌색 테두리·모서리 3m, 부딪힘 그대로(decisions.md 맨 아래, 시안 sidewalk_curb 2안): 어려운 일 11
  - 레인지로버 닮은 SUV: 새 세션 "레인지로버 (Fable)" session_01CejgdAvQEugdjwEwHtx4is, 브랜치 claude/range-rover. 타이칸은 사용자가 포기
- 사용자가 아직 고르지 않은 것: 걸을 때 차 안 대사("Glad I'm in the car." 등 잭 fight 4줄, 케이도 확인) 빼기 / 새 대사 만들기, 배포 뒤 실제 주소 확인
- 규칙 변경: 어려운 일(Fable) 세션도 완료 메시지 안 보냄(CLAUDE.md)

## PO3 → PO4 인수인계 (2026-12-08)

- PO3가 끝낸 것(모두 배포 요청함, 0.278까지 실제 주소 반영 확인 일부): 고르기 실사 사진(img/chars/*.webp)+숨쉬기, 잭 앞·기본값, GO 버튼 아래 고정 칸(시안 A, 0.278), 도시 고르기 오른쪽 위 사람 아이콘 #cpChar로 캐릭터 바꾸기·닉네임 줄 지움(시안 1), 버드 모드 끌기 시야 반대로(스트리트뷰 방식). 마지막 두 개는 커밋 dee1037d로 배포 요청함(반영 확인 안 함, 사용자가 "확인 필요 없음"이라 한 적 있음)
- 어려운 일 10이 한 것: 고르기 카드 3D 대기 동작(chars/idle.js), 도시 바꿔도 전체 화면 유지(틀 iframe, docs/decisions.md "도시 바꾸기")
- 하던 일: 1인칭(1P) 세로 화면에서 계기판이 시야를 가림. 사용자가 3번(눈 1.62m, 기울기 .12)을 골라 "보닛 번짐·3D 핸들 겹침·앞유리 위 틀" 세 가지를 고친 모습을 보기로 함. `tools/tests/fpv_patch.js`(index.html 문자열을 고쳐 찍기만 함, 파일은 안 바꿈)에 ② 세로 화면 3D 핸들 숨김 ③ 위 틀·기둥·백미러를 눈 높이만큼 올림은 됨(`docs/mockups/fpv_eye162_fix.png` 왼쪽 고치기 전, 오른쪽 후). ① 보닛 하얀 번짐은 안 풀림: specular를 0으로 해도 그대로. 차 몸체 재질은 MeshPhong(+vertexColors, 흰색) 5개와 MeshBasic+vertexColors 1개라 번짐은 꼭짓점 색에 구워졌거나 Basic 쪽으로 보임. 다음: 보닛 메시를 찾아 1인칭 동안 꼭짓점 색 밝은 부분을 어둡게 하거나 그 메시만 숨기기. 2번 고쳐도 안 되면 어려운 일 10에 넘김. 사용자에게는 고친 사진을 보여 주고 승인받은 뒤 index.html에 넣는다. 찍기: 저장소 맨 위에서 서버(8802) 켜고 `node tools/tests/fpv_shot.js`
- 새 신고(사용자, 아직 답 안 함): ① 걸을 때 1P를 켜도 시야가 안 바뀜. 원인: index.html `const fp=fpv()&&!onFoot&&...` 로 1인칭은 차 안에서만(걷기 1인칭은 원래 없음). 걷기 1인칭을 새로 만들지, 걸을 때 1P 버튼을 숨길지 사용자에게 번호로 물어야 함 ② 걷는 중 거리 싸움 때 잭 대사 "Glad I'm in the car."가 나옴(JLINES fight에 차 안 전제 줄이 섞임, 케이 fight도 확인). 걸을 때는 차 안 대사를 빼는 방법을 물어야 함
- 사용자 규칙 다시: 고치기 전에 해결 방법부터 번호로 제시(사용자가 "알아서 하지 말고 방법부터"라고 함, 2026-12-08)

## PO2 → PO3 인수인계 (2026-12-08)

- 캐릭터 고르기(KAY·JACK) → 플레이어 정보 → 도시 고르기, 잭 게임 연결(chars/jack), 잭 대사 259줄·목소리 sfx/jack(am_onyx) 완성. 결정은 docs/decisions.md "캐릭터 고르기" 줄, 대사 docs/JACK_LINES.md, 사진 docs/mockups/jack_ingame.jpg
- 배포: 브랜치 claude/po2-passenger-mission 커밋 60fbcf1c를 배포 세션에 요청(10:12), 사용자 "지금 배포"로 재요청(10:14 KST). 반영 확인(실제 주소에서 JACK 골라 출발)이 남음
- 사용자 몫: 통계에 char를 남기려면 구글 Apps Script에 새 tools/stats/Code.gs를 붙여 넣고 새 버전으로 재배포
- 나중 할 일(사용자 미정): 잭 서 있는 자세(팔 8cm)·미소는 게임에 안 들어감(케이 걷기 동작 공유). 직업 등 개인정보 항목 추가 예정(사용자 "나중에")
- 잭 3D를 맡았던 "어려운 일 9"는 사용자가 되돌리고 멈춤(PO2가 직접 연결함). "잭 도시 대사" 세션 일은 끝남

## 남은 할 일 (사용자가 아직 고르지 않은 것)

- 골프 다듬기(브랜치 `claude/golf-car`, 2026-12-04): 후미등(시안 15)과 앞모습(시안 17)은 승인됨. 시안 18(뒷유리 사다리꼴·굵은 뒤 기둥·뒤 범퍼)도 승인되어 배포 세션에 배포를 요청함(2026-12-04). 시안 6~13의 몸통 변경은 따로 승인 기록이 없고 배포하면 함께 나간다. 밤 화면·게임 거리 확인은 못 했다. 시안 찍기: `node tools/tests/golf_shot.js <폴더> golf http://127.0.0.1:8802/ 2`(앞·뒤·옆·먼 거리 7장), 승인 내용은 `docs/decisions.md`의 골프 줄
- (2026-12-04 공통 작업 세션) 로딩 화면 도시 사진·도시 카드 높이·네비 끄고 켜기 버튼(#b-nav, PC N키)·겹침 고침은 0.136~0.140에 모두 배포됨. 남은 것 없음
- 배고픔(HUNGRY) 시스템: 2026-12-04 사용자가 "나중에"로 미룸(기름만 먼저 함). 규칙: 배고프면 편의점 또는 사망, 돈 떨어지면 벌어야 함, 아주 천천히

- 잠실(2026-12-08): 큰 모서리 계단광장 배포 요청(확인 전), 다음 명소 5곳(몰·실내 놀이공원 돔·호텔·서울놀이마당·수변무대). 자세한 건 `docs/cities/jamsil.md` 맨 끝 "잠실3 → 잠실4"

- 서울: 넓히기 D안(강남역~신사·압구정, 한남대교·동호대교, 한강)과 엔진 메모리 줄이기는 0.117에 배포됨. 남은 것은 실제 휴대폰 확인(메모리·처음 불러오기가 가장 걱정), 간판 1.5배(시안 seoul_towers_signs.html ②), 남은 명소 모양, 먼 건물 회색/숨김 손보기. 자세한 건 `docs/cities/seoul.md` 맨 끝

- 엔진 하나로 합치기 계획 초안: `docs/ENGINE_PLAN.md`(2026-12-03, Dev 세션. 단계는 사용자가 고르면 진행)
- 여러 도시 구조(2026-12-03 사용자와 정함): 값은 0.32에서 city.js로 뺐다. 구조(타임스스퀘어 광장 `TSQ`, 센트럴 파크 `PARK`, 명소 목록과 특별한 건물 모양 `LANDMARKS`, 네비·길 찾기)는 맨해튼 전용으로 섞여 있고, 두 번째 도시를 정할 때 그 도시를 보고 공통 부분을 정해 나눈다(미리 나누면 틀이 안 맞아 다시 뜯게 되므로). 다른 도시 지도는 NYC Open Data가 없으니 OSM → 게임 지도 변환 도구를 새로 만들어야 한다(map.js를 만든 스크립트는 없음). 대사 `LINES`와 화물 이름 `CARGO`는 공통으로 엔진에 두었다

- 릴스 영상 끝 문구: 만드는 스크립트(tools/video/trailer30.js)는 "PLAY NOW"로 바꿨다(2026-12-03). 이미 만든 영상 파일은 그대로 "COMING SOON"이다. 다시 만들려면 스크립트를 지금 게임 구조(game/index.html 경로, 예전 주인공 모델 전제)에 맞게 고쳐야 한다
- 실제 휴대폰에서의 속도와 터치 조작감은 한 번도 확인하지 못했다. 실제 지도(0.14)는 예전보다 무거우므로 특히 확인이 필요하다
- 더 가볍게 할 여지: 건물 창문 표현 단순화(밤 풍경이 조금 밋밋해질 수 있음)
- 달리기 다리 움직임이 빨라진 속도와 맞는지 화면으로 확인하지 못했다

## MakeHuman 여주인공·복싱 릴스 (게임에는 넣지 않음)

- 기록이 길어 `docs/HANDOFF_KAY.md`로 옮겼다(2026-12-04). 케이 사진·릴스 작업을 할 때만 그 문서를 읽는다. 다른 작업 세션은 읽지 않아도 된다
- 남자 캐릭터 잭(2026-12-07~08 확정, 케이와 같은 방식. 게임에 넣을지는 정하지 않음): `tools/characters/makehuman/jack/README.md`
- 요약: 스크립트·모델은 `tools/characters/makehuman/`. 게임용 가벼운 모델은 `game/hero_game.json`(게임에 넣을지는 정하지 않음). 영상용 고해상도 모델은 `bash make_reel_hi.sh 출력폴더`. 영상은 사용자가 말할 때까지 만들지 않는다

## 확인 방법

- 배포 후에는 실제 주소를 직접 열어 확인한다. `tools/tests/live4.js`가 그 예다(버전 표기, 화면에 남은 한글, 벽에 부딪칠 때의 속도, 오류를 본다)
- 모든 도시 한 번에: `node tools/tests/cities_smoke.js [주소]`(기본 로컬 http://127.0.0.1:8802/, 저장소 맨 위에서 `python3 -m http.server 8802 --bind 127.0.0.1`). 도시 목록을 index.html에서 읽어 도시마다 오류·404·출발 뒤 차가 움직이는지·거리 이름을 보고, 하나라도 틀리면 FAIL(2026-12-03 Dev 세션). 배포 전후에 돌린다
- 새 도시 추가: `tools/city/README.md`(OSM 공통 도구 `fetch_osm.sh`·`build_osm_city.py` → `cities/<id>/map.js`·`tiles/`, 시작용 city.js). 도시 목록은 index.html `<!--CITY-LOAD-->` 안 `ALL` 한 곳(이것이 `window.CITY_LIST`가 되고 extras.js를 읽을지도 `extras:1`로 정함). 저장 칸은 도시마다 city.js `bestKey`·`resumeKey`(맨해튼 기본값 solmare-best·md-resume, 파리 paris-best·pd-resume, 서울 seoul-best·sd-resume)
- 작업 환경의 네트워크는 전부 허용 상태다. 막히면 환경 설정의 허용 목록을 본다
- 저장소에 올리는 명령이 자동 안전 검사에 막힌 적이 있다. 사용자에게 번호 선택지로 승인을 받은 뒤 올리면 통과했다

## 라이선스

- three.js: MIT License (`lib/THREE-LICENSE`)
- 지도: NYC Open Data(뉴욕시 공개 데이터). 시작 화면에 출처 표시가 있다
