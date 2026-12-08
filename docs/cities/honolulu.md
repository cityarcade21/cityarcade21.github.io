# 호놀룰루 (탐색 중, 2026-12-05)

- 후보(OSM 자료 확인, 그림 docs/mockups/honolulu_osm_3areas.png):
  1. 와이키키~다이아몬드 헤드(약 5.2×5.0km): 건물 6,233채, 차도 약 1,160줄. 해변·운하(알라와이)·분화구 언덕. 실제 호텔 상호 많음(이름 바꿔야 함)
  2. 다운타운·차이나타운·항구(약 5.2×5.0km): 건물 6,778채, 차도 약 1,800줄. 바둑판 길·항구·펀치볼 분화구. 바다는 항구 쪽
  3. 동쪽 해안 하와이 카이~코코 분화구~마카푸우(약 6.7×6.7km): 건물 1,699채, 차도 약 470줄. 절벽 해안도로(72번), 자연 코스
- 실제 오른쪽 통행(규칙과 같음). 국기는 미국(맨해튼·모뉴먼트 밸리와 같음)
- 자료 받기: `BOX=21.250,-157.890,21.330,-157.790 bash tools/lofoten/fetch_osm.sh 파일.json`(시내 1·2), `BOX=21.255,-157.720,21.340,-157.645`(동쪽 해안)
- 2026-12-05 사용자 선택: 1번 와이키키~다이아몬드 헤드. 장면 시안 docs/mockups/honolulu.png(①). 지도 범위 확정은 "호놀룰루1" 세션에서. 그림 범위는 경도 -157.845~-157.795, 위도 21.250~21.295(약 5.2×5.0km, 건물 6,233채라 휴대폰 성능 확인 필요). 알라와이 운하·카피올라니 공원·다이아몬드 헤드 분화구·해안 도로(Kalakaua Ave, Diamond Head Rd)
- 2026-12-05 범위 후보 그림 docs/mockups/honolulu_range3.png(그리는 도구 tools/city/honolulu_range_map.py, OSM 자료는 BOX=21.250,-157.850,21.300,-157.790로 maps.mail.ru에서 받음): ① 넓게 경도 -157.843~-157.796·위도 21.252~21.291(4.9×4.3km, 건물 5,212채, 차도 893줄, 다이아몬드 헤드 둘레 도로 동쪽까지) ② 가운데 -157.842~-157.803·21.253~21.290(4.0×4.1km, 3,554채, 709줄) ③ ②와 같은 범위에서 운하 바깥 주택가 건물 빼기(2,413채). → 사용자 선택 ③(2026-12-05)

## 지도 만듦 (2026-12-05, 범위 ③)
- `python3 tools/honolulu/build_honolulu.py 받은파일.json cities/honolulu` (운하 바깥 건물 2,875채 빼기 → 공통 도구 → 해안선으로 바다). 결과: 차도 1,232구간, 건물 2,728채(높이 앎 460), 녹지 129, 물 15(운하 포함) + 바다, 칸 56개, 폴더 560KB
- 목록: index.html ALL에 `hide:1`(도시 고르기에 안 보임, `?city=honolulu`로만 열림). 시작 자리 와이키키 Kalākaua Avenue
- 확인: 열림·출발·거리 이름·현지 시각 OK(docs/mockups/honolulu_first_drive.png). 모양은 아직 맨해튼 기본(유리 고층·스테이크 가게 간판). 404 하나(카드 사진 img/cities/honolulu.jpg 없음으로 보임)
- 남은 일: 장면 시안 ①(docs/mockups/honolulu.png)처럼 모습 바꾸기(야자수·모래 해변·리조트 호텔·하와이 간판), 분화구 언덕(지형), 카드 사진, 휴대폰 확인
- 2026-12-05 모습 시안 docs/mockups/honolulu_look.html(.png): ① 흰 리조트 거리 ② 파스텔 리조트 거리. 카드 사진 후보 docs/mockups/honolulu_card_photos.html(.png) 1~4(위키미디어 공용). 사용자 선택 기다림

## 모습 적용 (2026-12-05, 사용자 선택: 시안 ① 흰 리조트 거리, 카드 사진 2번)
- 카드·로딩 사진: img/cities/honolulu.jpg·honolulu_ld.jpg ("View towards Diamond Head from Waikiki", Daniel Ramirez, CC BY 2.0, CREDITS.md)
- extras.js: 20m 넘는 건물 = 흰·크림 리조트 벽(층마다 발코니 줄), 낮은 건물 = 밝은 회벽 5색. 조명이 밝아 색에 .62를 곱함(안 하면 하얗게 날아감). 모래사장(map.js beach, OSM natural=beach 13곳, 지도 도구에서 BEACH=파일)은 모래색 바닥(y .02, 물 밑) + 색 파라솔(확인용 CITY_X.beachAt)
- 엔진(index.html) 추가: `style.palms` 켜면 가까운 가로수가 야자수(잎 8장, 높이 6~10m, 줄기 밝은 갈색), 가로수 심는 길 폭 기준 14m → 9m, 심는 비율 32% → 50%. 다른 도시는 그대로(전체 시험 10곳 OK)
- city.js: tanks:false(물탱크 없음), 가게·네온 이름 하와이식 영어(실제 상호 없음, SPAM은 상표라 MUSUBI)
- 적용 화면 docs/mockups/honolulu_applied.png. 아직: 분화구 언덕, 휴대폰 확인, 도시 고르기 공개(hide:1)
- 2026-12-05 해변 소품(승인 시안 docs/mockups/honolulu_beach_props.html, 사용자 선택 1): 파라솔 약 1,190개(처음 398개의 약 3배), 구조대 망루 18곳(바다 쪽, 250m 간격), 서핑보드 거치대 8곳(길가 쪽, 120m 간격). 확인용 CITY_X.towerAt·rackAt. 모래사장이 보도까지 덮은 곳은 파라솔이 보도 위에 설 때가 있음
- 2026-12-05 도시 고르기에 BETA 공개(hide:1 뺌), 배포 세션에 요청

## 다이아몬드 헤드 분화구 언덕 (2026-12-05, 사용자 선택 시안 docs/mockups/honolulu_crater.html ② 높이 1.5배)
- 도구 `python3 tools/honolulu/add_terrain.py 지형.tif cities/honolulu`(지형.tif = Copernicus GLO-30 N21 W158, 받는 주소는 파일 맨 위). map.js에 terrain을 넣는다. **지도를 다시 만들면(build_honolulu.py) 이것도 다시 돌린다**
- 분화구 둘레 사각형(경도 -157.8225~-157.7905, 위도 21.250~21.283, 32m 칸 104×115)만. 지도 동쪽 끝(-157.803) 바깥 절반은 차가 못 가는 풍경. 높이 1.5배(최고 약 306m), 안쪽 오목 그대로
- 차도·건물 8m 안은 평평, 60m까지 서서히. 분화구 중심에서 1,200~1,500m 사이에서 0으로 줄이고 5m 아래는 버림(GLO-30은 나무·건물 높이도 들어 있어 시내에 혹이 생겼음)
- extras.js craterBuild(로포텐 terrainBuild 방식, 자체 공기 원근, 카메라 far 6000), 확인용 CITY_X.hAt(x,z). 출처 표시 city.js credit에 Copernicus 추가
- 확인 화면 docs/mockups/honolulu_crater_applied.png(Monsarrat Ave 게임 화면), honolulu_crater_street.png. 전체 시험 11곳 OK
- 0.180 배포, 실제 주소에서 언덕 보임 확인(docs/mockups/honolulu_crater_live.png). 아직: 휴대폰 성능 확인
- 다듬기 시안 docs/mockups/honolulu_crater_tune.html(봉우리 ①~③, 남쪽 비탈 ①~③). 남쪽 비탈 벽은 비탈 중턱 외딴 건물 둘레를 깎아 생긴 구덩이(71도). 도구 옵션 SMOOTH·SLOPE·HILLB(1이면 외딴 건물 10채 뺌, 기본 0). 사용자 선택 기다림
- 2026-12-05 다듬기 사용자 선택: 봉우리 ① 그대로, 비탈 ② 외딴 건물 10채 빼기(HILLB 기본 1, tiles에서 지움). 함께 고친 문제: 지형 32m 칸 세모가 차도 위를 최대 4.8m 덮었음(0.180) → 차도 가장자리 40m까지 평평(ROADFLAT), 길·보도 위 지형 0곳 확인. 확인 화면 docs/mockups/honolulu_crater_south.png

## 길 넓히기 (2026-12-06 사용자 요청: 차가 한 대밖에 못 지나감)
- `python3 tools/honolulu/widen_roads.py cities/honolulu`: 양방향 길 최소 10m, 일방통행 최소 8m(공통 도구는 동네 길 6~7m). 1,298구간 중 892구간 넓힘. 넓힌 길 안으로 들어간 건물 꼭짓점 84개는 길 가장자리 밖으로 밀어냄. 지도를 다시 만들면 build_honolulu.py → widen_roads.py → add_terrain.py 순서
- 9m 넘는 길이 늘어 야자수도 늘었음(엔진 style.palms 기준). 화면 안 삼각형 17.5만 → 16.4만으로 성능 차이 없음. 전후 화면 docs/mockups/honolulu_narrow_before.png, honolulu_wide_roads.png
