# 인수인계 문서 (시티 아케이드)

새 대화에서 먼저 읽는 문서입니다. 작업 규칙은 `CLAUDE.md`에 있습니다.
**이 문서만 읽고 시작하고, 아래 "주제별 문서"는 그 주제를 고칠 때만 읽습니다.** 2026-12-26에 짧게 줄였고, 줄이기 전 전체 내용은 `docs/HANDOFF_ARCHIVE.md`에 한 글자도 빼지 않고 있습니다.

## 페이블38 → 페이블39 (2026-12-27 03:50, 대화가 길어져 넘김)
- 브랜치 `claude/dance-poke-fable36`(최신 main 합침). 값·상태는 CHANGELOG 맨 아래와 실제 주소로 다시 확인할 것
- ① 카지노 배경음악은 `docs/CasinoHandoff.md`, ② 미진 팔 올린 자세는 `docs/DanceHandoff.md`로 옮김
- 어려운 일 받는 곳은 페이블39로 바꿈(2026-12-27, 사용자 "1"). 페이블39 브랜치 `claude/youthful-ride-wwbzb4`

## 게임별 인수인계 (2026-12-29에 나눔, 사용자 요청)

아래 게임을 고칠 때는 그 문서를 읽고, 새 인수인계도 그 문서에 적는다.
- 카지노: `docs/CasinoHandoff.md`
- Room1009: `docs/Room1009Handoff.md`
- 댄스게임: `docs/DanceHandoff.md`
- 대화하기(talk/): `docs/TalkHandoff.md`
- Talk with Princess(princess/, 베스와 대화): `docs/PrincessHandoff.md`

## 이 문서 쓰는 법

- 크기는 20KB 안쪽으로 둔다. 같은 일감의 새 인수인계를 적을 때는 예전 것을 `docs/HANDOFF_ARCHIVE.md` 맨 아래로 옮기고, 여기에는 일감마다 최신 것 하나만 남긴다
- 보관 문서는 통째로 읽지 않는다. 제목을 찾고(`grep -n '^## .*카지노' docs/HANDOFF_ARCHIVE.md`) 그 줄 범위만 읽는다
- **어떤 일감을 고치기 전에는 보관 문서에서 그 일감의 "바꾸지 않기"·"사용자 결정" 줄을 먼저 찾는다**(`grep -nE '바꾸지 않기|사용자 결정' docs/HANDOFF_ARCHIVE.md | grep 카지노 | cut -c1-300`)
- 여기 적힌 배포 상태는 적을 때 기준이다. 지금 상태는 CHANGELOG 맨 아래와 실제 주소의 VERSION으로 확인한다

## 배포

- 실제 주소 https://cityarcade21.com/ (GitHub Pages, `main` 브랜치 맨 위 폴더). 버전은 index.html의 `VERSION`
- 배포 세션은 **배포세션2**(session_01CejgdBWMu681hNUJTxHYwT). 배포세션1과 시티배포2·3·4·5·6·7에는 보내지 않는다. 배포 요청은 사용자가 하라고 할 때만
- 배포세션1 → 배포세션2 (2026-12-30): 사용자가 "배포2열고 이어서"라고 함. 마지막 main 0.732(댄스 치마 흔들림)
- 시티배포7 → 배포세션1 (2026-12-30): 사용자가 번호로 고름. 마지막 main 0.726(카지노 배역)
- 시티배포6 → 7 (2026-12-27): 마지막 main 0.683(/talk/). 0.680~0.682는 다른 세션이 main에 바로 올림
- 시티배포5 → 6 (2026-12-27 00:14): 마지막 main 0.678. 시티배포5가 거절한 요청 2건(옷 없는 인물·비치는 속옷이 화면에 나옴) — ① 메이 레이스 속옷·카지노 맨몸 무작위(claude/cool-cray-tt6nl8 63dcb34, 머리 변경만 0.675로 올림) ② 카지노 블랙잭 카메라(f1d064f) — ②는 그 뒤 다른 세션이 0.678로 main에 바로 올림
- 버전 번호는 main에 올리는 쪽만 붙인다. 작업 브랜치에서는 `VERSION`을 바꾸지 않고 CHANGELOG에도 번호 없이 적는다. 0.99 다음은 0.100, 0.101…
- 요청 직전에 최신 main을 합치고 그 커밋 번호를 보낸다. main과의 차이가 버전 표기뿐이면 이미 배포된 것이다
- 배포 순서: 요청 브랜치 fetch → main 대비 바뀐 것·겹침 표시 확인 → `git merge --no-ff --no-commit` → 시험 서버로 바뀐 게임을 열어 봄(댄스·옷이면 `node tools/dance_check.js`) → `VERSION` 올림 + CHANGELOG '배포' 줄 → 푸시 직전 main이 움직였는지 다시 봄 → 커밋·푸시 → 3분쯤 뒤 실제 주소에서 확인
- main 푸시가 자동 안전 검사에 막힌 적이 있어, 배포마다 사용자에게 번호로 승인을 받는다(승인은 그 배포에만 해당)
- 사용자가 "직접배포"라고 하면 그 세션이 위 순서로 main에 바로 올린다

## 미진2 → 미진4 (2026-12-25, 사용자 "끝나면 미진4세션만들고 이어서")
- 브랜치 `claude/mijin-1`. 카지노의 미진 옷 결정은 `docs/CasinoHandoff.md`로 옮김
- 미진4 할 일: 사용자가 옮겨 오면 다음 할 일을 번호로 물음(2026-12-26 표정 10개·세계관 직업·사는 곳·결핍 끝. 아직 없는 것: Room1009, 유진 말고 다른 인물과의 관계)

## 진행 중인 일 (일감마다 최신 것 하나)

### 화성 게임 두 개 (2026-12-28, 0.699로 배포)

- **Red Sand**: 2026-12-29에 recordish/recordish.github.io 저장소의 `public/redsand/`로 옮기고 `mars/`는 지웠다. 그 저장소에서 고친다
- **화성 생존 일지** `marsian/index.html`(글 게임)는 세션 마셔너리1이 맡음. 시험은 `window.G`(S·C·dawn·night)

자세한 값·시험 방법은 괄호 안 제목을 보관 문서에서 찾아 읽는다.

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

### 의상 점검 — 의상점검2, 브랜치 `claude/hopeful-gauss-yalt2i` (보관: "의상 점검 및 수정")
- 남은 흠 ④~⑨(스타킹 윗단·얼룩, 케이 목폴라 청바지 살 점, 케이 mh1239 허리단·kal 머리 위 검은 줄, 캐미솔 작은 흠, mh3440 등판 시안, 안 본 옷 점검). 일부는 페이블36·37이 고쳤으니 CHANGELOG와 화면으로 먼저 확인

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
- `docs/room1009.md`: Room1009 상세 기록(먼저 `docs/Room1009Handoff.md`)
- `docs/casino.md`: 카지노 상세 기록(먼저 `docs/CasinoHandoff.md`)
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

