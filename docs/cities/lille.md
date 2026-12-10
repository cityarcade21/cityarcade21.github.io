# 릴 대학가 (Lille Campus, 빌뇌브다스크)

도시 id `lille`, 주소 `?city=lille`. 2026-12-09 시작. 저장 키 lille-best·lille-resume. 2026-12-09 사용자 선택으로 도시 고르기에 BETA 공개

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

## 미니맵 역·V2 쇼핑몰·오텔 드 빌 역 (2026-12-09 릴2, 사용자 선택: 시안 docs/mockups/lille_v2.html ① 사진 그대로, 간판은 실제 상호 'Auchan')
- 미니맵: 역마다 파란 M 동그라미(파리 방식), 300m 보기에서 역 이름. 지하역은 땅 위 입구 자리
- 실제 사진 `docs/mockups/lille_ref/v2_*.jpg`(LIST.txt에 저작자·라이선스). 적용 화면 `docs/mockups/lille_v2_applied.jpg`(보라색 빈 땅은 시험 카메라가 멀어 땅 칸이 덜 들어온 것)
- extras.js `V2`(OSM 자리): 본관(흰 판 + 아래 유리 띠 벽), P2/P3 2층 주차빌딩(벽돌 + 층마다 트인 띠), 아치 입구 'Porte de l'Hôtel de ville'(흰 반원 아치 + 둥근 등 + 유리문), 지붕 위 빨간 'Auchan' 글자(로고 새 모양은 안 그림, 사용자 선택으로 실제 상호), 둘레 지상 주차장(OSM, `tools/lille/v2_parking.py`가 V2_LOTS 줄을 만듦) 아스팔트 판 + 세워 둔 차 600대(InstancedMesh 2개)
- 오텔 드 빌 역 출구: 벽돌 입구 대신 비스듬한 유리 지붕 출구(아치 앞 광장, 아치 쪽을 봄) + 파란 M + 앞뒤 이름판. 광장의 가느다란 OSM 조각 둘은 CX.building으로 기둥 위 얇은 지붕으로 그림(부딪힘은 그대로)
- 쇼핑몰·출구·차는 그 칸 건물이 들어온 뒤(inBuilding이 잡힐 때) CX.tick에서 한 번 만든다. 밤엔 아치 등·유리문·간판·출구 유리가 켜짐. 시험용 `CITY_X.v2`
- 안 한 것: 주차 칸 흰 줄, 실제 휴대폰 성능 확인

## 기숙사 (2026-12-10 릴4, 사용자 선택: lille_dorm.html 4번 섞기+둘레, Galois는 lille_galois.html 2번 사진 모양만)
- `tools/lille/dorms.py dorm.json cities/lille`: OSM building=dormitory 윤곽(out body geom)과 칸 건물을 맞춰 extras.js `DORMS` 줄을 만든다(31채: G 4·C 16·V 11). 지도를 다시 만들면 다시 돌림
- G Résidence Galois A~D: 흰 판 벽, 창 2개 묶음/연하늘 판 엇갈림, 1층 어두운 안쪽+흰 기둥, 5층 15.6m(실제 사진 lille_ref/dorm_galois.jpg, location-etudiant.fr, 시안 참고용만). 둘레 꾸미기 없음
- C Camus·Bachelard·Boucher·Pythagore: 벽돌+흰 계단실+빨간 세로 금속판. V Vinci·Village Galois·Gustave Eiffel: 벽돌 3층+흰 처마+회색 경사 지붕(엔진 CX.mansard, 높이 13m)
- C·V 둘레: 소나무, 앞마당 차, 흰 말뚝 줄, 가로등(밤에 켜짐). 칸이 들어오면 한 번 놓음(InstancedMesh, 시험용 `CITY_X.dorms()`). 적용 화면 `docs/mockups/lille_dorm_applied.jpg`
- Resto24(사용자 요청 'Galois 앞에'): 옛 학생식당 RU Pariselle(2023년쯤 헐리고 2024년 (S)pace Pariselle). 사용자 선택: 옛 모습 `docs/mockups/lille_resto24_old2.html` 2번(사진 그대로 + 앞 주차장) + 사용자가 보낸 모퉁이 사진 `lille_ref/ru_pariselle_user.jpg`('Presto24' 간판). 참고 사진 lille_ref/ru_pariselle_2006·2012(CC BY-SA). 지금 모습 시안 `lille_resto24.html`은 고르지 않음
  - extras.js `RU`: 칸 건물(무게중심 838.2,1046.7, OSM 높이 짐작 36m)을 8m로, 벽 그림 ruMat, 앞면 = 가장 긴 변(남쪽 56m), 간판·지붕 물건·주차장은 buildRU(시험용 `CITY_X.ru`). 적용 화면 `docs/mockups/lille_resto24_applied.jpg`

## 남은 일
- 배포 뒤 실제 주소 확인
- 휴대폰 성능 확인

## 릴1 → 릴2 인수인계 (2026-12-09)
- 브랜치 `claude/gracious-curie-kmioaw`, 마지막 커밋 f698aeb(main 합침)로 배포 세션에 배포 요청함(BETA 공개). **실제 주소 확인 남음**: https://cityarcade21.github.io/?city=lille 출발, 도시 고르기 'Lille Campus' BETA 카드
- 사용자 새 요청(아직 시작 안 함):
  1. 미니맵에 지하철역 표시: 파리 extras.js `CX.mini`의 메트로 M 동그라미 방식(200m 안, 300m 보기에서 이름)을 따르면 됨. 역 자리는 `CITY_X.stations`·map.js metro.st(지하역은 땅 위 입구 자리도 있음). 지금 릴 CX.mini는 노란 선만 그림
  2. 오텔 드 빌(Hôtel de Ville) 역과 오샹(Auchan) 대형마트(V2 쇼핑몰, 대략 3.130,50.620 근처, Aushopping V2)를 만들기: 실제 사진 찾아 시안 먼저(3~4안). 실제 상호 'Auchan'은 쓰지 않고 가상 이름(예: 잠실 롯데→SKY NEEDLE)으로 바꾸는 것이 규칙 — 이름은 사용자에게 번호 선택지로 묻기. 지금 Hôtel de Ville 역은 OSM상 지하역이라 땅 위 벽돌 입구만 있음
- 고르지 않은 것: 기숙사 꾸미기, 새 열차 가까이 찍기
- 시험·찍기 도구: scratchpad에만 있던 것은 사라짐. 찍기는 `node tools/tests/cam_shot.js '?city=lille&hour=15&at=경도,위도' '[["이름",[x,y,z],[x,y,z]]]' 저장앞글자 http://127.0.0.1:8802/`. 좌표 변환: x=(경도-3.136)*70700, z=-(위도-50.618)*110574. 카메라를 낮게 두면 건물 안에 들어가기 쉬우니 높이 25m 안팎에서 내려다보기

## 릴2 → 릴3 인수인계 (2026-12-09)
- 브랜치 `claude/gracious-curie-kmioaw`. 릴2가 한 일: 미니맵 역 M 표시, V2 쇼핑몰·Auchan·오텔 드 빌 역 유리 출구(위 구역). 커밋 ebf6169로 배포 세션에 배포 요청함. **실제 주소 확인 남음**: `git fetch origin main` 후 ebf6169가 main에 들어갔는지 보고, https://cityarcade21.github.io/?city=lille 에서 역·쇼핑몰(아치, Auchan 글자, 주차장 차, 유리 출구, 미니맵 M)을 찍어 확인
- 사용자에게 물어 둔 것(답 없음 = 하지 않음): 1 실제 주소 확인(권장) 2 주차 칸 흰 줄 3 기숙사 꾸미기 시안 4 전부 다 하기
- 찍기 도구: `tools/tests/cam_shot.js`는 모든 물체를 보이게 해서 먼 칸의 낮은 단계 상자가 겹쳐 보임. 릴2는 안개만 끄고 찍는 간단한 스크립트를 썼음(카메라 근처를 at=으로 주기). 좌표: x=(경도-3.136)*70700, z=-(위도-50.618)*110574. 역 앞 광장 구도: 카메라 [-336,2,-112] → 아치 [-378,4.5,-99]
- 'Auchan'은 사용자가 고른 실제 상호(로고는 안 그림). 바꾸려면 extras.js buildV2의 fillText('Auchan')

## 릴3 → 릴4 인수인계 (2026-12-10)
- 브랜치 `claude/gracious-curie-kmioaw`. 릴3이 한 일
  - 0.324 배포 실제 주소 확인: 오텔 드 빌 역 유리 출구·아치·M 표지, 미니맵 M, V2 본관 보임
  - Auchan 간판(사용자 선택 시안 `docs/mockups/lille_auchan.html` 3번): 철골 받침대 + 두께 0.4m 빨간 글자(뒤에 어두운 판 6장) + 밤 네온 번짐(V2_GLOW, 밤에만 보임). 판 17×4.6m, 아치 오른쪽 SX=R+8.2. 오른쪽 23m부터 29m 고층 건물이라 그 안으로 넘기면 'n'이 묻힘. 사진처럼 아치 왼쪽은 광장 5층 벽돌 건물에 가려 안 씀
  - 주차 칸 흰 줄: V2_LOTS 칸마다 양옆 줄(빈 칸 포함, 주차장 밖으로 나가는 줄은 뺌), InstancedMesh 하나
  - 배포 요청: Auchan 9a4f86e, 주차 줄은 아래 커밋으로 함께 요청. **실제 주소 확인 남음**(간판 낮·밤, 주차 줄)
- 사용자에게 물어 둔 것(답 없음 = 하지 않음): 기숙사 시안 `docs/mockups/lille_dorm.html`(실제 사진 lille_ref/dorm_camus.jpg·dorm_vinci.jpg, Wikimedia Commons CC BY-SA 3.0 Frédéric Kuhlmann) 1 Camus(빨간 세로 금속판+흰 계단실) 2 Vinci(회색 경사 지붕+흰 처마) 3 섞기 4 3번+둘레(소나무·차·말뚝·가로등). 추천은 4번. 지도 데이터엔 건물 종류가 없어 적용하려면 OSM에서 building=dormitory/이름 'Résidence' 건물을 다시 골라야 함
- 찍기: 안개만 끄고 게임 렌더러로 찍는 스크립트 방식(릴2와 같음). Auchan 간판 찾기 = AdditiveBlending 판(너비 19.55), 주차 줄 = InstancedMesh PlaneGeometry 너비 .13

## 릴4 → 릴5 인수인계 (2026-12-10)
- 브랜치 `claude/gracious-curie-kmioaw`. 릴4가 한 일
  - 기숙사 31채(사용자 선택: 섞기+둘레, Galois는 사진 모양만) — 위 "기숙사" 구역. 배포 요청 e5c06f2 → main에 들어감(실제 주소 확인 남음)
  - Resto24 = 옛 RU Pariselle(사용자 선택: lille_resto24_old2 2번 + 사용자 사진) — 위 "기숙사" 구역 Resto24 줄. 배포 요청 e850120(main 합침, extras.js 캐시 v=93). **반영 확인 남음**
  - Auchan 간판·주차 줄(766976d)도 main에 들어감. **실제 주소 확인 남음**
- 남은 일: 실제 주소 https://cityarcade21.github.io/?city=lille 에서 Auchan 간판(낮·밤)·주차 줄·기숙사(Galois 3.1489,50.6090 / Camus 쪽 3.1359,50.6112)·Resto24(Galois 앞, 3.1478,50.6080) 확인. Camus T·U·X 동은 칸 건물과 안 맞아 꾸미지 못함(사용자에게 물어 둠: 1 실제 주소 확인 2 Camus T·U·X 3 Resto24 손보기 4 전부)
- 찍기: 로컬은 index.html 사본에 `window.__cullFar=(c)=>cullFar(c);`를 넣고 새 카메라로 cullFar 후 window.__R로 렌더(cam_shot.js처럼 visible=true를 쓰면 먼 건물 상자가 겹쳐 보임). 실제 주소는 이 방법을 못 쓰니 at=으로 차를 가까이 두고 게임 화면을 찍는다
- OSM 받기: maps.mail.ru overpass가 가끔 504 → 잠시 뒤 다시. Wikimedia API는 이 환경에서 자주 막힘 → thumb.wikimedia.org 주소로 직접 받기

## 릴5 (2026-12-10)
- 0.339로 Resto24 첫 모습 배포 확인. 실제 주소에서 Resto24·Auchan 간판(낮·밤)·Camus 쪽 확인. Galois(A 907,997 · D 940,1018, DORMS의 G 줄)도 실제 주소 낮·밤 확인(`docs/mockups/lille_live_galois_resto24.jpg`). 빈 곳으로 나왔던 까닭: 찍기용 새 카메라가 게임 카메라의 cullFar 결과(visible=false)를 물려받음 → 찍을 곳 90m 안의 숨은 물체 중 먼 건물용 단색 재질(material.userData.src)이 아닌 것만 visible=true로 두고 찍으면 됨. Auchan 주차 줄은 아직 가까이 못 찍음
- Resto24 손보기: 사용자 선택 2안(`docs/mockups/lille_resto24_pillars.html`). buildRU에 앞면 길이만큼 2m 내민 위층 상자(3.4~8m, 앞면 벽돌 그림 따로, 아랫면 밝은 회색), 분홍 기둥 12개(4.5m 간격, 충돌 있음), 벽 그림의 칠한 기둥 뺌, 분홍 띠 1m. 간판은 사진 색(초록 P, 파랑·빨강 사선, 노란 24, ▸▸)·5m·위 조명 2개. 적용 화면 `docs/mockups/lille_resto24_pillars_applied.jpg`. 0.340으로 배포, 실제 주소 낮·밤 확인
- 남은 손보기 후보(사용자 안 고름): 앞마당 생울타리·잔디, 흰 배기관·R-U 상자, 2층 창문 줄, Camus T·U·X
