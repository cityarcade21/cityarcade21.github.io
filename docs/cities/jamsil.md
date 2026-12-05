# 잠실 (석촌호수)

2026-12-05 시작. 주소 `?city=jamsil`. 도시 목록에는 아직 숨김(`hide:1`). 저장 키 jamsil-best·jd-resume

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

## 남은 일
- 호수 둘레 모양(산책로·난간·계단·나무), 타워 모양, 섬 성 모양: 시안 먼저
- 도시 카드 사진(img/cities/jamsil.jpg, jamsil_ld.jpg) 없음 → 불러오기 화면에서 404 하나(시험에서 FAIL로 나옴)
- 방향 표지판·버스정류장 자리, 명소 더하기
