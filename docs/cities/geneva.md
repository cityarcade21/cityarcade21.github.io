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
