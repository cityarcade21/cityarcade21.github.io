# 잠실 (석촌호수)

2026-12-05 시작. 주소 `?city=jamsil`. 같은 날 사용자 선택으로 도시 고르기에 BETA 공개. 저장 키 jamsil-best·jd-resume

## 사용자가 정한 것 (2026-12-05)
- 새 도시 "잠실"로 따로 만든다(서울 강남 지도에 붙이지 않음)
- 호수 산책로 높이: 먼저 평평하게 두고 난간·계단 모양만. 실제처럼 낮은 산책로(엔진 수정, Fable 세션)는 나중에 따로
- 실제 상호는 쓰지 않는다: 롯데월드타워 → SKY NEEDLE TOWER(스카이니들타워), 매직아일랜드 → CASTLE ISLAND(캐슬아일랜드). 역 이름은 실제 지명

## 만든 방법
- 자료(OSM, mail.ru Overpass 거울): 차도·건물 `BOX=37.4975,127.0890,37.5205,127.1170 bash tools/seoul/fetch_osm.sh raw.json`, 호수+걷는 길 `relation(9856886); way[highway~footway|steps|path|pedestrian|cycleway](37.5040,127.0960,37.5140,127.1120); out geom;` → lw.json, 관계로 된 건물 `relation["building"](같은 BOX); out geom;` → rel.json
- 지도: `BREL=rel.json RIVER=lw.json python3 tools/jamsil/build_osm_map.py raw.json cities/jamsil` (서울 도구를 고친 것. 원점 석촌호수 가운데 127.1035,37.5095, 범위 동서 2km × 남북 1.9km 사각형)
  - 롯데월드타워는 OSM에서 type=building 관계(층마다 줄어드는 고리 5개). 가장 큰 고리 하나만 넣음(높이 555m). 줄어드는 모양은 extras.js에서 할 일
  - 호수: 바깥 고리 1개(동호·서호가 이어진 하나) + 섬 고리 2개(섬 위 건물은 남김). 다리로 자를 곳 없음
  - map.js `walk`: 호수 둘레 60m 안 걷는 길 121개 [종류(0 보행로·1 계단·2 자전거길, +10 다리), x,z,...]. 아직 그리지 않음
- city.js·extras.js: 서울 것을 복사(한글 간판·아파트·업무 빌딩 모양 그대로). extras.js의 지하철 출구는 잠실·석촌·석촌고분·송파나루·몽촌토성·송파역 37곳(OSM). 강남 방향 표지판·버스정류장은 비움
- 결과: 차도 1,151구간, 건물 2,081채(높이 아는 것 537), map.js 190KB

## 석촌호수 모양 (2026-12-05, 시안 docs/mockups/jamsil_lake.html, 사용자 "5 전부 다 하기")
- extras.js 끝 "석촌호수" 구역. 호숫가: 물가를 2m마다 찍어 땅 쪽으로 차도·건물에 닿기 전까지(최대 7m) 벽돌 길, 0~0.7m 돌 테두리, 0.35m 난간(1m·0.5m 두 줄), 14m마다 벚나무(5m 넘게 넓을 때), 30m마다 가로등. 계단 31곳(OSM 계단 자리, 낮은 단 4개, 모양만). 확인용 window.__lake
- 타워(city.js shape:'needle'): 지도 윤곽을 36층으로 위로 갈수록 0.26배까지 좁힘 + 꼭대기 뿔 4개 + 깜빡이는 불. 이름 SKY NEEDLE TOWER
- 캐슬아일랜드: 큰 섬 잔디 + 크림색 성(빨간 지붕, 사용자가 파랑 대신 바꾼 안을 고름) + 대관람차 + 섬 다리(OSM 다리 길). 섬 위 OSM 건물 21채는 지도에서 뺌(상자 빌딩으로 나와 성을 가림)
- 지도 도구 고침: 송파대로 밑 물길(실제는 땅 밑)이 차도 위로 보여서 차도 폭+4.5m로 호수를 잘라 동호·서호 두 조각으로(섬 고리는 다시 붙임). 같은 윤곽 두 번(타워)은 높은 것만
- 적용 화면: docs/mockups/jamsil_applied_tower.png, jamsil_applied_island.png
- 카드 사진: img/cities/jamsil.jpg·jamsil_ld.jpg (Commons "Lotte World day view 5", kallerna, CC BY-SA 4.0, CREDITS.md)

## 남은 일
- 송파대로·잠실로 사이 넓은 아스팔트 위에 벽돌 조각·나무 하나가 올라간 곳이 있음(차도 판정 밖 자리). 휴대폰 확인 못 함
- 방향 표지판·버스정류장 자리, 명소 더하기
- 낮은 산책로: 2026-12-05 사용자가 3m(시안 jamsil_lowwalk.html ①, 계단 15단, 차는 위쪽 길만·산책로는 걸어서만)를 고름. 엔진 수정이라 Fable 세션에 넘김. 깊이는 값 하나로 바꿀 수 있게 해 달라고 함
- 캐슬아일랜드 걸어서 들어가기(2026-12-05 사용자 선택 1번): 차에서 내려 섬 다리를 건너 성 앞 광장까지 걷고, 성 앞을 미션 목적지로. Fable 세션의 낮은 산책로 작업이 끝난 뒤에 시작(같은 자리라 겹침 방지). 성 안·실내 놀이공원(따로 페이지)과 게임 입구는 사용자가 고르지 않음
