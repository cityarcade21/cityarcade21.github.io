# 제네바 (탐색 중, 2026-12-09)

- 2026-12-09 사용자 요청 "새로운 도시 제네바"로 시작. 세션 브랜치 `claude/nifty-mayer-d7gia6`
- 자료 받기: `BOX=46.188,6.125,46.232,6.170 bash tools/city/fetch_osm.sh 파일.json`(26MB, 레만 호수·론강 relation 포함)
- 후보 그림 docs/mockups/geneva_3areas.png (도구 `python3 tools/geneva/range_map.py 받은파일.json 저장.png`)
  1. 호수 양안 + 구시가지(경도 6.139~6.163, 위도 46.197~46.214, 1.8×1.9km): 건물 3,637채, 차도 1,490줄. 제도 분수·몽블랑 다리·꽃시계·코르나뱅 역·생피에르 대성당·종교개혁 기념비
  2. ①에 UN 본부까지 북쪽으로(6.135~6.163, 46.197~46.228, 2.2×3.4km): 5,301채, 2,047줄. 부러진 의자·아리아나 공원 더함
  3. 구시가지 + 플랭팔레(6.136~6.160, 46.190~46.208, 1.8×2.0km): 4,130채, 1,649줄. 호수 북쪽 빠짐
- 실제 오른쪽 통행(규칙과 같음). 국기 스위스. 거리 이름은 프랑스어(라틴 글자라 그대로 씀)
- 사용자 선택 기다림
- 2026-12-09 사용자 선택: ① 호수 양안 + 구시가지 (코르나뱅 역 포함 확인)

## 지도 만듦 (2026-12-09, 범위 ①)
- `python3 tools/city/build_osm_city.py 받은파일.json cities/geneva --box 6.139,46.197,6.163,46.214 --origin 6.1497,46.2066 --names name --city-js Geneva`
- 결과: 1.85×1.88km, 차도 1,493, 건물 4,739채(높이 앎 606), 녹지 357, 물 54(레만 호수·론강), 칸 23, 폴더 1MB
- city.js: tz Europe/Zurich, 시작 Quai du Mont-Blanc(호숫가), 간판·장소 이름 제네바식. 엔진 FLAGS에 스위스 국기 CH 추가
- 목록: index.html ALL에 `hide:1`(`?city=geneva`로만). 확인: `ONLY=geneva node tools/tests/cities_smoke.js` 출발·거리 이름 OK, 404는 로딩 사진 img/cities/geneva_ld.jpg 하나(아직 없음). 12도시 전체 시험 OK
- 첫 화면 docs/mockups/geneva_first_drive.png. 모양은 아직 맨해튼 기본(유리 고층, 노란 중앙선)
- 남은 일: 모습 시안(석조 5~6층·망사르드 지붕·호숫가 산책로), 명소(제도 분수 등), 카드·로딩 사진, 휴대폰 확인

## 시안 (2026-12-09, 사용자 선택 "전부 다 하기")
- 참조 사진 docs/mockups/geneva_ref/(15장, 저작자·라이선스 CREDIT.txt)
- 모습 docs/mockups/geneva_look.html(.png): ① 호숫가 호텔 거리(크림 돌벽·회색 망사르드) ② 구시가지 색(황토 벽·붉은 기와·초록 덧창) ③ 섞기(호숫가·큰 길 ①, 안쪽 골목 ②). 공통: 흰 차선, 호숫가 플라타너스, 스위스 깃발 가로등, 먼 산
- 명소 docs/mockups/geneva_landmarks.html(.png): ① 제도 분수 ② 생피에르 대성당 ③ 꽃시계 ④ 코르나뱅 역 ⑤ 몽블랑 다리 깃발 ⑥ 종교개혁 기념비
- 카드 사진 후보 docs/mockups/geneva_card_photos.png 1~4 (jet2·view·bridge·aerial)
- 사용자 선택 기다림
- 2026-12-09 사용자 선택: 모습 ③ 섞기, 명소 6곳 전부, 카드 사진 2번

## 적용 (2026-12-09)
- cities/geneva/extras.js (index.html 목록에 extras:1, 아직 hide:1)
  - 건물: 호수 45m 안 또는 큰길·중간길(OSM cls 0·1) 약 30m 안의 12m 넘는 건물 = 크림 돌벽·쇠 발코니·회색 망사르드(지붕창, 엔진 CX.mansard). 나머지 = 황토·베이지 벽·초록 덧창·붉은 기와(지붕창 없이 깊게 들인 망사르드)
  - 명소(실제 OSM 자리): 제도 분수(140m, 방파제·등대, 밤에 빛, fog 끔), 생피에르 대성당(OSM 윤곽 21m + 서쪽 기둥 6개 현관·사각 탑 2·녹색 돔과 첨탑), 꽃시계(지름 12m, 비스듬한 꽃밭, 바늘이 현지 시각), 코르나뱅 역(큰 역 건물 OSM 301355984 쪽, 남동 벽에 큰 시계 + GARE CORNAVIN 글자, 바늘 현지 시각), 몽블랑 다리 깃발(14m마다 스위스·제네바 깃발 35개), 종교개혁 기념비(돌벽 100m·석상 4+4·POST TENEBRAS LUX, 부딪힘 있음)
  - 지평선: 빌딩 실루엣 대신 쥐라(북서)·살레브(남동)·알프스(눈)·부아롱(동) (CX.skyPaint)
  - 확인용 CITY_X.gv(명소 게임 좌표, 깃발 수)
- city.js: 흰 중앙선, 프랑스어 가게 이름, 파란 거리 이름판(street:'blue'), 명소 이름 8개(미니맵), 물탱크 없음
- 카드·로딩 사진 img/cities/geneva.jpg·geneva_ld.jpg(Stéphane Pecorini, CC BY-SA 2.0 fr, img/cities/CREDITS.md)
- 확인 화면 docs/mockups/geneva_applied.png(주행), geneva_landmarks_applied.png(명소). 시험: 12도시 + 제네바 OK
- 남은 것: 도시 고르기 공개(hide:1 빼기)와 배포, 휴대폰 성능 확인(건물 4,739채), 보도 색(엔진 공통 연보라)
- 시험 메모: 자유 카메라로 찍으면 건물 벽 창 무늬가 안 보임(엔진의 멀리 보기용 민무늬 덩어리까지 보이게 해서로 보임). 게임 화면에서는 창 무늬 보임

## 공개·배포 요청 (2026-12-09) → 제네바2로 넘김
- 사용자 선택: 도시 고르기에 BETA 공개(hide:1 뺌). 최신 main 합친 커밋 e1779f9로 배포 세션에 요청(13도시 스모크 OK)
- 다음 세션 "제네바2"가 할 일: ① `git fetch origin main` 후 실제 주소(https://cityarcade21.github.io/)에서 Geneva 카드·?city=geneva 열림·분수 보임 확인(완료 메시지는 오지 않음) ② 사용자에게 남은 일 묻기: 대성당 현관 밝은 노랑·꽃시계 받침 다듬기(시안 3~4개), 휴대폰 성능 확인(건물 4,739채), 보도 연보라(엔진 공통이라 바꾸면 PO 세션)
- 시험 도구 메모: 명소 좌표는 페이지에서 CITY_X.gv. 자유 카메라 렌더는 창 무늬가 안 보이니 모습 확인은 게임 화면(390×844)으로
