# 릴스 도구(공용)

시티 아케이드 홍보 릴스(쇼츠·릴스 세로 1080×1920, 30fps)를 만든다. 실제 게임 주행을 찍고, 글자 효과와 소리를 넣는다.

## 순서(저장소 맨 위에서)

1. 글꼴 받기(처음 한 번): `sh tools/reels/fonts.sh` → `rv/fonts/`(Bungee, Chakra Petch, IBM Plex Sans Italic, 모두 Google Fonts OFL)
2. 로컬 서버: `python3 -m http.server 8802 --bind 127.0.0.1`
3. 장면 찍기: `node tools/reels/capture.js <도시> [장면]` → `rv/<도시>/<장면>/0000.jpg…`
4. 합성: `python3 tools/reels/compose.py <도시> [출력.mp4]` → 기본 출력은 도시 설정의 `OUT`

`rv/`는 저장소에 올리지 않는다(.gitignore).

## 파일

- `capture.js`: 게임 시계(performance.now·requestAnimationFrame)를 직접 넘겨 한 장면에 정확히 1/30초씩 진행하며 찍는다
- `compose.py`: 장면 잇기(옆 밀기 + 흐림), 천천히 다가가기, 진행 막대, 흔들림·번쩍임, 소리(바탕 잡음, 넘길 때 휙, 케이 목소리)
- `fx.py`: 글자 효과 모음. `letters`(글자 하나씩 떨어짐/올라옴), `punch`(쾅), `typew`(타자), `counter`(숫자 올라감), `underline`, `warn_sign`(경고판), `kay`(케이 대사 띠), `end_card`(끝 로고 + 주소)
- `fonts.sh`: 글꼴 받기
- `cities/<도시>.js`: 찍을 장면(주소 조건, 길이, 누를 키, 브라우저 안에서 차를 움직이는 함수)
- `cities/<도시>.py`: 글자·소리(장면별 그리기 함수, 쓸 프레임 범위, 흔들림 구간, 케이 대사 키, 바탕 소리, 출력 파일)

## 새 도시 만들기

1. `cities/patagonia.js`·`.py`를 복사해 `<도시>.js`·`.py`를 만든다(파일 이름 = 주소 `?city=` 값, 다르면 js에 `city:`)
2. 장면 주소 조건: `hour=`(시각), `wx=`(날씨), `at=경도,위도`(출발 자리, 엔진 공통), 엘 찰텐은 `wind=` 도 있다
3. 차 움직이기
   - 키만 쓰기: `keys:['KeyW']` (모든 도시에서 됨. 방향은 출발 자리 길 방향을 따름)
   - 방향·속도 직접 정하기: `setup`·`each`에서 `__me()`로 내 차를 얻어 `h`(방향), `vx`·`vz`(속도)를 바꾼다. `__me()`는 엔진의 `window.__player`, 없으면 도시 extras의 `CITY_X.me`를 쓴다. 엔진의 `window.__player`는 Dev아키텍트 세션이 넣었다(브랜치 claude/brave-galileo-7ql9fc 커밋 4545534, 2026-12-04). 그 커밋이 없는 게임에서는 엘 찰텐만 되고, 다른 도시 장면은 FAIL로 건너뜀. 배포 전에는 그 브랜치를 따로 띄워 찍는다(REEL_BASE=http://127.0.0.1:8803/)
   - 목표를 보며 곧게: `drive:{v:6, aim:[경도,위도]}` (setup·each 없이. `__aim`·`__ll`로 경위도를 게임 좌표로 바꿈)
   - 여러 도시를 한 영상에: 장면마다 `city:'paris'`처럼 준다(예: `cities/citynights.js`)
4. 케이 대사 키는 `sfx/kay/` 파일 이름(확장자 빼고). 대사 문구는 `docs/KAY_LINES.md`
5. 글자는 안전 영역(x 60~890, y 250~1500) 안에만. 맨 위 진행 막대는 가림 영역이라 장식

## 판·미리보기

- 한 설정에 판이 여럿이면 `.py`에 `VARIANTS={'15':dict(OUT=…,SCENES=[…]),…}`를 두고 `compose.py citynights:15`처럼 부른다
- `--preview`: 장면마다 `pv`(초) 시점 한 장에 글자를 얹어 `<출력>_preview.jpg`로 이어 붙인다. 영상 만들기 전 승인용

## 주의

- 흔들림 난수는 고정(REEL_SEED, 기본 1)이라 같은 장면이면 같은 영상이 나온다
- 확인용 그림은 배율 1로 적게 본다. 미리보기는 사용자 승인 전에 먼저 보여 준다
