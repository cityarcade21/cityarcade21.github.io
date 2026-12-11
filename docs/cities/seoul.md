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
- ① 끝(2026-12-04, 브랜치 claude/seoul-expand): OSM 받음(BOX 37.4885,127.0015,37.5475,127.0385, 11.5MB, 작업 폴더 밖 임시 파일이라 다음 세션엔 다시 받아야 함). build_osm_map.py를 D안 다각형(POLY, map.js `poly`에도 넣음)·큰길 100m 거르기(BLD_NEAR, 0이면 안 거름)로 고침. 결과: 건물 3,673채(100m 밖 4,050채 뺌, 다 넣으면 7,723), 길 3,400(차도 3,228, 경계 토막 172), map.js 419KB(옛 267KB). 주의: 100m 거르기가 옛 강남역 구역에도 적용돼 그 안 골목 건물이 줄었다
- ① 시험: cities_smoke 6개 도시 모두 OK(서울 불러오기 5.5초). 무게(옛→새, 소프트웨어 그리기라 비교용): 프레임당 그리기 523→402, 삼각형 150k→122k, JS 프레임 8.0→7.5ms(화면 양은 오히려 줄었음), 대신 지오메트리 메모리 57.8→137.2MB, 메시 3,959→7,341, 장면 준비 3.6→5.4초. 휴대폰 부담은 메모리와 처음 불러오기
- ② 전에 알아 둘 것: 엔진 바리케이드(index.html 1556줄 근처)는 사각형 box 경계에서만 세운다 → 다각형 경계에서 끊긴 길 172곳엔 바리케이드가 없고 보이지 않는 벽처럼 멈춘다. 다리 램프(trunk_link 등)는 아직 그대로 들어가 있음 → ②에서 뺀다. 한강 수면은 아직 없음(natural=water 15개 받아 둠)
- 고른 것(2026-12-04, 사용자 "1 1 2"): 다리 모습 = 가로등만(실제처럼, 빛 띠 없음), 다리 끝 = 램프 모두 빼고 곧게(강남대로→한남대교→한남대로, 논현로→동호대교→북단), 옛 지도(강남역 구역, DPOLY_M 앞쪽 사각형 x -626~874, y -940~946) 안은 100m 거르기를 하지 않고 건물을 전부 되살린다
- ②③ 끝(2026-12-04, 브랜치 claude/seoul-expand): build_osm_map.py에 더함 — 옛 지도 안은 100m 거르기 안 함(건물 4,954채), 넓힌 곳의 램프(_link)·강변북로·올림픽대로·경부고속도로·내부순환로·'고가' 빼기(259개), 떨어져 나간 길 조각 지우기(38), 한강(RIVER=OSM rel 한강 out geom 파일, box+300m로 자름) + 다리 자리(한남대로·동호로 다리 점들의 주성분 방향, 폭 53m·43m)는 물을 띠로 잘라 냄(물이 길을 덮지 않게, 다리는 평평한 길로 보임), 물 위 건물 빼기. 받는 법: BOX=37.4885,127.0015,37.5475,127.0385 fetch_osm.sh + 한강 관계 `rel["natural"="water"](BOX);out geom;`을 river.json으로 → `RIVER=river.json python3 tools/seoul/build_osm_map.py raw.json cities/seoul`
- 엔진(index.html 바리케이드): MT.poly가 있으면 차도와 바깥 토막이 만나는 자리마다 토막 방향으로 바리케이드(barricadeD, 아무 방향). 화면으로는 아직 못 봄
- extras.js 출구: 언주(9)·논현(7)·학동(7)·신사(3)·압구정(3)·옥수(3) 49곳 추가(놓인 곳 76/78), 표지판 그림 40개 넘으면 세로 2048. city.js 명소: 6개 역·가로수길·한남대교·동호대교(big)
- 무게: 그리기 370/프레임, 삼각형 128k, JS 7.5ms, 메시 7,714, 지오메트리 146.8MB(옛 지도 57.8MB의 2.5배), 서울 불러오기 6.6초. 다리 난간·옆면은 없음(가로등은 엔진 기본 간격)
- 남은 것: 실제 휴대폰 확인, 바리케이드 화면 확인, 다리 난간(시안 ②에는 있음) 여부, 배포 여부
- 메모리 줄이기(2026-12-04, Fable 세션, 브랜치 claude/seoul-memory, 화면 그대로): 엔진의 "한 덩어리로 합치기"(index.html `needUV`·`freeCPU` 근처)에서 ① 같은 꼭짓점을 한 번만 담고 인덱스로 가리킴 ② 법선을 16비트로 ③ 그림 없는 단색 재질은 uv 생략 ④ 그래픽 카드로 보낸 뒤 JS 쪽 사본 버림(그래픽 초기화 땐 원래 새로 불러오므로 안전). 서울 지오메트리 146.8→70.2MB(그래픽 카드 쪽), JS 쪽 사본은 화면에 한 번 나온 덩어리부터 0이 됨(전엔 146.8MB가 양쪽에 다 있었음). 건물 벽 48→32.9MB, 신호등 전구 4색 39→8MB. 불러오는 동안 임시 JS 메모리 892→548MB, 불러오기 시간은 그대로(약 10초, 시험 기계 기준), 그리기 횟수·삼각형 수 같음. 모든 도시에 적용됨(cities_smoke 6도시 OK). weight.js는 geoMB(그래픽 카드)·geoCpuMB(JS 사본)를 따로 보여 줌
- 더 줄일 여지(안 함): 화면 그대로 = 바닥 차선·횡단보도·연석(약 15MB, flatMesh는 합치기를 안 거침), 텍스처 78.6MB. 화면이 바뀌는 것(건물 수·모양)은 사용자 결정
- 다리 난간·가운데 분리대(2026-12-04, 시안 ②): build_osm_map.py가 map.js `bridges`([tx,tz,c0,c1,cm,s0,s1], 0.1m)를 내고 extras.js init이 콘크리트 난간(높이 1m) 양쪽과 분리대(0.8m)를 한 덩어리로 세운다. 바리케이드는 화면으로 확인함(ROAD CLOSED 판·줄무늬). 주의: 메모리 줄이기 뒤로 cam_shot.js는 게임 렌더러 window.__R로 찍어야 합친 물체가 보인다(고쳐 둠)
- 바닥 덩어리 메모리 줄이기(2026-12-04, 브랜치 claude/seoul-flatmerge, 화면 그대로, 모든 도시): 엔진 flatMesh(길·인도·차선·횡단보도·연석)도 같은 꼭짓점 한 번만(인덱스)·법선 8비트·단색 재질 uv 생략·선 재질(MeshBasic) 법선 생략·올린 뒤 JS 사본 버리기. 서울 지오메트리 70.5→53.4MB, JS 사본 66.8→48.9MB. needUV·freeCPU는 전역 함수로 옮김. cities_smoke 7도시 OK, 강남역 전후 화면 같음(사람만 다름)
- 길 위 방향 표지판(2026-12-04 사용자 선택 ①): 한글+영어 함께(실제 서울처럼). 큰 교차로 6곳에만, cities/seoul/extras.js GAN. 거리 이름판(streetSigns)은 메모리 +42MB라 계속 끔
- 중앙 버스정류장(2026-12-05 사용자 승인: 시안 A, 버스·이름판 빼고): extras.js init, 강남대로 4곳. 자리는 역에서 40m부터 앞뒤로 찾고 갈림길·방향 표지판에서 떨어진 곳. 차가 부딪힐 상자 CX.carBoxes [x,z,반길이,반폭,각도]. 엔진 차 충돌은 Fable 세션에 넘김(window.__busStops로 자리 확인)
- 사람 많은 길(2026-12-08 사용자 요청): city.js style.crowd를 원 5개 목록(서초사옥·강남역·중간 2곳·신논현역)으로, peds 120, crowdShare .7. 80m 안 행인 수(전→후): 중간 35→81, 강남역 81→112, 신논현 48→103
- 강남대로 명소 3곳(2026-12-08 사용자 승인 시안 docs/mockups/seoul_gangnam4.html ①②③ A안): OSM에서 묶음 건물(relation)은 build_osm_map.py가 빼먹어서 서초사옥 B·C동, 신논현 벽돌 쌍둥이 탑(교보타워 자리)이 지도에 없었다 → tools/seoul/add_lm_blds.py로 map.js에 넣음(bcode 4 서초사옥, 5 벽돌 탑, 6 탑 사이 유리). 지도를 다시 만들면 이 도구를 다시 돌려야 한다. 모양은 extras.js 끝 lmBuild(CX.building 감쌈). 강남역 전광판(CX.wallMat로 역 150m 안 28m 넘는 건물을 모아 사분면마다 역을 보는 벽, 가까운 3곳)·출구 유리 지붕(CX.init 뒤, GANGNAM 출구 12곳). 이름은 회사 이름 대신 SEOCHO TOWERS/서초사옥, BRICK TWIN TOWER/벽돌타워
- ④ "구멍 뚫린 빌딩"은 게임의 HIVE BUILDING = 실제 어반하이브(동그란 구멍). 처음 시안 ④는 부티크모나코(네모 구멍) 모습으로 잘못 그려서 다시 물음
- 구멍 빌딩 둘 다(2026-12-08 사용자 요청): 어반하이브 = extras.js hiveBuild(안쪽 유리 몸통 + 0.8m 밖 두께 0.6m 겉벽, 구멍 하나짜리 조각을 복사해 붙임 — 통째로 구멍 수백 개를 계산하면 불러오기 +1.2초였음), 부띠크모나코 자리 = map.js bcode 7(add_lm_blds.py, 117m, 조각 5개 지움) + lmBuild 7(흰 겉벽 5m 깊이에 2~3개씩 네모 구멍, 구멍 바닥 나무, 안쪽 따뜻한 빛)

## seoul2 세션 끝(2026-12-08) → seoul3로 넘김
- 배포됨: 0.290 강남대로 행인(crowd 목록·crowdShare), 0.292 강남역 전광판·출구 유리 지붕·서초사옥 3동·신논현 벽돌 탑, 0.294 어반하이브 입체 구멍·정원타워(부띠크모나코 자리). STEP TOWER 검은 유리(시안 seoul_step_tower 1번)는 배포 요청함(커밋 8d40940) → `git fetch origin main` 후 CHANGELOG로 확인
- 고를 차례(사용자 답 기다림): 먼 탑 실루엣 3개(롯데월드타워 동쪽 7km·N서울타워 남산 북쪽 7km·63빌딩 서쪽 9km) 시안 docs/mockups/seoul_far_towers.html 1(단색)·2(+빨간 항공 불·꼭대기 빛)·3(+실제 색). 추천 3번. 세계 좌표(원점 127.0276·37.49795, kx 88316, ky 110574): 롯데 37.5126,127.1025 → x≈6615 z≈-1622, N타워 37.5512,126.9882 → x≈-3480 z≈-5933(남산 262m 위 탑 236m), 63 37.5198,126.9402 → x≈-7719 z≈-2453. 만들 곳: cities/seoul/extras.js(먼 물체, 카메라 먼 거리·안개 확인 필요, 엔진 XAPI.addFar 참고)
- 고르지 않은 것(하지 않음): 거리 풍경 시안 docs/mockups/seoul_street_life.html(동호대교 지하철, 빨간 버스, 주황 택시, 배달 오토바이, 북한산·관악산). 버스·택시·오토바이는 엔진 차량 코드라 하게 되면 Fable 세션
- 도구: tools/seoul/add_lm_blds.py(OSM 묶음 건물이라 빠졌던 명소를 map.js에 넣음, 지도를 다시 만들면 다시 돌림), tools/tests/cam_shot.js(선수 고르기 화면 넘기기 고침, 정보에 gn·can)

## seoul3(2026-12-08)
- 먼 탑 3개 만듦(시안 seoul_far_towers 3번, 사용자가 seoul2 대화에서 고름): cities/seoul/extras.js 끝. 안개 밖이라 매 프레임 카메라에서 진짜 방향 1000m에 두고 크기를 거리 비율×1.5로. 하늘(renderOrder -1) 바로 다음(-0.9, 깊이 안 씀)에 그려 건물·땅이 덮는다. 주의: 묶음(Group)에 renderOrder를 주면 하늘보다 먼저 그려져 하늘에 덮인다 → 자식에만 준다. 시험용 창: window.__farT
- 강남역 5번 출구 도넛 가게(시안 seoul_dunkin 2번): extras.js function dunkin. 출구에서 가장 가까운 건물 벽(map bld)에 붙임. inBuilding은 init 때 비어 있어 못 씀(첫 프레임에 만들어도 안 됨) → 지도 bld를 직접 본다. 간판은 엔진 1층 선반(4m) 위 4.8m
- 강남대로 가게 3곳(지오다노·파이브가이즈·CGV, 시안 seoul_cgv_giordano 2번·seoul_fiveguys 2번): extras.js function shops3·roadEdge(주소 좌표 가까운 건물의 강남대로 쪽 벽). 효봉빌딩(OSM relation 7718465)은 지도에 빠져 있어 tools/seoul/add_hyobong.py로 넣음 → 지도를 다시 만들면 add_lm_blds.py와 함께 다시 돌릴 것
- 청류벽·스타벅스·바나프레소(시안 seoul_cafe3 3번, 실제 사진 참조): extras.js function shops4. 낮·밤 간판 바꿈은 엔진 ENV.night(실제 현지 시각)을 1초마다 봄. 게임은 실제 시각대로 낮·밤이 바뀜(밤 전용 아님)
- 맥도날드 서초뱅뱅점(시안 seoul_mcd 2번, 사용자가 보낸 실제 사진 docs/mockups/seoul_mcd_ref.jpg): shops4 안. 스타벅스 글꼴 Montserrat 900(서울에서만 Google Fonts 받음, 시안 seoul_starbucks_font 2번)

## seoul3 세션 끝(2026-12-09) → seoul4로 넘김
- 만든 것(seoul3): 먼 탑 3개, 던킨(5번 출구), 지오다노·파이브가이즈·CGV(shops3, 효봉빌딩 지도 추가 tools/seoul/add_hyobong.py), 청류벽·스타벅스·바나프레소·맥도날드(shops4). 가게는 roadEdge(주소 좌표, 길 이름)로 가까운 건물의 그 길 쪽 벽에 붙이고, 간판은 엔진 1층 선반(4m) 위 4.8m
- 새 규칙: 실제 장소는 실제 사진을 찾아 최대한 비슷하게(CLAUDE.md). 사진 찾기: polle.com/place/<id> 페이지의 cloudfront ms.jpg, 주소 좌표는 nominatim
- 다음 할 일(사용자 요청): 서초우성아파트 만들기. 위치 단서: 우성아파트사거리(강남대로, 원점에서 x≈163 z≈477), 맥도날드 서초뱅뱅점(x≈276 z≈854) 근처. 실제 사진 먼저 찾고 시안 3~4개
- 배포: 맥도날드까지 배포 요청함(커밋은 CHANGELOG 맨 아래로 확인)

## seoul4 (2026-12-09)
- 서초우성5차: 사용자가 시안 docs/mockups/seoul_woosung.html 1번 + 실제 자리(서초대로74길 30) 선택. 지도의 긴 아파트 동(가운데 x-89 z339, 64m)을 extras.js wsBuild가 대신 그림. 실제 사진 seoul_woosung_ref.jpg(네이버 단지 사진 2017), 게임 모습 seoul_woosung_ingame.png
- 우성아파트사거리(강남대로×사임당로, x204 z547)의 옛 우성 1~3차는 래미안으로 재건축된 것으로 보여 만들지 않음(확인 못 함)
- 우성5차 둘레(사용자 선택 시안 seoul_woosung2 A1, 질문3 "둘 다"): wsBuild가 501(양끝 501) + 둘레(동쪽 주차장, 북쪽 놀이터, 서쪽 나무, 담·CX.solids), ws502Build가 지도의 남쪽 ㄱ자 건물(x-64 z401, 61m)을 502로 그림(남쪽 벽 동쪽 끝 14m에 끝벽 그림). 강남대로53길 x-161~78 폭 9m(tools/seoul/narrow_53gil.py, 지도 다시 만들면 다시 돌림). 게임 모습 seoul_woosung2_ingame_n·_e.png
- 확인 못 한 것: 502 끝벽 그림이 길에서 잘 보이는지(시험 카메라가 건물에 막힘), 낮 색

## seoul4 → 서울5 (2026-12-09, 사용자가 "서울5"라고 해서 넘김)
- 브랜치 claude/seoul-flatmerge. 우성5차 둘레·53길 좁힘은 커밋만 하고 배포 요청 안 함(첫 우성5차 eca53a3는 배포 요청함)
- 남은 일(사용자가 고른 것): ① 502 끝벽 그림 확인 후 우성5차 둘레 배포 요청 ② 래미안(시안 docs/mockups/seoul_woosung2.html B1: 흰 벽+짙은 회색 세로 띠, 꼭대기 유리 왕관, 1층 필로티, 리더스원 길가 회색 문주 "RAEMIAN" 약 70m). 대상: 에스티지S 201~205동(우성5차 남쪽 53길 건너), 리더스원 109~112동(사임당로 남쪽). 지도 건물 위치·높이는 OSM(이 문서 위, mail.ru overpass 거울로 받음). 리더스원 사진 docs/mockups/seoul_raemian_ref.jpg, 에스티지S 사진은 못 찾음. 문주 자리는 확인 못 함(사진엔 큰 길 건널목 앞)
- 도구: 화면 확인은 tools/tests/cam_shot.js(시험 화면은 밤처럼 어둡게 나옴), 위성 사진은 server.arcgisonline.com World_Imagery 타일(줌 18)

## 서울5 (2026-12-09)
- 502 끝벽 그림이 53길에서 잘 보임 확인 → 우성5차 둘레·53길 9m 배포 요청(73bc342)
- 래미안(시안 seoul_woosung2 B1): extras.js 끝 raeBuild. OSM 동 번호로 지도 건물 9채를 찾음(RAE 목록: 에스티지S 201~205, 리더스원 109~112). 흰 벽+짙은 회색 띠(12m마다) 무늬, 1층 필로티(짙은 안쪽 층 + 모서리 흰 기둥), 꼭대기 유리 왕관 두 단. 문주는 사임당로 남쪽 112동 앞 45m(시안은 70m였으나 동쪽 끝 낮은 건물 bld 1914와 겹쳐 줄임), 양끝 덩어리는 CX.solids. 게임 모습 seoul_raemian_ingame.png·_gate.png
- 사용자 선택 2: 리더스원 103~108동(101·102는 지도에 없음)과 래미안 서초에스티지 101~104동도 같은 모양(RAE 목록 19채). 게임 모습 seoul_raemian_ingame_estige.png
- 사용자 선택 4(전부): 리더스원 단지 안 소나무 90그루·놀이터(raeYard, 106~109동 사이 x44 z796, 로켓 탑·초록 관 미끄럼틀·파란 공 집, 사진 seoul_raemian_ref.jpg 맨 아래). 나무 자리는 OSM 단지 땅 안에서 건물·길과 5m 넘게 떨어진 곳을 미리 계산해 RTREE에 넣음(지도를 바꾸면 다시 계산). 동 번호: 동마다 가장 긴 벽 두 곳 꼭대기 아래 "RAEMIAN"+번호(raeNum, 짙은 회색, 최대 13m). 게임 모습 seoul_raemian_ingame_yard.png
- 삼성화재 서초사옥(강남대로 355, OSM way 871868156, 지도 bld 1920 가운데 102,397, 89m): 사용자 선택 시안 seoul_samsungfire.html 3번(붉은 화강석 + 금빛 유리, 계단식 모서리 두 단, 맨 위층 짙은 돌 띠, 1층 검은 창틀 유리). extras.js 끝 sfBuild. 탑 실제 사진은 못 찾음(1층 폴 바셋 사진 seoul_samsungfire_ground_ref.jpg만, 위키 사진 seoul_samsungfire_ref.jpg는 옛 을지로 본사로 보임). 간판 없음. 게임 모습 seoul_samsungfire_ingame.png
- 고르지 않은 것(하지 않음): 래미안 동 번호 밤 불빛, 에스티지S 단지 나무

## 서울5 → 서울6 (2026-12-10, 대화가 길어져 넘김)
- 브랜치 claude/seoul-flatmerge. 배포됨: 0.324(우성5차 둘레·래미안 19개 동·문주), 0.325(리더스원 소나무·놀이터·동 번호). 배포 요청함: 삼성화재 서초사옥(a3a856d 이후) → `git fetch origin main` 후 CHANGELOG·실제 주소로 반영 확인
- 삼성화재 1층 폴 바셋 간판: 시안 seoul_samsungfire_cafe.html 3번(처마 검은 띠), extras.js sfSign. 강남대로 쪽 면은 지도 계산(방향 [.8,-.6])으로 고름
- 깐부치킨 서초삼성타운점: OSM node 12074740068, 지도 bld 2035(가운데 27.9,442.3, 70m). 시안 seoul_kkanbu.html 1번, extras.js kbSign. 지점 외관 사진 못 찾아 뉴스 사진 속 상표를 따름
- 남은 일 후보: 래미안 동 번호 밤 불빛, 에스티지S 단지 나무

## 서울6 (2026-12-10)
- 서초파라곤(서초대로74길 29, 지도 bld 45, 47m)·강남역 한화오벨리스크(74길 27, bld 572, 45m): 시안 docs/mockups/seoul_paragon.html A1·B1, 실제 사진 seoul_paragon_ref.jpg·seoul_obelisk_ref.jpg(당근 부동산 단지 페이지). extras.js 끝 pgBuild·obBuild(엔진 건물 대신 그림, 엔진 기본 상점 없음). 게임 모습 seoul_paragon_ingame.png·seoul_obelisk_cu_ingame.png
- 파라곤: 북쪽 끝이 낮은 4단 계단 + 유리 경사(사진은 74길에서 동쪽을 보고 찍어 왼쪽=북쪽), 크림색 세로 구역 2곳은 5.7m부터(아래는 청류벽·스타벅스 간판). 스타벅스는 사용자 답 "서초파라곤 1층" → 지금 자리(74길 쪽 면, 청류벽 옆) 그대로 둠. 엔진 상점이 사라져 이제 파라곤 1층으로 보임
- 오벨리스크는 파라곤 북쪽(시안 C 그림은 남쪽으로 잘못 그림). 74길 쪽 1층 CU(OSM 점, 진열대 그림)·남쪽 옆 bread&co·고리 조형물
- CU를 왼편(북쪽) 가게 자리까지 넓힘(간판 17m). 깐부치킨·파라곤·오벨리스크 배포 요청함(8b5f09f) → `git fetch origin main` 후 CHANGELOG·실제 주소로 반영 확인

## 서울6 → 서울7 (2026-12-10, 사용자가 "서울7에서"라고 해서 넘김)
- 브랜치 claude/seoul-flatmerge
- 할 일(사용자 요청): "CU 뒷건물 바나프레소 앞문·후문 다 만들기". 사용자가 건물 주소를 **서초대로78길 26**이라고 알려 줌
- 서울6이 잘못 짚은 것: 강남대로 359 대우도씨에빛2(지금 shops4의 바나프레소 앞문, roadEdge(84,339,'Gangnam-daero'))로 보고 시안 docs/mockups/seoul_banapresso_back.html을 만듦 → 사용자 주소와 다름. 서초대로78길 26을 nominatim·OSM으로 찾아 그 건물의 앞문·후문을 다시 시안으로(실제 사진 먼저 찾기). 지금 강남대로 359 바나프레소를 옮길지·그대로 둘지는 사용자에게 번호로 묻기
- 참고: 오벨리스크(bld 572) 동쪽은 강남대로55길, 그 건너 bld 2813(22.7,297.5, 59m)·2155(22,327)·2191, 그 동쪽이 서초대로78길. 사진 찾기는 당근 부동산 단지 페이지(realty.daangn.com/complexes/<id>)의 매물 사진에 외관이 섞여 있을 때가 있음. OSM은 mail.ru overpass(504가 나면 api.openstreetmap.org/api/0.6/... 직접)

## 서울7 (2026-12-10)
- 바나프레소 삼성타운점(서초대로78길 26 강남선인빌딩, 지도 bld 2812 가운데 16.3,283.2, 55m): 사용자 선택 시안 docs/mockups/seoul_banapresso_samsungtown.html 2번. extras.js shops4: 앞문 roadEdge(29.8,279.7,'Seocho-daero 78-gil')(정식 가게, 예전 359 모양), 후문 roadEdge(7.6,291,'Gangnam-daero 55-gil')(면 남쪽, 작은 유리문 + 세로 돌출 간판, 밤 분홍 네온). 강남대로 359 바나프레소는 사용자 선택으로 없앰. 그 건물 엔진 기본 상점은 noShop으로 뺌(isSI). 가게·건물 실제 사진은 못 찾음(다이닝코드·식신 등 자동 접속 거부, 카카오 검색은 막힘). 게임 모습 seoul_banapresso_samsungtown_ingame.png·_back_ingame.png
- 놀란치킨 강남역점(서초대로74길 29 1층): 사용자 말씀대로 파라곤 뒤편(55길 쪽 면) 북쪽 끝, 바나프레소 후문 쪽. 시안 seoul_nolan.html 1번, extras.js shops4 roadEdge(-7,316,'Gangnam-daero 55-gil') 폭 14m. 실제 사진 못 찾음. 게임 모습 seoul_nolan_ingame.png

## 서울7 → 서울8 (2026-12-10, 사용자가 "서울8"이라고 해서 넘김)
- 브랜치 claude/seoul-flatmerge. 배포 요청함(75b41dd, 바나프레소 삼성타운점 앞문·후문 + 놀란치킨) → `git fetch origin main` 후 CHANGELOG·실제 주소(https://cityarcade21.github.io/)로 반영 확인. 확인 전에는 완료라고 말하지 않음
- 남은 일 후보(사용자가 아직 고르지 않음, 번호로 물어보기): ① 실제 주소에서 반영 확인 ② 파라곤 뒷면(55길 쪽) 놀란치킨 남쪽 나머지 1층에 가게 채우기(지금 간판 없는 유리 벽) ③ 강남선인빌딩(bld 2812) 앞문 옆·북쪽 면 맨 벽에 가게 채우기(noShop으로 엔진 기본 상점을 뺐기 때문)
- 사진 찾기 메모: 다이닝코드·식신·오슬로우·autoreserve는 자동 접속 거부, 망고플레이트는 닫힘. OSM 가게 목록은 api.openstreetmap.org/api/0.6/map.json?bbox=... 직접(overpass 거울은 504)

## 서울8 (2026-12-10~11)
- 강남역 사거리 막힘 신고 → 원인은 엔진 ISL_S(지운 섬 둘레 1m 고리가 투명한 벽). 전체 조사 결과 36곳(서울 9·릴 15·파리 6·제네바 4·잠실 1·호놀룰루 1). 어려운 일 12→13에 넘김. 도구 tools/tests/drive_map.js·isl_ring.js
- 오벨리스크 CU 걸어 들어가기(사용자 "문 열려있고 들어가게", 시안 docs/mockups/seoul_cu_front 1번): extras.js obBuild. 1층 CU 자리(u CA~CB, 74길 면에서 7m)를 비우고 가게 안을 그림. 건물 b.open으로 그 자리를 건물에서 빼고, CX.walkBlock이 유리·옆벽·안쪽 벽·진열대·계산대를 막아 문(2.4m)으로만 드나듦. 시험 창 window.__cuWalk(x,z)
- 걸어 들어가는 가게 4곳(사용자 "스타벅스 치킨집 바나프레소 다 들어갈 수 있게"): extras.js walkIn(X,부모,{x,z 벽 위,nx,nz,w,d,gh,k 꾸밈}). 엔진 건물 벽은 뚫을 수 없어 가게 안(renderOrder -0.8)을 먼저 그리고, 벽 바로 앞 깊이만 쓰는 판(-0.7, 앞면만)이 그 자리 벽을 가림. 부딪힘은 처음 가까이 올 때 X.inBuilding으로 건물을 찾아 b.open을 붙이고 CX.walkBlock이 유리·벽·가구를 막음. 청류벽·바나프레소 후문·던킨·지오다노(k.rack 옷걸이)·파이브가이즈·CGV(k.empty)·맥도날드도 2026-12-11 추가(모두 11곳, window.__wi). 엔진 건물 벽 가게는 엔진 기본 1층 상점(벽 앞 0.07m)이 유리를 가리므로 그 건물 noShop(extras.js WI 아래 NS 점 목록). 게임 모습 docs/mockups/seoul_walkin_ingame.jpg. three r128엔 removeFromParent가 없음(parent.remove 사용)

## 서울8 → 서울9 (2026-12-11, 사용자가 "서울9"라고 해서 넘김)
- 브랜치 claude/seoul-flatmerge. 0.346에 CU·가게 4곳·커피집 탁자 배포됨(main 기록). 그 뒤 청류벽·바나프레소 후문·던킨·지오다노·파이브가이즈·CGV·맥도날드는 배포 요청함(0d24d208) → `git fetch origin main` 후 CHANGELOG·실제 주소로 반영 확인. 실제 주소에서 걸어 들어가 본 확인은 아직 없음
- 사거리 섬 고리(강남역 등 36곳 투명한 벽)는 어려운 일 13에 넘김. 고쳐졌는지 `git fetch` 후 CHANGELOG, `node tools/tests/isl_ring.js seoul,paris,lille,geneva,jamsil,honolulu`(서버 8765)로 확인
- 남은 일 후보(사용자가 아직 고르지 않음, 번호로 물어보기): ① 실제 주소에서 가게 11곳 걸어 들어가 보기 ② 가게 안 꾸밈을 실제 매장 사진 참조 시안으로 ③ 다른 건물 1층에도 들어가는 가게 늘리기 ④ 파라곤 뒷면 놀란치킨 남쪽 1층·강남선인빌딩 맨 벽에 가게 채우기
- 도구: tools/tests/walkin_shot.js <저장앞글자> "?city=seoul&hour=14&at=127.0262,37.5008" (맥도날드는 at=127.0307,37.4901)
- 2026-12-11 어려운 일 14: walkIn을 엔진 `X.walkIn(o,부모)`으로 옮김(extras.js는 부르기만 함, noShop 점 목록은 `CX.noShop`). 찍기 도구 walkin_shot.js는 `__wiBlock`을 씀. 쓰는 법 docs/HANDOFF.md "어려운 일 14"
