# 파타고니아 엘 찰텐


원래 docs/HANDOFF.md에 있던 내용을 2026-12-04에 그대로 옮겼다. 이 주제를 고칠 때만 읽는다.

## 다른 도시 탐색: 파타고니아 엘 찰텐 (2026-12-03, 시험판, 배포 전)

- 정체성 후보(아직 확정 아님): "실제 도시와 길을, 지금 그곳의 시간·날씨 그대로 달리는 드라이브 여행". 사용자가 "황량한 길을 달리고 싶다"며 자연이 가득한 곳을 원해 고름
- 시안(2026-12-03 사용자 승인): `docs/mockups/patagonia.html`(+ `_1~3.png`). 1안 바람 부는 자갈길(루타 40), 2안 엘 찰텐 마을 노을(양철 박공지붕), 3안 별밤(남십자성). 바람 표시·연료 막대·과나코는 시안에만 있고 아직 게임에 없음
- 주소: `?city=patagonia` (index.html `ALL`에 test:1, extras:1). 작업 브랜치 `claude/patagonia-mockup`에만 있음. 저장 키 `ca-trip-patagonia`, patagonia-best·pg-resume
- 범위: 마을 + 남동쪽 RP 41(옛 루타 23, OSM ref는 RP41) 약 1.5km, 북쪽 자갈 RP 41 일부, 바이아 투넬 길. 경도 -72.905~-72.840, 위도 -49.355~-49.310(약 4.7×5.0km). 원점 -72.8878,-49.3305. 칸 46개, 차도 195구간, 건물 1,200채, 거리 이름 43개(스페인어 그대로, `name` 태그)
  - 만들기: `BOX=-49.40,-72.95,-49.30,-72.85 bash tools/city/fetch_osm.sh 받을파일.json` → `python3 tools/city/build_osm_city.py 받을파일.json cities/patagonia --box=-72.905,-49.355,-72.840,-49.310 --origin=-72.8878,-49.3305 --names name --max-levels 2`
  - `--max-levels N`(이번에 공통 도구에 추가): 높이를 모르는 건물을 1~N층으로. 엘 찰텐은 높이 아는 건물이 6채뿐이라 넓이로 짐작하면 12층 아파트가 생겼음
- city.js: 시간대 America/Argentina/Rio_Gallegos, 명소 4곳(버스 터미널, 방문자 센터, 등반가 예배당, 피츠로이 등산로 입구. 자리는 OSM 건물), 스페인어 상점 간판 32종, 시작 자리 Güemes 거리(마을 남쪽 입구)
  - style(엔진에 새로 받는 값, 없으면 예전 그대로): `peds`(행인 수, 22), `cars`(다른 차 수, 10), `racers:false`(폭주차 없음), `stalls:false`(케밥·아이스크림 트럭 없음), `skyline:false`(하늘의 먼 빌딩 실루엣 없음)
- extras.js:
  - 산 배경: 카메라를 따라다니는 반지름 1000m 원통 띠(그림). 피츠로이(3,405m)·세로 토레·바늘봉 3개를 실제 방향과 올려다본 각도로, 둘레는 낮은 갈색 언덕. 땅은 평평하다. 피츠로이는 옷 상표 로고처럼 납작한 색 띠로 그리지 않는다
  - 마을 집: 판자 벽 8색(창문 몇 개, 밤에 일부 불), 높이 12m 이하·넓이 15~650㎡·네모에 가까운 건물엔 양철 박공지붕 8색. 지붕은 칸마다 한 덩어리로 묶음
  - 바닥: 흙·자갈·마른 풀 무늬, 바랜 회색 아스팔트(엔진이 extras.js `walkTex`·`asphaltTex`를 받게 함)
  - 거리 이름 줄임: Avenida → Av., Ruta Provincial 41 → RP 41, Güemes 거리 → Av. Güemes
- 2단계(2026-12-03, 사용자가 "전부 다" 고름. 모두 `cities/patagonia/extras.js`):
  - 실시간 바람: 엔진 날씨 요청에 wind_speed_10m·wind_direction_10m·wind_gusts_10m을 더해 `ENV.wind`{s,d,g}(km/h, 불어오는 방위)로 저장(모든 도시 같이 받지만 쓰는 건 엘 찰텐만). 달리는 차(초속 2m 넘게)를 바람 부는 쪽으로 민다(가속 = 풍속 m/s × 0.1, 시속 43km 아래에선 줄임). 돌풍은 6~16초마다 1.6초, 30km/h 넘게 세면 Gust! 알림(50초에 한 번). 차는 차도 밖 흙으로도 나간다. 시험 주소 `?wind=속도,방위,돌풍`. 받지 못하면 WIND -- 이고 밀지 않는다
  - 미니맵 아래 작은 판(`#pgPanel`): 바람 화살표(차 앞이 위), 세기, 돌풍 중엔 주황 GUST / 연료 막대(20% 아래 빨강 LOW, 주유 중 FUELING)
  - 연료: 한 통 약 7km, 부스터 두 배. 0이면 시속 25km까지만. 저장 `ca-fuel-patagonia`(열 때 25% 아래면 25%). 주유소는 실제 자리(OSM amenity=fuel, RP 41가, 실제 상표는 쓰지 않고 COMBUSTIBLE 간판·빨강 흰 지붕). 24m 안에 멈추면 초당 30%, 1%에 $0.8, 돈이 모자라면 30%까지 무료. 미니맵 ⛽(연료 25% 아래면 멀리 있어도 가장자리에 방향), 위치 표시 "· ⛽ Fuel"
  - 과나코 36마리: 마을 450m 밖 초원에 3~5마리씩. 풀 뜯기·걷기, 가까이 달려오면 놀라 뜀. 마을 밖(550m)을 달리면 25~45초마다 70m 앞 길을 한 마리가 건넌다(Guanaco crossing). 부딪치면 다치지 않고 달아나며 차는 속도 55%를 잃는다. 상자 모양(인스턴스), 시험용 `window.__guanacos`
  - 하늘: 오늘 날짜의 실제 일출·일몰(적위·균시차·굴절, UTC-3)을 계산해 엔진 하늘 시각(해 6.4시 뜸, 18.8시 짐)으로 바꿔 넘김(엔진 `CX.skyHour`). 12월 엘 찰텐은 밤 9시 반에도 노을. 화면 시계는 실제 시각. 달 아이콘도 하늘 시각 기준(엔진, 다른 도시는 그대로)
  - 안개: 낮엔 흙먼지 빛으로 60% 섞고 25% 더 멀리(엔진 `CX.env`)
  - 바닥: 마른 풀(엔진이 extras.js `grassTex`도 받음), 흙 조금 더 어둡게. 행인은 마을 둘레 480m 길에만(style `crowdOnly`)
  - 엔진 TICK에 더한 것: ENV, toast, sfx, cash(읽고 쓰기), running, boosting, shake
- 시험(2026-12-03): `node tools/tests/cities_smoke.js` 4도시 모두 OK(엘 찰텐 시속 110km, 오류·404 없음). 주유(돈 $0 → 30%까지 무료), 과나코 모양, 돌풍 알림을 휴대폰 화면으로 확인. Open-Meteo는 작업 환경 IP가 하루 한도라 실제 바람 응답은 못 봄(요청 이름은 문서대로)
- 3단계(2026-12-03, 사용자가 "전부 다" 고름):
  - 바람 미는 힘 절반(windTick 계수 .05 + 돌풍 .14)
  - 마을 신호등 없음: 엔진 style `lights:'none'`(거리 이름판 기둥은 남김)
  - 시작 자리: 마을 남동쪽 약 1km 밖 RP 41(-72.8760,-49.3385). 사람 없는 곳에서 마을·피츠로이 쪽으로 들어오며 시작
  - 자갈길(RIPIO): OSM surface가 자갈·흙·다짐인 차도 42줄 약 9.3km(북쪽 RP 41, 바이아 투넬 길, 마을 흙길). `python3 tools/patagonia/gravel.py 받은OSM.json cities/patagonia/extras.js`가 extras.js의 /*GRAVEL*/ 자리를 채움. 자갈 무늬 띠, 위를 달리면(차도 밖 흙도) 핸들 꺾은 바깥쪽으로 밀리고 조금씩 흔들림, 시속 72km 넘으면 더 끌림, 덜컹임, 차 뒤 먼지(40개, 바람 따라 흐름). 처음 자갈에 들어서면 Ripio 알림
  - 별밤: 하늘 안쪽 투명 공(반지름 1050)에 남십자성(+지시별 2개)과 은하수 띠. 밤(엔진 starA)·맑을 때만, 흐리면 옅게. 남십자성은 남쪽. 실제 12월 밤 고도는 약 20도지만 게임 카메라에서 고도 20도 위는 화면 밖이라 11도로 내려 그림
- 시험(2026-12-03): cities_smoke 4도시 OK(엘 찰텐 시속 105km). 자갈길 알림·먼지, 밤 11시 36분 남쪽 하늘 남십자성을 휴대폰 화면으로 확인. 별은 그림 확대 때문에 조금 번져 보임
- 4단계(2026-12-03, 도시 파일만. PO 세션 계획 docs/NATURE_PLAN.md에 따라 엔진은 안 고침): 남십자성 고도 7도·은하수 고도 4도로 내림(휴대폰 세로 버튼에 안 가리게), 별 번짐 줄임 / 과나코 둥근 몸(타원체)·원통 목·가는 다리·귀 / 노을빛: 하늘 시각 5.6~7.4, 17.6~19.6에 산 띠가 붉게(색 0xffa08a 쪽으로 최대 85%, 약한 붉은 빛)
- 5단계(2026-12-03, 사용자가 "전부 다" 고름):
  - 소개 문장(blurb: 바람·주유소·과나코 안내), walkTip(피츠로이 등산로 입구로 걷기), places 9곳(실제 장소 이름), 화물 이름 8가지(city.js `cargo`. 엔진은 `CITY.cargo||기본 목록` 한 줄)
  - 케이 대사: 엔진 LINES에 city_patagonia(도착 5줄)와 pg_wind·pg_gravel·pg_guanaco·pg_fuel·pg_stars(각 5줄) 추가. 목소리 30개 sfx/kay/(Kokoro af_bella, tools/voice/kay_lines.py에 이름을 주어 만듦, 약 330KB). 목록과 뜻은 docs/KAY_LINES.md. extras.js `say(상황,[번호])` → 엔진 TICK.kay(상황,번호들)가 LINES에서 골라 lastLine·lastKey를 맞추고, toast에 넘기면 35%는 목소리(엔진 스크립트는 감싸져 있어 도시 파일이 LINES를 직접 못 읽음). 예전 extras 알림 대사는 "Kay: "가 없어 화면에 글자가 잘려 보였는데 이것도 고쳐짐
  - 별밤 알림: 맑은 밤 마을 밖(500m)을 10초쯤 달리면 한 번 Southern sky
  - 등산객 태워 주기·캠핑장 배달 같은 새 미션 종류는 엔진 미션 코드가 필요해 PO 세션에 알림(공통 엔진 정리 계획 때문에 이 세션은 엔진 미션을 안 고침). 지금은 화물·장소 이름만 자연에 맞춤
- 6단계(2026-12-03, 사용자가 "전부 다" 고름):
  - 소리(extras.js 소리 부분): 바람 = 갈색 잡음 + 띠 거르개, 크기는 바람 세기·차 속도(최대 0.35), 돌풍 때 크고 높게. 일시정지·메뉴면 0.3초 안에 조용. 과나코 = 높고 떨리는 짧은 울음 세 번(길 건널 때, 놀라 뛸 때 절반, 부딪칠 때). 엔진 TICK.audio(AC, master)를 새로 받음(master라 소리 끄기 M을 따름)
  - 시작 화면 소개 카드(2026-12-03 사용자가 시안 A안 승인, docs/mockups/patagonia_title.html): 엔진 `#cityIntro`가 city.js `intro{name,line,items:[{svg,text}]}`를 제목 아래 카드로 그림(intro 없는 도시는 그대로). 엘 찰텐: 한 줄 + 네 줄(바람, 주유소, 과나코, 남십자성). 높이 430px 이하(휴대폰 가로)는 도시 이름만
- 릴스 미리보기(2026-12-04, 영상은 만들지 않음): docs/reels/patagonia/scene_1~5.jpg(1080×1920, 영어 자막: EL CHALTÉN / THE WIND IS LIVE / RIPIO / GUANACOS / SOUTHERN CROSS), guide_all.jpg(안전 영역 선). 도구 tools/patagonia/reel_scenes.js(게임 장면) → reel_captions.py(자막). 사용자 승인 전
- 등산객 태워 주기 미션(2026-12-04 사용자 선택): city.js `missions.add.hiker`(base:'ride', 엔진은 자연 코스 공통 엔진 세션 f1873e0). 태우는 곳 3곳(피츠로이 등산로 입구, El Mochilero·La Torcida 캠핑장, OSM tourism=camp_site), 내려 주는 곳 4곳(버스 터미널, Camping El Paredón, 방문자 센터, San Martín 양조장). 손님 주황 등산복. 태울 때 케이 대사 pg_ride 5줄(목소리 sfx/kay/pg_ride_0~4.mp3). 보상 ×1.2. f1873e0과 합친 시험 폴더에서 태우기(Hiker aboard)·내리기(Dropped off +$3,277)를 끝까지 확인
- 릴스 영상(2026-12-04, 사용자가 사진 넘기기 말고 움직임·글자 효과를 요청): docs/reels/patagonia/elchalten_reel.mp4(14.7초, 1080×1920 30fps). 실제 주행 장면을 게임 시계를 직접 넘겨 30fps로 찍음(tools/reels/capture.js patagonia, 예전 tools/patagonia/reel_capture.js) → 글자 효과·장면 넘김·소리 합성(tools/reels/compose.py patagonia). 바람 숫자 0→55 올라감, GUST 85! 쾅 + 흰 번쩍임·흔들림, RIPIO 크게 쾅·타자 글씨, 과나코 경고판 튀어나옴·글자 하나씩 떨어짐, EL CHALTÉN 글자 올라옴, 끝에 CITY ARCADE 로고 + 주소. 장면 사이 옆 밀기 흐림. 소리: 바람(돌풍 때 커짐), 넘길 때 휙, 케이 목소리 5줄(자막 함께). 음악 없음(앱에서). 예전 사진 넘기기판(reel_video.py)은 남겨 둠
- 내려 줄 때 대사(2026-12-04 사용자 선택): city.js hiker `sayDone`, LINES pg_drop 5줄, sfx/kay/pg_drop_0~4.mp3. 엔진 finishMission이 sayDone을 읽게 하는 한 줄은 자연 코스 공통 엔진 세션에 요청(그 전에는 기본 done 대사)
- 도시 이름(2026-12-04 사용자 결정, PO 세션 전달): 큰 이름 El Chaltén → Patagonia(도시 목록 name, city.js name·label → 시작 화면 버전 표기·도시 카드·로딩·Welcome 알림). 소개 카드 제목 'Patagonia · El Chaltén'. 시계(clock)·area·거리·대사·전광판의 마을 이름 El Chaltén과 저장 키·폴더 id 'patagonia'는 그대로. 옷 상표 로고(산 실루엣)를 닮은 그림은 쓰지 않음. 이미 만든 릴스 자막의 EL CHALTÉN은 그대로(릴스 세션 몫)
- 바람·연료 표시(2026-12-05 사용자 승인 시안 B, docs/mockups/patagonia_hud.html): 미니맵 아래 넓은 판(#pgPanel)을 없앰. 연료는 엔진 공통 연료 동그라미 #fuelRing을 extras.js가 켜서 직접 그림(엔진은 auto 연료일 때만 그려서), 아래 글자는 다음 주유소 거리. 바람은 설정 단추 #b-set 왼쪽 40px 원(#pgWind, 화살표=바람 방향 차 앞 위, 아래 km/h, 돌풍 땐 주황 테두리·숫자)
- 아직 없는 것 / 걸리는 점:
  - 바람은 사용자 휴대폰에서 실제 숫자가 나오는지 아직 확인 못 함(작업 환경은 Open-Meteo 하루 한도)
  - 남십자성이 수배 별 줄 근처에 조금 걸칠 수 있다
  - 공통 엔진 정리 계획: 엘 찰텐 이름(ENV.wind, CX.skyHour, CX.env, CX.tick)이 기준. 별밤·바람·자갈길·연료는 나중에 공통 담당 세션이 엔진 표준으로 옮김. 그때까지 엘 찰텐 일로 index.html에 새 연결을 만들지 않고 PO 세션에 알린다
- 과나코 모양(2026-12-08 사용자 선택 시안 C, docs/mockups/patagonia_guanaco.html): 목 길고 가늘게, 귀 둘 길게, 잿빛 얼굴·검은 코끝·짧은 검은 꼬리, 다리 위 갈색·아래 흰색, 목 앞 흰 줄, 넓은 흰 배, 털 색 조금 어둡게(0x9a5f33). 무리(3마리 넘는)마다 새끼(chulengo) 1마리(0.6배, 36마리 중 9마리)가 어미 왼쪽 뒤를 따라다님. 새끼는 길 건너기에 뽑히지 않고 어미가 건너면 옆에 옮겨 둠. 새끼에 부딪치거나 다가가면 어미가 달아나고 새끼가 따라감. 어른도 0.92~1.06배로 크기가 조금씩 다름
