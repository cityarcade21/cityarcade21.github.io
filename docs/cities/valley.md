# 모뉴먼트 밸리(게임 안 이름 VALLEY ROAD) 작업 노트

## 사용자가 정한 것 (2026-12-04, "전부 다 하기")

- 게임 안 이름 VALLEY ROAD 확정, 주소 id `valley`
- 장면 시안 `docs/mockups/valley_scenes_v2.html` 승인(글자·연료 칸은 0.106 게임 모양에 맞춰 고침)
- 바위산은 B+C: 먼 산은 실제 자료 하늘 그림(hz, 높이 2.5배), 이름 있는 바위산 셋(West·East Mitten, Merrick)은 손그림 카드(extras.js)
- 시험판은 처음엔 도시 고르기에서 감췄다가(hide:1, 0.108~0.109) 2026-12-04 사용자 선택으로 노출(BETA)

2026-12-03, 모뉴먼트 밸리 세션. 자연 코스 네 곳 중 하나다. 엔진 공통 계획은 `docs/NATURE_PLAN.md`(브랜치 ccr-1c459944-q1natr)를 따른다. 엔진 기능 요청은 Dev아키텍트 세션에 보낸다.

## 이름과 표현 (조사 결과, 법률 자문 아님)

- 게임 안 이름(라벨, 도시 고르기, 제목)에는 **"Monument Valley"를 쓰지 않는다.** 같은 이름의 모바일 게임(ustwo Games)이 미국 상표로 등록해 두었다(게임·완구 분류, Reg. No. 5619643, 제3자 사이트 기준이라 USPTO에서 직접 확인 필요). 게임 안 이름은 **VALLEY ROAD**, 폴더·주소 id는 `valley`. 한국어 문서와 대화에서는 그냥 모뉴먼트 밸리라고 부른다.
- 공식 이름: Monument Valley Navajo Tribal Park(나바호어 Tsé Bii' Ndzisgaii). 공원 안 비포장 순환로의 공식 이름은 Valley Drive(OSM의 17-Mile Drive를 이 이름으로 바꿨다). 출처: navajonationparks.org
- 그대로 써도 되는 것: US-163, Valley Drive, Kayenta, Mexican Hat, 지형 이름(West/East Mitten Butte, Merrick Butte, Totem Pole, Three Sisters, Elephant Butte)
- 쓰지 않는 것: Forrest Gump Point(영화 이름), John Ford's Point(영화감독 이름), Goulding's(사업체), The View Hotel(사업체), "Navajo Tribal Park"를 상품 이름처럼 쓰는 것. 지도 만드는 도구가 이런 길 이름을 지운다(`AVOID`)
- 그리지 않는 것: 성스러운 장소와 의식, 호건(전통 집)을 소품처럼 쓰기, 전통 옷차림 인물을 장식으로 쓰기, 나바호어 문구, 고정관념 인물, 트레이딩 포스트를 우스꽝스럽게 그리기, 길 밖 주행·점프를 부추기는 연출(공원 규칙: 지정 도로만, 드론 금지)
- 휴게소 같은 장소 이름은 지어낸다(예: MESA STOP). 라디오 이름도 실제 방송국 호출 부호와 겹치지 않게(FM 88.1 DESERT NIGHT)

## 출처 표시

- 지도: `© OpenStreetMap contributors (ODbL)`(city.js credit)
- 높이 자료: USGS 3D Elevation Program(3DEP), 미국 정부 저작물이라 퍼블릭 도메인. 의무는 아니지만 "Elevation data: U.S. Geological Survey, 3DEP"를 적는 것을 권한다(하늘 그림에 실제로 쓰게 되면 credit에 더함)

## 배포

- 0.121(2026-12-04): 엔진 바닥 600m 칸 나누기(어려운 일 세션) 배포. 모뉴먼트 밸리 세션이 실제 주소 ?city=valley&vfx=1&hour=14로 24초 달려 4초마다 6장: 모두 아스팔트·중앙선 끊김 없음, 산토끼는 차 옆으로 달아남, 오류 0

- 0.120(2026-12-04): 표지판 글자판·덤불 색·먼지 회오리·코요테 달아나는 방향·밤 말. 실제 주소 ?city=valley&hour=11에서 길 오른쪽 녹색 판 "KAYENTA 31 / GAS 13 MI" 확인(모뉴먼트 밸리 세션), 밤 말 눈빛은 배포 세션 확인. 차도가 바닥 무늬로 보이던 것은 어려운 일 세션이 엔진 genGround를 600m 칸으로 나눠 고침(claude/valley-road-fix 794e2ad, 배포 요청됨)

- 0.115(2026-12-04): 도시 고르기 노출 배포. 모뉴먼트 밸리 세션이 실제 주소에서 확인: 카드 7장 중 마지막 VALLEY ROAD(BETA, 사진, 현지 시각·날씨) → 카드 누르고 GO → ?city=valley로 출발, FUEL·GAS 12 mi, 페이지 오류 0. 날씨(Open-Meteo)가 연속 시험으로 429(요청 너무 많음)를 한 번 냈다(게임은 계속 돔, 시험 때문)

- 도시 고르기 노출(2026-12-04 사용자 선택): hide:1을 빼서 BETA 카드로 보인다. 카드 사진 img/cities/valley.jpg = 후보 10장 중 10번(US-163 곧은 길 끝 바위산, BenFrantzDale, CC BY-SA 3.0, 출처 img/cities/CREDITS.md, 시안 docs/mockups/valley_card_photos.html)

- 0.108(2026-12-04): 시험판 배포. 도시 고르기에는 안 보이고(hide:1) https://cityarcade21.github.io/?city=valley 로만 열린다. 모뉴먼트 밸리 세션이 실제 주소에서 확인: 목록 6개 도시(valley 없음), valley로 열림, FUEL·GAS 12 mi, 바위산 카드 3, 회전초·트럭 나옴, 콘솔 오류·404 없음
- 0.109(2026-12-04): Kay 사막 대사(엔진 vr_*)와 연결 배포. 실제 주소 ?city=valley&vfx=1&hour=22에서 'Open range' 알림 아래 "Kay: Horses. Slow down, Kay." 확인, 오류 없음

## 공통 엔진 기능 연결 (2026-12-04, main 0.106 합친 뒤)

- city.js: `sky:'sun'`, `stars:true`, `fuel`(주유소 한 곳: 실제 주유소 자리 -110.2035, 37.0098, 이름은 지어낸 MESA STOP. Hard 한 통 25km, Easy 50km, mi 단위, 물 3병 $2, 견인 $120, 기름통 $15)
- style: `ground:'desert'`(groundMix 붉은 모래), `lights:'none'`, `lamps:false`, `skyline:false`, `peds:6`, `cars:8`(정수, 명·대), `racers:false`, `stalls:false`, `dirt:true`, `gravelSay`, `jobDist:4`, `fuelSign:'MESA STOP'`
- map.js `gravel`(엔진 자갈길 표준 [반폭, x0,z0,...]). 비포장 차도 16구간
- terrain.js: `python3 tools/nature/build_nature.py cities/valley --hz-only --ex 2.5 --dem 폴더`(Copernicus GLO-30 자동 받기, 1도 칸 4개 약 160MB). 하늘 먼 산만, 땅은 평평
- extras.js: 바위산 카드 셋(카메라에서 900m 앞, 실제 방향·올려본각 × 2.5, 시간에 따라 어두워짐, `window.__buttes`), MESA STOP 건물(주유기 지붕·흙벽 가게·GAS·EAT 네온·기둥 간판), 미니맵 아래 FUEL 막대 + `GAS N mi`
- 확인(2026-12-04, 헤드리스 크롬, 닉네임 ClaudeTest): 오류 없이 뜬다. 사막 바닥·사람 적음·가로등 없음·하늘 먼 산·연료 칸 GAS 3.9 mi 확인. 화면: docs/mockups/valley_trial_times.jpg(해 질 녘·밤·낮), valley_trial_v2.jpg(휴게소 앞, 공원 길)
- 지루함 끊기(2026-12-04, extras.js fxTick, 시안 v2 승인분): 회전초(25~45초마다 50m 앞을 가로질러 굴러감, 부딪히면 사라짐), 맞은편 대형 트럭(40~70초마다, 앞 350m가 차도일 때 맞은편 차로로 시속 90km. 중앙선 쪽 3m 안으로 스치면 바람에 밀리고 +$40), 밤 길가 말 두 마리(20시~5시, 60~100초마다, 길가 10m, 차도엔 안 들어옴). 시험 `?vfx=1`(곧바로 나옴), `window.__vfx`. 화면 docs/mockups/valley_trial_fx.jpg
- 2026-12-04 사용자 요청 반영: 사람은 공원 갈림길 마을에 2명만(peds:2, crowdOnly), 승용차 0대(cars:0), 큰길엔 맞은편 화물 트럭만 28~53초마다. 밤 길가 말은 밝은 털 + 눈빛, 내 차로 쪽 길가 70m 앞. 먼지 회오리(낮 9~18시), 녹색 거리 표지판(US-163 약 3km마다 양쪽 9곳, MEXICAN HAT·KAYENTA·GAS 마일, `window.__signs`), 라디오 칩(미니맵 아래, 누르면 켜짐, 잔잔한 화음, 90초마다 곡 이름). 동물·풀·길가 승용차와 여행자 두 명은 시안 docs/mockups/valley_wildlife.html(승인 전)
- 들판(시안 valley_wildlife 승인 2026-12-04, "전부 다 하기"): 세이지브러시 7000·유카 1500·작은 부채선인장 1000(인스턴스, 2/3은 길에서 4~60m), 소 무리 약 60마리, 까마귀 2, 낮에 길 건너는 코요테·산토끼(35~70초마다, 부딪히면 달아남). 갓길 승용차와 여행자 두 명(2~3분마다 180m 앞 내 차로 쪽 갓길, 비상등·사진·손 흔들기, `window.__stop`). 화면 docs/mockups/valley_trial_life.jpg
- 다듬기(2026-12-04): 덤불 색을 어둡게(멀리서 흰 돌처럼 보여서), 녹색 표지판 판이 안 보이던 것 고침(같은 줄의 // 설명이 뒤 코드를 지운 실수. extras.js 한 줄 코드 중간엔 /* */ 설명만 씀), 먼지 회오리 진하게. 화면으로 표지판(KAYENTA·GAS)·먼지 회오리 확인
- 2026-12-04 추가: 코요테·산토끼가 차에 닿으면 차 옆(먼 쪽)으로 달아남(카메라 앞을 안 지나게). 밤 말은 110m 앞에 나와 1.35배 크기, 눈빛 크게, 차도 끝 1.5m 밖. 시험값 window.__vfx.horses(거리)
- 차도가 바닥 무늬로 보이던 문제(docs/mockups/valley_bug_road.jpg): 원인은 21km 바닥 사각형 하나와 차도의 깊이 싸움. 어려운 일 세션이 엔진 genGround를 600m 칸으로 나눠 고침(0.121), 실제 주소에서 확인함
- 시험 메모: 이 환경에서 로컬 서버를 띄우는 명령이 권한에서 막혀, Playwright로 file:///…/index.html?city=valley를 열어 시험함
- Kay 사막 대사(엔진 LINES city_valley·vr_fuel·vr_gravel·vr_truck·vr_weed·vr_horse·vr_rocks, Dev아키텍트 세션이 넣음 2026-12-04): fuel.say·gravelSay·트럭·회전초·말 알림(TICK.kay)에 연결, 바위산이 앞 8km 안에 처음 보이면 vr_rocks 한 번
- 남은 것: 바위산 카드가 실제 사진만큼 또렷한지 휴대폰에서 확인 필요(먼 거리에선 작음), 미션 거리 jobDist 4가 적당한지, 마을 건물 모양(지금은 엔진 기본 건물), 하루 낮 화면에서 차도 끝이 모래로 덮여 보인 곳 1군데(시험 화면 가운데, 원인 미확인)

## 지도 시험판 (`?city=valley`, 작업 브랜치 monument-valley)

- 범위(2026-12-04 서쪽 넓힘): 경도 -110.215~-109.975, 위도 36.975~37.110(약 21.3km × 14.9km). 원점(-110.11, 37.03). US-163 공원 갈림길~북동쪽 구간, 공원 입구 길(Tribal Park Road), Valley Drive 일부, 마을 길
- 받기: `BOX=36.95,-110.22,37.12,-109.95 bash tools/seoul/fetch_osm.sh 받을파일.json` → `python3 tools/valley/build_osm_map.py 받을파일.json cities/valley`
- 결과(2026-12-04): 갈림길 95, 차도 104구간(달릴 수 있는 것 89), 자갈길 16구간(map.js gravel), 건물 168채(사막 마을이라 1~2층으로 짐작), map.js 36KB. 받을 때 범위 BOX=36.95,-110.25,37.12,-109.95
- 엔진은 고치지 않았다. index.html에는 도시 목록 `ALL`에 한 줄만 넣었다(test:1, hide:1, extras:1, terrain:1)
- 확인(2026-12-03, 헤드리스 크롬): 오류 없이 뜨고 US-163을 따라 달린다
- 2026-12-03 첫 시험판의 도시 같은 모습(보도 바닥, 도시 그림자, 행인, 가로등)은 2026-12-04 공통 엔진 기능으로 풀었다(위)

## 바위산 처리 (시안 docs/mockups/valley_buttes.html)

- 도구: `tools/valley/dem_horizon.py` (USGS 3DEP 1초 자료 n37w111·n38w111 → 보는 자리에서 방위 0.25도마다 지평선 올려본각 `horizon.json`, 실루엣 그림, 음영도). 공원 입구 길에서 본 결과는 `tools/valley/horizon_park_road.json`
- 알아낸 것: 실제 비율로는 바위산이 휴대폰 화면에서 아주 작다(2~10km 거리, 올려본각 1~3도). 30m 자료라 가는 기둥은 뭉툭하다
- 사용자가 B+C를 골랐다(2026-12-04, 위 '사용자가 정한 것')

## 시안

- `docs/mockups/monument_valley.html`: 앞 세션 첫 시안(1안 해 질 녘, 2안 별밤, 3안 외딴 휴게소)
- `docs/mockups/valley_scenes_v2.html`(+ .png): 고친 세 장면(2026-12-04 승인). 이름 VALLEY ROAD, 지루함 끊는 장치(마주 오는 트럭, 회전초, 녹색 거리 표지판, OPEN RANGE와 길가 말, 먼지 회오리, 라디오). 휴게소 카드·물·견인은 엔진 fuel로, 트럭·회전초·말은 extras.js로 됨. 먼지 회오리·녹색 거리 표지판·라디오는 아직
- `docs/mockups/valley_buttes.html`(+ .png): 바위산 A 실제 ×1, B 실제 ×3, C 손그림 비교

## 연료·휴게소

- 엔진 fuel을 쓴다(위 '공통 엔진 기능 연결'). 연료 난이도는 Easy가 기본이라 기름이 떨어져도 시속 20km로 굴러간다. 휴게소 긴장감(견인·걷기)은 Hard에서만 난다
