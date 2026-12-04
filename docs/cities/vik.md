# 아이슬란드 비크


원래 docs/HANDOFF.md에 있던 내용을 2026-12-04에 그대로 옮겼다. 이 주제를 고칠 때만 읽는다.

## 다른 도시 탐색: 아이슬란드 비크 (2026-12-03, 시험판)

- "자연의 도시" 후보. 0.78에 배포됨(작업 브랜치 `claude/vik-explore`). 0.86부터 해·오로라·땅 그물은 공통 엔진 표준(city.js `sky:'sun'`, `aurora:true`, 엔진 GND, Dev아키텍트 세션이 옮김). 주소 `?city=vik`, 저장 키 `ca-trip-vik`, 도시 목록 `ALL`에 `test:1,extras:1,terrain:1`
- 화면 시안: `docs/mockups/vik_look.html`(A 밤 오로라, B 짧은 낮·양 떼, C 비바람 밤). 사용자가 장치 5가지(오로라+지수 칸, 해 지는 시각+분홍빛 낮은 해, 양 떼 길 건너기, 센 바람 주의+차 밀림, 노란 반사봉)를 "전부 다" 골라 승인
- 범위: 비크 마을 + 1번 순환도로(Austurvegur·Suðurlandsvegur) + 215번 도로(Reynishverfisvegur, 레이니스퍄라 해변 쪽 끝까지) + 바다 위 기둥 바위. 경도 -19.063~-18.958, 위도 63.3975~63.4565(약 5.2km × 6.5km). 차도 146구간이 모두 이어짐(떨어진 조각은 달리는 길에서 뺌), 건물 433채
- 자료와 도구(모두 `tools/vik/`)
  - `bash tools/vik/fetch_osm.sh 받을파일.json` → `python3 tools/vik/build_osm_map.py 받을파일.json cities/vik` (서울 도구를 고친 것. 거리 이름은 OSM name 아이슬란드어 그대로. 자연 자료 `nat`(바다·검은 모래·기둥 바위·풀·바위·절벽·시내)와 바다를 엔진 `water`에도 넣음)
  - `python3 tools/vik/build_terrain.py 높이자료폴더 cities/vik` → `cities/vik/terrain.js`(25m 그물, 252KB). 높이는 Copernicus GLO-30 두 장(N63 W020, W019, copernicus-dem-30m.s3.amazonaws.com). 길이 평평하므로 땅 높이 = 실제 높이 − 가까운 길 높이, 길 가장자리 36m 안은 0(25m 그물 세모가 길을 덮지 않게), 95m에서 제 높이. 바다에서 300m 안 낮은 땅은 검은 모래
  - 작업 환경에 scipy·tifffile이 없어 PIL로 높이 자료를 읽음. pip 설치는 자동 안전 검사에 막혔다
- 비크 전용 코드 `cities/vik/extras.js`
  - 땅 그물(풀·이끼, 바위, 검은 모래, 가파른 곳은 어두운 절벽 색, 겨울엔 높은 곳에 눈). 엔진 보도 바닥은 숨김
  - 바다(엔진 물보다 높게 .35m) + 밀려왔다 빠지는 흰 파도 띠 3줄, 기둥 바위 31개(OSM islet, 넓이로 높이, 가장 큰 것 약 60m)
  - 집: 작은 건물은 박공지붕 집(골함석 벽, 아이슬란드식 벽·지붕 색, 밤 창문 불빛). 큰 건물(1400㎡ 넘거나 16m 넘음)은 엔진 평지붕. 교회 2곳(비크 교회, 레이니르 교회)은 흰 벽·빨간 지붕·탑, 작은 풀 둔덕 위(길이 평평해서 진짜 언덕 대신)
  - 하늘: 실제 해 높이로 엔진 하늘표 시각을 고름(`CX.skyHour`). 12월엔 정오에도 해가 3도쯤이라 하루 종일 분홍빛. 해 자리도 실제 방위(`CX.skyTweak`의 sunX·sunY). 북쪽 지평선에 산줄기와 빙하(`CX.skyPaint`)
  - 오로라: NOAA SWPC 실시간 Kp(1분 값, 실패하면 3시간 값, 20분 저장). Kp 2부터 희미하게, 5면 가득. 어둡고(낮 정도 0.55 아래) 맑을 때만(흐림 30%, 안개 15%, 비·눈 0). 하늘 공에 붙은 북쪽 반원 띠(지평선 위 1~23도)
  - 날씨 칸 덧붙임(`CX.wxExtra`): SUNSET/SUNRISE 시각, WIND m/s(15 이상 주황), 어두울 때 AURORA KP
  - 노란 반사봉 732개(마을 중심 480m 밖 달리는 길 양쪽 48m마다), 들판 양 142마리, 길 건너는 양 떼(마을 밖, 차가 달릴 때 60~120초마다 차 앞 90m에 5~8마리. 부딪히면 양이 튀고 차가 느려짐 + "BAAA! Easy on the sheep")
  - 길 표지판 4개(시안 B의 흰 판·검은 글자): 서쪽·동쪽 마을 입구 "Vík í Mýrdal", 서쪽 출구 "Reynisfjara 10", 215번 갈림길 "215 / Reynisfjara 6"(거리는 지도 길 그물로 잼)
  - 시골다움: 걷는 사람 14명은 마을(crowd 반지름 420m) 길에만(`style.crowdOnly`, 엘 찰텐 세션이 넣은 것), 다른 차 14대(`style.cars`), 마을 밖 창고엔 상점 간판 없음(엔진 `b.noShop`)
  - 센 바람: 차 밀기는 엔진 표준 `style.windPush:1`(엘 찰텐과 같은 돌풍 모델, 2026-12-04 사용자 선택). 비크는 15m/s부터 90초마다 "STRONG WIND" 칸, 비가 바람 쪽으로 기움
  - 시골길 가로등 끄기(2026-12-04): 엔진 가로등 InstancedMesh 가운데 마을 중심 540m 밖 것을 `ruralLamps`가 크기 0으로(엔진은 안 고침). `window.__vik.lamps()`
- 도시 고르기 카드(0.77): 국기 IS(엔진 FLAGS에 추가), 사진 img/cities/vik.jpg는 2026-12-04 사용자가 후보 10장 중 고른 눈 덮인 1번 순환도로(위키미디어, 퍼블릭 도메인, 비크 동쪽. 그 전엔 비크 교회 사진)
- 공통 엔진 정리(PO 세션 docs/NATURE_PLAN.md, 브랜치 ccr-1c459944-q1natr): 새 공통 기능 엔진 연결은 만들지 않고 PO 세션에 알린다. CX.skyTweak은 나중에 CX.env(k,h)로 합칠 예정. 전망 자리 A안(카메라)은 공통 기능 11번
- 엔진에서 함께 고친 것(다른 도시 화면은 그대로, smoke 5도시 통과): 도시 목록 `terrain:1`, 하늘 `CX.skyPaint`(없으면 `style.skyline`)·`k.sunX`·`CX.skyTweak`(`CX.skyHour`·`CX.env`는 엘 찰텐 세션과 같이 씀), 날씨 칸 `CX.wxExtra`, 비 기울기는 `style.windRain` 도시만, `style.miniPx`(미니맵 원본 배율, 비크 .3), `style.peds`(걷는 사람 수), 건물 `b.noShop`, XAPI에 `ENV`·`GROUND`·`camera`·`localHour`
  - 바람은 엘 찰텐 세션이 먼저 넣은 엔진 `ENV.wind={s:km/h,d:방위,g:돌풍}`을 쓴다(시험용 `?wind=76,270,100`). 비크는 m/s로 바꿔 보여 준다
  - 주의: 엔진 묶기(같은 재질 그물을 합침)는 색 정보(color)를 버린다. 꼭짓점 색을 쓰는 그물은 renderOrder를 0이 아니게 해서 빼야 한다(비크 집은 1)
  - InstancedMesh의 setColorAt은 그때의 count만큼만 색 칸을 만든다. count를 0으로 줄이기 전에 색을 넣어야 한다
- 시험: `node tools/tests/vik_shot.js 폴더 "hour=23&kp=5"`(휴대폰 세로로 출발·주행 화면), `node tools/tests/vik_views.js 폴더`(window.__vik.warp로 해변·교회·순환도로·오로라 자리로 옮겨 찍기). 시험용 주소 `?kp=5`, `?sheep=1`(양 떼 바로), `?wind=76,270`, `?hour=13`. `window.__vik`(kp, aurora, sheep, wind, poles, signs, stacks, churches, sun, warp, seeSign)
- 전망 자리 C안(2026-12-04 사용자 승인, 시안 `docs/mockups/vik_viewpoint_c.html`, 처음 시안 `vik_viewpoint.html`): 카메라는 엔진(city.js `viewpoints`, NATURE_PLAN 11). 비크 쪽은 extras.js `vpInit`·`vpStep`·`CX.viewpoint`·`CX.mini`
  - 4곳: REYNISFJARA(215번 끝, 방위 140·높이 20, 절벽 끝과 기둥 바위), BLACK BEACH(마을 서쪽 해변 길 끝, 기둥 바위 쪽), CHURCH HILL(교회 옆 Hátún, 방위 190, 마을과 바다), RING ROAD 215(갈림길, 방위 168, 골짜기)
  - 길 오른쪽 둥근 자갈 마당(반지름 12m) + 흰 표지판 "VIEWPOINT / 이름", 120m 안에서 "VIEWPOINT · 거리", 안에서 "Hold still · 초", 2초 멈추면 도장 +$150(한 곳 한 번, localStorage `vik-viewpoints`), 4곳 다 모으면 3.5초 뒤 "VÍK EXPLORER" +$500, 미니맵 노란 번호 점(모으면 초록 ✓). `window.__vik.viewpoints()`
  - 시험 주의: warp로 전망 자리끼리 바로 옮기면 엔진 카메라가 안 풀린다(실제로 달리면 풀림). 시험에선 옮기기 전에 가속을 한 번 누른다
- 길 오르막·내리막 검토(2026-12-03): 엔진은 길·차·사람·차량·가로등·표지·건물·바닥이 모두 높이 0을 전제로 한다. 넣으려면 길 높이 함수(실제 높이를 매끄럽게) + 차·다른 차 y와 앞뒤 기울기 + 카메라 + 바닥·차선·연석 그물 높이 + 소품·건물 바닥 높이 + 땅 그물 맞춤이 필요하고, 다른 도시에 영향이 없게 `style` 켜기로 막아야 한다. 고칠 곳이 수십 군데라 큰 작업(여러 세션). 휴대폰에서 평평한 길이 어색한지 먼저 본 뒤 정하기로 함
- 남은 문제: 길 자체는 평평해서 오르막·내리막이 없음(순환도로 고개도 평지), 바다는 카메라가 낮아 지평선 띠로만 보임(해변을 걸어 들어가면 보임), 휴대폰 실기기 속도 미확인, 오로라 없는 밤 시골길은 꽤 어두움
