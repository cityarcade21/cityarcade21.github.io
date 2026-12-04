# 서울


원래 docs/HANDOFF.md에 있던 내용을 2026-12-04에 그대로 옮겼다. 이 주제를 고칠 때만 읽는다.

## 다른 도시 탐색: 서울 강남역 (2026-12-03, 시험판)

- 주소: `?city=seoul` (index.html `READY`에 넣음. 배포 전에는 작업 브랜치에만 있음). 저장 키 `ca-trip-seoul`
- 범위: 강남역 사거리를 원점으로 약 1.5km × 1.9km(경도 127.0205~127.0375, 위도 37.4895~37.5065). 맨해튼과 같은 꼴(칸 파일 없이 map.js 한 개, 253KB)
- 자료: OSM만 씀(ODbL, 출처 표시). 차도 990구간, 바리케이드 자리 96곳, 건물 3,551채
  - 거리 이름은 OSM `name:en`(차도의 약 75%에 있음). 이름 없는 길은 미니맵·표지판에 안 나온다
  - 건물 높이: 높이·층수가 있는 건물 740채(큰길가 고층은 대부분 있음). 나머지 2,811채는 짐작(아파트 12~22층, 그 밖은 넓이로 2~12층). 실제 층수를 넣으려면 국토부 GIS건물통합정보(브이월드에서만 받음)가 필요한데, 작업 환경에서 브이월드·juso·nsdi·overpass-api.de 연결이 끊긴다(네트워크 설정은 제한 없음. 사이트 쪽에서 막는 것으로 보임)
  - 받기: `bash tools/seoul/fetch_osm.sh 받을파일.json`(mail.ru Overpass 거울 서버) → `python3 tools/seoul/build_osm_map.py 받을파일.json cities/seoul`
  - 지하상가·지하 차도, 주차장 통로, 이름 없는 골목(service)은 뺐다
- city.js: 서울 시각(Asia/Seoul)·날씨, 광장·공원 끔, 명소 7곳(미니맵 이름표만: 강남역, 강남파이낸스센터, GT타워, 메리츠타워, 국기원, 어반하이브, 국립어린이청소년도서관). 회사 이름이 들어간 건물은 공개 전에 바꾸는 편이 안전
- 엔진에서 함께 고친 것(맨해튼 화면은 그대로): 이름 없는 길이 미니맵에 "undefined"로 나오던 것, 거리 이름 표지판 그림에 표지판에 실제로 쓰인 이름만 담기(서울 이름 339개를 다 담으면 그림 높이가 8192px로 휴대폰 한도를 넘음)
- 거리 모양(2026-12-03 사용자 승인): city.js `style`로 고른다(엔진 `STY`, ENGINE_PLAN 9단계). 서울 값: 1층 상점 간판 32종(편의점·치킨·떡볶이·PC방 등, 영어), 상점을 붙이는 건물 면과 차도 거리 14m(맨해튼 7m. 강남대로는 건물이 물러나 있음), 위층 간판(`floorSigns`, 층마다 불 켜진 간판: 치과·학원·필라테스 등), 파란 거리 이름판(`street:'blue'`), 길 위로 뻗은 가로형 4구 신호등(`lights:'bar'`), 맨해튼식 지하철 입구 없음(`subway:false`), 네온 글자. style이 없는 맨해튼·파리는 그대로
- 미니맵 거리 이름 겹침 방지(파리판에 있던 것)를 엔진에 넣었다(2026-12-03 승인). 맨해튼도 이름이 몰린 곳에서 조금 덜 나올 수 있다
- 파리 생성 스크립트: 2026-12-03(엔진 5·6단계)부터 경로만 바꾸므로 `ENGINE_BACK`은 없어졌다. 파리 전용 코드는 `cities/paris/extras.js`와 city.js `style`에 있다
- 위층 간판 다듬기(2026-12-03 사용자 승인, 시안 docs/mockups/seoul_signs_exits.html): city.js style `floorSignMaxH:35`(이보다 높은 건물과 유리 재질 건물엔 안 붙임), `floorSignChance:.85`, `floorSignSkip:.08`(층 건너뛰기), `floorSignVertical:.3`(면 끝 세로 간판). 엔진 FLOOR_SIGN
- 상점 붙이는 거리 고침: `shopReach`가 있으면 3m부터 그 거리까지 차례로 본다(엔진 facesRoadUpTo). 예전엔 14m 한 점만 봐서 좁은 골목은 길 건너 건물에 닿아 상점·간판이 하나도 안 붙었다. 맨해튼은 그대로(7m 한 점)
- 지하철 출구(2026-12-03 승인, 시안 B안): `cities/seoul/extras.js` init. OSM railway=subway_entrance 29곳(강남 12, 신논현 9, 역삼 8)에 번호대로. 회색 낮은 벽의 열린 계단 + 뒤쪽에 세운 표지판(노선 동그라미 2호선 초록·9호선 금색, 역 이름, 노란 EXIT 번호). 보도 위 1.4m 떨어진 자리로 옮기고 계단은 가까운 차도와 나란히. 시험용 window.__exits(자리와 이름), window.__scene
- 공원·광장·명소(2026-12-03 승인, 시안 docs/mockups/seoul_park_landmarks.html, 사용자가 "전부 다" 고름): 모두 `cities/seoul/extras.js`
  - 공원 14곳: OSM leisure=park(넓이 1000㎡ 이상, `python3 tools/seoul/park_list.py 받은파일.json`로 목록을 만들어 PARKS에 붙임). 잔디, 나무(인스턴스), 작은 공원엔 벤치·미끄럼틀·운동기구. 국기원 170m 안의 역삼공원 조각들은 빽빽한 숲 + 차도 쪽 돌담(30m마다 입구 기둥) + 가로등. 엔진 공원 기능(features.park)은 그대로 끔. 언덕(높낮이)은 차가 뚫고 지나가서 안 넣음. 돌담은 부딪힘 없음. 미니맵 이름 YEOKSAM PARK(city.js landmarks, big·park)
  - 강남역 미디어폴: 강남대로 보도, 역에서 260m 안, 40m마다 양쪽, 서로 20m 넘게 떨어뜨림(25개). 화면 광고는 3.5초마다 바뀐다(setInterval). 사람 몰림: city.js style `crowd:{lon,lat,r}`(엔진 TS_EDGES 중심, 없으면 예전처럼 타임스스퀘어)
  - 명소 모양: city.js landmarks의 `shape`. kuk 국기원(돌 기단, 붉은 기둥, 두 겹 기와지붕, CX.building), wave 물결 탑(층마다 긴 쪽으로 밀린 유리 층, CX.building), hive 흰 벽 동그란 구멍(CX.lmWall), dark 검은 유리 + 꼭대기 흰 띠(CX.lmWall + CX.landmark). wave·kuk은 엔진 1층 상점이 안 붙는다
  - 이름 바꿈(회사 이름 피하기): GT TOWER→WAVE TOWER, URBAN HIVE→HIVE BUILDING, MERITZ TOWER→STEP TOWER, GANGNAM FINANCE CENTER→FINANCE CENTER
- 부딪힘: 나무 줄기와 미디어폴은 걸을 때 막힌다(extras.js `CX.solids` [x,z,반지름] → 엔진 걷기 충돌 한 줄). 차는 원래 차도 밖으로 못 나가서 따로 안 넣음
- 남은 문제: 출구를 미션 목적지로 쓰기(아직 안 함), 출구·공원 돌담은 걸어서 통과, 건물 높이 대부분 짐작, 휴대폰 실기기 미확인

## 서울 한국 거리 모습 (2026-12-04)
- map.js `bcode`(bld와 같은 순서): 1 아파트, 2 업무·상업·호텔, 3 교회, 0 그 밖. `tools/seoul/build_osm_map.py`가 만든다.
- 엔진 새 STY: `floorSignFont`(층 간판 글꼴), `floorFilm`(창문 필름 글씨 꼬리말 목록), `floorSignStack`(세로 쌓은 글자 간판), `acUnits`(벽 실외기). 다른 도시는 안 쓰면 그대로.
- 엔진 CX.wallMat(b,h,X): 건물마다 벽 재질을 고를 수 있다(null이면 기본).
- 서울 extras.js "한국 거리": 아파트(흰 판상·발코니 줄·옆벽 단지 이름+동 번호), 40m 이상 파란 유리 업무 빌딩(옥상 회사 이름 상자, 가상 이름), 옥상 빨간 네온 십자가 86개(InstancedMesh, 빛 번짐). 확인용 `window.__kr`.

- 2026-12-04 고층 모양(시안 docs/mockups/seoul_towers_signs.html): city.js landmarks shape crown(스카이게이트)·steel(스틸타워)·step(랜드마크타워). extras.js TOWER: 벽은 업무 빌딩 유리(steel은 X자 철골 무늬, tiledMats), 꼭대기는 towerTop(), 안테나 깜빡임은 CX.tick. 간판 크기 키우기는 사용자가 고르지 않아 그대로.
- 2026-12-04 성능 측정(perf: 같은 조건 비교, 그래픽 카드 없는 클라우드라 숫자는 상대값): 서울 삼각형 43만(맨해튼 22만·파리 23만), 그중 공원 나무가 65%. 나무를 160m 칸 묶음 + 거리별 단순화/숨김으로 바꿔 약 20만.

## 지금 상태 요약 (2026-12-04 저녁, 0.111)
- 지도: 강남역 가운데 동서 1.5km × 남북 1.9km(약 2.8㎢), 건물 3,551동, 한꺼번에 만드는 방식(칸 불러오기 아님). 범위 W127.0205 E127.0375 S37.4895 N37.5065, 원점 127.0276·37.49795
- 명소 19곳(city.js landmarks): 미니맵 이름은 한글(mm), "near" 안내는 영어(n). 이름은 가상(회사 이름 금지). 지하상가는 noMap(미니맵에 안 씀)
- 고유 모양: dark 파이낸스센터, wave 물결타워, kuk 국기원, hive 벌집빌딩, crown 스카이게이트, steel 스틸타워, step 랜드마크타워
- 한국 거리 장식: 아파트 동 번호, 업무 빌딩 옥상 이름, 십자가 86개, 한글 간판·창문 글씨·세로 간판·실외기, 공원(PARKS)·미디어 기둥 25·지하철 출구 29
- 성능: 공원 나무를 160m 칸 묶음 + 거리별 단순화/숨김(CX.tick). 화면 삼각형 약 19만(맨해튼 22만·파리 23만과 비슷)
- 시험 도구: `tools/tests/cam_shot.js`(자유 카메라 장면), `tools/tests/perf.js`(성능 비교). 둘 다 Driver ID 창을 건너뛰고 통계 전송을 막는다
- 고르지 않은 것: 간판 1.5배(시안 seoul_towers_signs.html ②), 남은 명소 모양, 먼 건물 회색/숨김 손보기

## 가볍게 정리 (2026-12-04 밤, 사용자 요청)
- 공원(잔디·나무·소품)·강남역 미디어폴·지하철 출구 계단과 벽·거리 이름판(style.streetSigns:false)·역삼공원 명소를 뺐다. 출구는 기둥+표지판만, 29곳을 덩어리 2개로 합침
- tools/tests/weight.js 기준 그리기 호출 934→582(파리 568, 맨해튼 456), 텍스처 97→71MB, 한 프레임 JS 10.7→8.7ms
- 확장 범위 시안: docs/mockups/seoul_hannam_bridge.html(A·B안, 다리 모습, 끝 처리), seoul_hannam_c.html(사용자 제안 C안: 한남대교 다 건넌 곳~뱅뱅사거리, 진흥아파트사거리~국기원사거리, 약 4.1㎢)

## 다음 큰 일 후보: 한남대교까지 넓히기 (사용자 검토 중, 아직 시작 안 함)
- 강남역~신사역~한남대교~한남동, 강남대로 따라 남북 약 4.5km × 폭 1.5km(약 7㎢). 지금 방식으로는 무거워서 파리처럼 차 주변 칸만 불러오는 방식(map.js tile·tiles, 엔진 streamCity·pumpCity)으로 바꿔야 한다
- 할 일: OSM 다시 받기(tools/seoul/fetch_osm.sh 범위 넓힘) → 칸 나누기(tools/city 공통 도구) → 서울 extras의 "도시 전체가 있다" 전제(afterLandmarks·parks·media·exits·십자가 InstancedMesh)를 칸 단위로 → 한강 수면(엔진 MT.water, 파리 센강 방식)·다리(로포텐 도구 참고) → 명소·주유소·출구 자리 → 시험
- 어려운 점: 한남대교 양 끝 고가 램프(경부고속도로·강변북로·올림픽대로)는 단순화하거나 빼기, 다리 위에서 먼 경치가 비어 보임, 미션 거리 균형
- 시작 전에 넓힐 범위·다리 모습 시안(390×844 그림)을 먼저 보여 주고 승인받는다

## 확장 결정과 다음 순서 (2026-12-04 밤, 이 절부터 읽고 시작)
- 범위: D안(사용자 선택 1번) = 지금 지도 + 강남대로 따라 신사역·한남대교(다 건너 북단까지) + 논현로 따라 압구정역·동호대교(다 건너 옥수 북단까지) + 강 북쪽에서 두 다리 끝을 잇는 길(서빙고로 쪽). 약 11.2㎢. 시안 docs/mockups/seoul_hannam_d.html(다각형 좌표는 그 파일 GEO.D, 원점 127.0276·37.49795, 단위 m, x 동쪽·y 북쪽)
- 절충: 건물은 큰길(trunk·primary·secondary·tertiary)에서 100m 안만 넣는다. OSM 건물 수 지금 지도 2,503(100m 안 1,222) → D안 전부 7,854, 100m 안 4,111(지금의 약 1.6배). 이 정도면 칸 불러오기 없이 지금 방식(한꺼번에 만들기)으로 될 것으로 봄 → 지도 만든 뒤 tools/tests/weight.js·perf.js로 확인해 보고
- 되돌리기: 시작 전 상태를 브랜치 `claude/seoul-before-expand`(커밋 ed290ca, 태그는 저장소에 안 올라가서 브랜치로)에 남겨 두었다. 넓히기 작업은 새 브랜치 `claude/seoul-expand`에서 한다. 아니다 싶으면 그 브랜치를 버린다. 넓힌 지도에서 저장된 이어하기 자리가 옛 지도 밖이면 시작 자리로
- 아직 안 고른 것(시작 전에 번호로 묻기): 작업 시작 여부, 다리 모습(가로등만 / 옆면 빛 띠), 다리 끝 처리(램프 빼고 곧게 / 램프 1~2개). 시안 docs/mockups/seoul_hannam_bridge.html ②③④
- 순서: ① OSM 받기(tools/seoul/fetch_osm.sh, BOX 넓힘, mail.ru 거울) → 100m 거르기 → map.js 만들기(tools/seoul/build_osm_map.py) → 건물 수·무게 보고 ② 한강 수면(엔진 MT.water, 파리 센강 방식)·다리 2개·강 북쪽 연결 길(강변북로 고가는 빼기) ③ 명소·출구 기둥(신사·논현·압구정 등 추가)·시작 자리 → cities_smoke 시험
- 사용량: 단순 일(OSM 받기·목록·오류 시험)은 sonnet 하위 에이전트. 단계마다 이 절에 적고 /clear
- 이번 밤에 이미 한 것: 공원·미디어폴·출구 계단·거리 이름판 삭제(위 "가볍게 정리" 절)
