# 모뉴먼트 밸리(게임 안 이름 VALLEY ROAD) 작업 노트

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

## 지도 시험판 (`?city=valley`, 작업 브랜치 monument-valley)

- 범위: 경도 -110.185~-109.975, 위도 36.975~37.110(약 18.7km × 14.9km). 원점(-110.11, 37.03). US-163 공원 갈림길~북동쪽 구간, 공원 입구 길(Tribal Park Road), Valley Drive 일부, 마을 길
- 받기: `BOX=36.95,-110.22,37.12,-109.95 bash tools/seoul/fetch_osm.sh 받을파일.json` → `python3 tools/valley/build_osm_map.py 받을파일.json cities/valley`
- 결과: 갈림길 79, 차도 86구간(달릴 수 있는 것 74), 비포장 22구간(`CITY_MAP.unpaved`에 번호만 담음. 엔진 노면 표준이 정해지면 그 꼴로 옮김), 건물 94채(사막 마을이라 1~2층으로 짐작), map.js 21KB
- 엔진은 고치지 않았다. index.html에는 도시 목록 `ALL`에 한 줄만 넣었다(test:1이라 도시 고르기 화면에 시험판으로 보인다. 배포 전에 감출지는 배포 때 정한다)
- 확인(2026-12-03, 헤드리스 크롬): 오류 없이 뜨고 US-163을 따라 달린다
- 아직 도시처럼 보이는 것(엔진 기능 필요, Dev아키텍트 세션에 요청): 바닥이 보도 타일, 하늘 아래 도시 건물 그림자, 행인이 많음, 가로등, 차가 많아 막힘, 먼 바위산 없음, 미션 목적지가 수 km 떨어질 수 있음

## 바위산 처리 (시안 docs/mockups/valley_buttes.html)

- 도구: `tools/valley/dem_horizon.py` (USGS 3DEP 1초 자료 n37w111·n38w111 → 보는 자리에서 방위 0.25도마다 지평선 올려본각 `horizon.json`, 실루엣 그림, 음영도). 공원 입구 길에서 본 결과는 `tools/valley/horizon_park_road.json`
- 알아낸 것: 실제 비율로는 바위산이 휴대폰 화면에서 아주 작다(2~10km 거리, 올려본각 1~3도). 30m 자료라 가는 기둥은 뭉툭하다
- 추천: 먼 산줄기·메사는 실제 자료로 만든 하늘 그림(높이 2~3배), 이름 있는 바위산 셋(West/East Mitten, Merrick)은 손으로 그린 또렷한 모양을 실제 자리에. NATURE_PLAN 4번 "먼 산 두 층"과 같은 방식. 사용자가 아직 고르지 않음

## 시안

- `docs/mockups/monument_valley.html`: 앞 세션 첫 시안(1안 해 질 녘, 2안 별밤, 3안 외딴 휴게소)
- `docs/mockups/valley_scenes_v2.html`(+ .png): 고친 세 장면. 이름 VALLEY ROAD, 지루함 끊는 장치(마주 오는 트럭, 회전초, 녹색 거리 표지판, OPEN RANGE와 길가 말, 먼지 회오리, 라디오). 사용자가 아직 승인하지 않음
- `docs/mockups/valley_buttes.html`(+ .png): 바위산 A 실제 ×1, B 실제 ×3, C 손그림 비교

## 연료·휴게소

- 따로 설계하지 않는다. 공통 기능 10번(엘 찰텐 `CX.fuel`을 엔진 표준으로)을 쓴다. 모뉴먼트 밸리에 필요한 점은 Dev아키텍트 세션에 보냈다: 긴 무급유 구간(다음 주유소까지 남은 거리 표시), 휴게소에서 기름과 물을 고르는 일, 기름이 떨어지면 차가 서는 위험
