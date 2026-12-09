# 릴 대학가 (Lille Campus, 빌뇌브다스크)

도시 id `lille`, 주소 `?city=lille`. 2026-12-09 시작. 저장 키 lille-best·lille-resume. 도시 목록에 `hide:1`(공개 여부를 사용자가 아직 고르지 않음)

## 사용자가 정한 것 (2026-12-09)
- 기차역(릴 플랑드르)은 빼고 대학가만: 릴3 퐁 드 부아 캠퍼스 ~ 릴1 시테 시앙티피크와 기숙사들
- 범위: 서 3.117, 남 50.602, 동 3.155, 북 50.634(약 2.7×3.5km)에서 남서쪽 골프장 모서리(서 3.127·북 50.6115 아래)를 뺌. 에롱 호수 칸은 넣지 않음(사용자 선택 3). 시안 `docs/mockups/lille_area.png`(1차), `lille_area2.png`(호수까지 넣은 안, 고르지 않음)
- 고르지 않은 것(하지 않음): 공개 방식(BETA 노출/숨김), 첫 장면 분위기, 기숙사 꾸미기·이름

## 만든 방법
- 자료: `BOX=50.600,3.114,50.636,3.158 bash tools/city/fetch_osm.sh raw.json`(17MB)
- 지도: `python3 tools/city/build_osm_city.py raw.json cities/lille --box 3.117,50.602,3.155,50.634 --cut 3.100,50.590,3.127,50.6115 --names name --city-js Lille`
  - `--cut`(2026-12-09 새로 넣음): 네모 안에서 뺄 모서리. 그 안 차도는 범위 밖처럼 바리케이드. map.js에 `cut`(0.1m 좌표)으로 남김(엔진은 아직 안 읽음)
  - 결과: 차도 1,865구간, 바리케이드 88, 거리 이름 344, 건물 9,889채(높이 아는 것 1,400), 녹지 883, 물 37, 칸 48, map.js 187KB, 폴더 1.4MB
- city.js: 시간대 Europe/Paris, 출발 Rue Baudouin IX(릴3 옆), 명소 5곳(PONT DE BOIS CAMPUS, CITÉ SCIENTIFIQUE, TRIOLO, HÔTEL DE VILLE, STADIUM. 경기장 상호는 안 씀). style은 비어 있어 맨해튼 기본 모습(보라 유리 빌딩)으로 나옴 → `docs/mockups/lille_first_ingame.png`
- 시험: `ONLY=lille node tools/tests/cities_smoke.js` → 출발·거리 이름 OK, 카드 사진(img/cities/lille.jpg·lille_ld.jpg) 404만 남음

## 모습·지하철 (2026-12-09, 사용자 선택: 동네 시안 ③ 섞기, 열차 ③ 옛·새 섞기, 선로 ① 실제처럼)
- 카드 사진: 후보 3번 퐁 드 부아 기차 정류장(img/cities/lille.jpg·lille_ld.jpg, Jiel Beaumadier, CC BY-SA 3.0, CREDITS.md)
- 시안: `docs/mockups/lille_look.html`(동네 4안), `lille_metro.html`(열차 3안·선로 2안). 참고 사진 `docs/mockups/lille_ref/`(r5~r11, Wikimedia Commons). 적용 화면 `docs/mockups/lille_applied.jpg`
- extras.js
  - 벽(wallMat): map.js campus(OSM amenity=university/college 3곳) 안 = 회색 금속판, 15m 이상 = 흰 콘크리트 + 파랑/빨강 세로 띠, 나머지 = 붉은 벽돌. 지붕 회색(roofMat). 보도 붉은 벽돌 무늬(walkTex)
  - 퐁 드 부아 캠퍼스 여러 갈래 가로등 120개(밤에 켜짐), 걷기 충돌
  - 지하철: `tools/lille/add_metro.py rail.json map.js campus.json`로 map.js에 metro·campus를 넣는다(지도를 다시 만들면 다시 돌림). 범위 안 3.7km(고가 약 1km 6.5m 높이, 땅 파인 길, 지하). 땅 파인 길은 엔진 땅을 팔 수 없어(칸 도시는 groundHoles 안 됨) 땅 높이에 두고 양옆 돌 옹벽 1.4m. 지하는 안 그리고 입구 벽만, 열차도 지하에선 숨김
  - 역: QUATRE CANTONS·CITE SCIENTIFIQUE(고가, 유리 대합실 + 벽돌 계단탑), TRIOLO·HOTEL DE VILLE·PONT DE BOIS(지하, 땅 위 벽돌 입구). 파란 M 표지(실제 로고 안 씀), 역 이름판
  - 열차 4대(옛 2·새 2), 2량 26m, 최고 16m/s, 역마다 16~22초, 끝에서 30초 쉬고 돌아감. 밤엔 창 불빛. 미니맵 노란 선(지하 점선). 시험용 `CITY_X.metro`, `CITY_X.stations`
- city.js style: 물탱크·뉴욕 지하철 입구·하늘 고층 실루엣 끔, 프랑스 가게 이름 32개, 네온 25개

## 남은 일
- 기숙사 꾸미기(시안 먼저)
- 공개 방식(BETA 노출) 결정, 배포
- 휴대폰 성능 확인
