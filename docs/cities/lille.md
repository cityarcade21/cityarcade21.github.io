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

## 남은 일
- 카드 사진: 후보 `docs/mockups/lille_card_photos.png`(1 LILLIAD 도서관, 2 레오나르 드 빈치 기숙사, 3 퐁 드 부아 기차 정류장, 4 빌뇌브다스크 시청). 원본 `docs/mockups/lille_ref/c1~4.jpg`. 고르면 저작자·라이선스를 commons에서 확인해 CREDITS.md에(API는 요청 제한으로 실패)
- 모습: 실제는 낮은 붉은 벽돌 건물·녹지·1970년대 신도시. 실제 사진 보고 시안 먼저
- 기숙사 꾸미기, 지하철 1호선(VAL, 고가·지하 구간)
