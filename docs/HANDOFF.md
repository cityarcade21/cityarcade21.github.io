# 인수인계 문서 (시티 아케이드)

새 대화에서 먼저 읽는 문서입니다. 작업 규칙은 `CLAUDE.md`에 있습니다.
2026-12-04에 사용량을 줄이려고 짧게 나눴습니다. **이 문서만 읽고 시작하고, 아래 "주제별 문서"는 그 주제를 고칠 때만 읽습니다.**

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
