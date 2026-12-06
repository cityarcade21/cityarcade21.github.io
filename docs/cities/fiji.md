# 피지 (시험판 작업 중, 2026-12-05)

- 구역: 비치레부섬 남쪽 코럴 코스트 중 시가토카 읍내~시가토카 강 하구(모래언덕)~코로토고 해안도로. 사용자 선택(시안 → OSM 비교 → A안).
- 범위(2026-12-05 사용자 확정, 1번): 경도 177.49~177.56, 위도 -18.185~-18.135(약 7.4×5.5km). 읍내 건물 약 1,000채, 동네 길 130여 줄, 퀸스 로드(trunk), 시가토카 강 다리, 강 하구 모래언덕(natural=sand/beach), 주유소 3곳(실제 상표 안 씀).
- 자료 받기: `BOX=-18.30,177.45,-18.08,178.10 bash tools/lofoten/fetch_osm.sh 파일.json`(해안선 포함). 강·모래는 이 스크립트에 없어 `waterway`, `natural=water|sand|beach|wetland`를 따로 받아야 함(만들 때 fetch 스크립트에 더할 것).
- 비교 그림: `docs/mockups/fiji.png`(장면 시안), `fiji_osm_3areas.png`(A 시가토카 / B 코롤레부 / C 퍼시픽 하버), `fiji_osm_sigatoka.png`(강·모래언덕·범위 상자).
- 걱정: 실제는 왼쪽 통행이지만 게임 규칙대로 오른쪽. 국기 FJ 새로 그려야 함. 바다가 범위 남쪽에만 있음.

## 지도 (2026-12-05, "새로운도시2" 세션)

- 만들기: `bash tools/fiji/fetch_osm.sh 받은.json` → `python3 tools/fiji/build_fiji.py 받은.json cities/fiji` → `python3 tools/nature/build_nature.py cities/fiji --dem <폴더> --hz-km 30 --pal '{"kinds":["#4f8a3a","#7a6a4a","#e6d3a0","#1fa0c0"]}'`
- 결과: 길 340(차도 329, 자갈길 47), 건물 2,212채(차도에 걸친 49채 뺌, 높이 모르는 집 1~2층), 강·연못 4, 바다(해안선 → 범위 둘레 2km), 모래·해변 6조각(nat.beach), map.js 214KB, terrain.js 302KB(지형 최고 186m, 지평선 최고 4.5도)
- 원점 177.5080,-18.1420(읍내). 시작: 읍내 서남쪽 Queens Road, 읍내·강 다리 쪽을 보고 출발. 명소 7곳(SIGATOKA, MARKET, BRIDGE, SAND DUNES, KULUKULU, OLOSARA, KOROTOGO)
- 공통 도구 고침: `tools/nature/build_nature.py`가 모래(nat.beach)를 물 다음에 칠하게 함(바다 고리의 땅 구멍이 모래를 덮어 모래가 0칸이던 것). 비크·로포텐은 자기 도구를 써서 영향 없음
- 도시 목록 `ALL`에 `test:1, terrain:1`로 넣음(숨김 시험판). 국기 FJ는 단순화한 그림(하늘색 바탕·유니언 잭·방패)
- 자동 시험: 열림·출발·시속 115km·거리 이름 OK. 도시 카드 사진(img/cities/fiji.jpg, fiji_ld.jpg)이 아직 없어 404
- 카드 사진(2026-12-06 사용자 선택): 센티넬-2 위성 사진(구름 없는 날들의 가운데 값, 밝기만 올림) + 시가토카 분홍 점·글자. 시안 `docs/mockups/fiji_card_photos4.html` 3번. 거리 사진(1)·항공 사진(2)·NASA MODIS(3)는 사용자가 넘김("그림 같음", "바다색 이상함"). 만든 도구: `tools/fiji/sat_card.py`(earth-search STAC → 칸마다 TCI 12장 중앙값 → 100m → 밝기·자르기·표시)

## 모양·미션 (2026-12-06)

- 모양: 시안 `docs/mockups/fiji_look.html` 5번(구역별) 사용자 선택 → `cities/fiji/extras.js`
  - 읍내(시가토카 둘레 550m): 콘크리트 상가 벽(크림·노랑·산호), 평지붕, 상점·차양·간판(가짜 상호, city.js style.shops), 베이지 포장 원판
  - 바닷가(바다 테두리 350m 안): 판자벽 나무집, 짙은 갈색 높은 지붕(엔진 망사르 지붕), 모래(map.js nat.beach)
  - 그 밖: 분홍·노랑·민트·하늘·흰 벽 + 빨강·초록·파랑·회색 양철 지붕(낮은 망사르), 상점 없음(b.noShop)
  - 가로수 야자수(style.palms), 아스팔트 따뜻한 회색(CX.asphaltTex), 바닥 풀+붉은 흙 얼룩(CX.walkTex + 범위 전체 풀밭 판)
  - 고친 것: 엔진 바닥이 비는 곳에 어두운 밑판(보랏빛)이 보여 범위 전체 풀밭 판을 높이 0에 깊이를 뒤로 밀어 깔았다. 땅 그물도 같은 보랏빛 문제라 terrain.js를 하늘 지평선만(`--hz-only`)으로 다시 만듦(가까운 언덕은 안 보임, 2KB)
- 미션 4개(사용자 선택 5번 = 전부): 모래언덕 관광객(dunes, ride), 사탕수수 일꾼(cane, ride), 시장 과일 배달(fruit, delivery), 카바 손님(kava, ride, 마을 예절을 존중하는 말투)
- 미션 끝까지 시험: `node tools/tests/fiji_missions.js [주소]` (차를 순간 이동해 태우기→내리기, 출발·도착이 city.js 자리에서 130m 안, 돈이 느는지). 2026-12-06 로컬 4개 모두 OK
- 남은 것: 실제 휴대폰 확인, 늦은 오후 해가 낮을 때 읍내 포장이 보랏빛으로 보임
- 보랏빛 바닥(2026-12-06): 원인은 엔진 밑판(6km 통판)의 깊이 오차. 어려운 일 4 세션이 밑판을 잘게 나눠 고침(0.192, 모든 도시 공통). 실제 주소에서 시작 지점 3번 모두 초록, 미션 시험 OK 확인. 땅 그물은 아직 꺼 둠(다시 켤 때 풀밭 판을 -0.05쯤으로)
