# 엔진 하나로 합치기 계획 (초안, 2026-12-03 Dev 세션)

여러 도시를 `index.html` 하나로 돌리기 위한 계획입니다. 아직 코드는 고치지 않았습니다. 사용자가 단계를 고르면 그 단계만 합니다.

## 왜 지금인가

- 두 번째 도시(파리)가 생겨서, 무엇이 공통이고 무엇이 도시 전용인지 실제 목록이 나왔다(파리 세션이 정리해 준 것)
- 지금 파리 화면(`paris/index.html`)은 `tools/paris/make_paris_game.py`가 맨해튼 `index.html`을 글자 바꾸기 약 80군데로 고쳐 만든 복사본이다
  - 맨해튼에서 고친 것이 파리에 들어가려면 스크립트를 다시 돌려야 하고, 고친 줄이 스크립트가 찾는 줄과 겹치면 스크립트가 멈춘다
  - 실제 예: 네비 버그를 맨해튼에서 고치자(2026-12-03) 스크립트 325줄이 찾던 글자가 사라졌다
  - 도시가 셋, 넷이 되면 복사본과 스크립트가 도시 수만큼 늘어난다

## 목표 모습

```
index.html            엔진 하나 (?city=paris 로 도시 고름, 없으면 manhattan)
cities/manhattan/
  city.js             값 (지금처럼) + 켜고 끌 기능 + 시작 자리 등
  map.js              지도 (지금처럼)
  extras.js           이 도시만의 물체: 명소 모양, 타임스스퀘어 전광판, 센트럴 파크 돌담
cities/paris/
  city.js, map.js, tiles/
  extras.js           에펠탑, 개선문
paris/index.html      ../index.html?city=paris 로 넘겨 주는 한 줄짜리 (주소 유지용)
```

## 단계 (한 단계씩 배포, 매번 맨해튼 화면이 그대로인지 비교)

순서는 파리 세션 의견(2026-12-03)을 받아 길 찾기를 맨 앞으로 옮겼다.

1. **(했음, 2026-12-03 Dev 세션) 길 찾기를 우선순위 큐로**: 파리판에서 쓴 방식(MinHeap)을 엔진의 길 찾기 3곳(경찰·구급차 길 찾기 2곳, 네비 1곳)에 넣는다. 화면은 그대로라 확인이 쉽고, 파리를 시내 전체로 넓히면(교차로 6~7배) 꼭 필요하다. 위험 작음
2. **(했음, 2026-12-03 Dev 세션. index.html의 `<!--CITY-LOAD-->` 부분, 열 수 있는 도시는 `READY`, 만드는 중인 도시는 `SOON`) 도시 고르기**: `index.html`이 주소의 `?city=`를 읽어 `cities/<도시>/city.js`, `map.js`를 불러온 뒤 엔진을 시작한다. 맨해튼은 지금과 똑같이 나와야 한다. 위험 작음
3. **(했음, 2026-12-03 Dev 세션. index.html의 `FEAT`, 꺼진 기능은 자료를 비워 관련 코드가 저절로 쉬게 함. 시험용 ?nofeat=) 켜고 끄는 기능을 city.js에**: `features:{plaza, park, landmarks, tiles, minimap}`. 엔진은 지금처럼 값을 꾸며 피하지(`TSQ`를 1e6으로) 않고 이 값을 보고 건너뛴다. `map.js`에 없는 항목(parkPoly, plaza, water)은 비어 있는 것으로 본다
4. **(했음, 2026-12-03 Dev 세션. index.html의 `GEO`·`LL`, 맨해튼은 city.js `geo`, 파리는 map.js origin. 파리 생성 스크립트는 엔진 LL을 씀) 경위도 바꾸기 함수**: 두 도시 모두 `map.js`는 이미 0.1m 정수 지역 좌표(북쪽 -z)다. 다른 점은 맨해튼은 28.9도 회전, 파리는 회전 0이고 origin이 경위도 [2.3205, 48.864]라는 것뿐. `map.js`에 origin 종류(lonlat 또는 none)를 적고, city.js에 경위도로 적은 명소·시작 자리를 바꾸는 `LL(lon,lat)`를 엔진에 둔다. 작음
5. **(했음, 2026-12-03 Dev 세션. index.html의 `genGround`·`genBld`·`genRest`(칸 하나 `TC`를 받는 생성 함수), `TILES`·`streamCity`·`pumpCity`·`cityDispose`, 칸 도시 표시 `STREAM`, 칸끼리 같이 쓰는 재질 `shared()`. map.js에 `tile`·`tiles`가 있으면 칸 도시(파리), 없으면 도시 전체를 칸 하나 `WHOLE`로 그 자리에서 바로 만든다(맨해튼·서울, 예전과 같은 순서라 화면 그대로). 칸 파일 경로는 `CITY_DIR`+`tiles/`) "붙일 곳"과 칸 불러오기를 엔진에**: 물체를 `scene` 대신 `CUR`(지금 만드는 칸)에 붙이고, 건물 찾기 표(`BLD_Q`)는 칸이 들어오고 나갈 때 더하고 뺀다. 미니맵은 칸 도시만 차 주변 1.4km(`mmRedraw`), 다른 차·행인·미션 자리와 `nearestDNode`는 칸 도시만 차 주변으로 좁힌다. 이제 `?city=paris`로 파리가 열린다
   - 확인 목록(파리판에서 실제로 걸렸던 것):
     - 칸 하나를 한 번에 만들면 90~107ms 멈춘다 → 생성 함수(`function*`)로 나눠 장면마다 7ms까지. `yield` 앞뒤로 `CUR`를 `scene`으로 돌려놓아야 다른 코드가 칸에 붙지 않는다
     - 칸을 지울 때는 그 칸에서 새로 만든 재질만 버린다(`userData.tile`). 칸끼리 같이 쓰는 재질은 버리면 안 된다: `GROUND`, `LAMPS`(pool/head/pole/spill), `plainOf`가 만든 먼 건물 단색, 도시 건물 재질
     - `FAR_CULL` 항목에 칸 키(`tk`)를 달아 칸을 지울 때 같이 뺀다
     - 전역 배열(`SPILL`, `steams`)은 칸마다 비우거나 칸 밖으로 뺀다
     - 다른 차·행인·미션 자리(`randEdge`), `nearestDNode`, 거리 이름 찾기는 차 주변으로 좁힌다
     - 미니맵은 도시 전체 한 장이 아니라 차 주변 1.4km를 다시 그린다
     - 이름 겹침: 칸 관리 객체는 `TILES`(`CITY`와 겹치지 않게)
6. **(했음, 2026-12-03 Dev 세션. `cities/<도시>/extras.js`가 `window.CITY_X`를 만들고 엔진은 그 자리만 부른다: `init`, `building`, `wallMat`, `roofMat`, `lmWall`, `landmark`, `afterLandmarks`, `props`, `drawSign`, `stName`, `tiledMats`. 엔진 도구는 `XAPI`로 넘긴다. 파리: 개선문·에펠탑·오스만 벽·아연 지붕·파리 거리 소품·법랑 이름판. 맨해튼: 새해 공·다코타·성당·링컨센터 분수. 불러올 도시는 CITY-LOAD의 `EXTRAS`. 타임스스퀘어 전광판·공원 돌담은 기능(features plaza·park)이라 엔진에 둠) 도시 전용 물체를 extras.js로**: 엔진은 자리만 마련하고, 명소 모양·에펠탑은 각 도시 파일이 만든다
7. **(거의 했음, 2026-12-03 Dev 세션: city.js `start{lon,lat,street}`, `titleCam:[lon,lat]`, 주소 `?at=경도,위도`, 거리 이름 줄이기는 extras.js `stName`, 저장 키 `bestKey`·`resumeKey`, 걷기 안내 `walkTip`, style의 `pathColor`·`centerLine`·`neonCount`·`tanks`·`beam`·`titleCase`·`open`. 미니맵 방식은 map.js tile 여부로 정함) 남은 값**: 거리 이름 줄이는 규칙(`ST_NAME`), 시작 자리, 제목 화면 카메라, 미니맵 방식을 city.js로
8. **(했음, 2026-12-03 Dev 세션: `paris/index.html`은 `/?city=paris`로 넘겨 주는 페이지, `make_paris_game.py` 지움) 파리 생성 스크립트 은퇴**: `paris/index.html`을 넘겨 주기 페이지(`/?city=paris`)로 바꾸고 `make_paris_game.py`는 지운다(기록은 git에 남음). 같은 사이트 주소 안이라 저장된 여행 경비는 그대로 유지된다. 저장 키도 city.js `bestKey`·`resumeKey`로 예전 파리판과 같다
10. **(했음, 2026-12-03 Dev 세션) 도시 늘리기 준비**: 서울 저장 칸을 맨해튼과 분리(`seoul-best`·`sd-resume`), 도시 목록 3곳(READY·EXTRAS·CITY_LIST)을 CITY-LOAD의 `ALL` 하나로, 모든 도시 자동 시험 `tools/tests/cities_smoke.js`, OSM 공통 지도 도구 `tools/city/`(칸 파일 꼴, README에 쓰는 법). 전광판 글자가 8개보다 적어도 열리게 함
9. **소품 모양**: 상점 간판, 표지판, 신호등, 소화전처럼 도시마다 다른 소품. 파리 세션이 파리 간판·신호등을 `CITY.style` 값(예: `signs:'paris'`, `lights:'paris'`)으로 고르는 모양으로 만들고 있어서, 그 방식을 엔진 쪽 기준으로 삼는다

## 누가 무엇을

- Dev 세션: 엔진(1~8)
- 파리 세션: 파리 `city.js`, `map.js`, `tiles/`, `extras.js` 준비. 단계마다 파리 화면이 생성판과 같게 나오는지 확인
- 맨해튼 세션: 계속 맨해튼 기능 작업. 단계가 짧게 끝나고 바로 main에 합쳐져야 부딪침이 적다
- 배포 세션: 단계마다 배포, 번호 붙이기

## 확인 방법 (단계마다)

- 맨해튼: 바꾸기 전후 같은 시각·날씨로 시작 화면과 게임 화면을 찍고, 글자·저장 키·오류를 비교한다(Dev 세션의 비교 스크립트 방식)
- 파리: `?city=paris` 화면을 생성판(`paris/index.html`)과 같은 자리(`?at=경도,위도`)에서 비교한다
- 속도: 같은 조건 한 장면 시간(맨해튼 100ms, 파리 83ms 기준)

## 좋은 점과 걱정

- 좋은 점: 한 번 고치면 모든 도시에 들어간다. 새 도시는 폴더 하나만 만들면 된다. 파리 세션의 칸 불러오기 덕에 맨해튼도 더 넓힐 수 있다
- 걱정: 일이 크다(4단계가 특히). 단계마다 맨해튼이 바뀌지 않았는지 확인하는 수고가 든다. 그동안 맨해튼 세션이 `index.html`을 계속 고치면 합칠 때 부딪친다
- 덜 드는 다른 길: 복사본 방식을 두되 엔진에 "끼울 자리"만 몇 개 마련해 글자 바꾸기 수를 줄이는 것. 빠르지만 도시가 늘수록 약점이 그대로 남는다
