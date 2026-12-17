# 엔진 공통 기능

자연 코스 공통 엔진. 계획은 NATURE_PLAN.md, ENGINE_PLAN.md.
원래 docs/HANDOFF.md에 있던 내용을 2026-12-04에 그대로 옮겼다. 이 주제를 고칠 때만 읽는다.

## 자연 코스 공통 엔진 (2026-12-03, Dev 세션, docs/NATURE_PLAN.md)

자연 도시(엘 찰텐·비크·로포텐·모뉴먼트 밸리)가 같이 쓰는 엔진 기능. 공통 12개를 모두 엔진에 넣었다(사용자가 "전부 다 하기"를 고름). 도시 세션은 도시 파일만 고치고, 엔진 기능은 이 담당에게 요청한다. 자세한 꼴은 NATURE_PLAN의 공통 기능 목록
- city.js: `sky:'sun'`(실제 해 높이 하늘), `viewpoints`(전망 지점 카메라, `CX.viewpoint(vp,T)`), `fuel`(연료·휴게소), `tunnels`(순간 이동 터널), `stars:true`(별·은하수), `aurora:true`(오로라, NOAA Kp, `?kp=5`)
- style: `peds`·`cars`·`lamps:false`·`windPush`(바람이 차를 밈)·`dirt`·`gravelSay`, 그 밖에 main에 있던 키 그대로
- map.js `gravel`(자갈길), terrain.js `CITY_TERRAIN`(땅 그물, `hz` 하늘 먼 산). 도구 tools/nature/build_nature.py
- 하늘 연결은 `CX.env(k,h)` 하나(`CX.skyTweak`은 없앰). 도시 쪽: `XAPI.sunAt`·`skyHour`·`ground`·`fuel`·`tunnels`, `TICK.ENV.gust`·`kp`·`aurora`
- 옮긴 것(화면 전후 비교로 같음 확인): 엘 찰텐 해·바람·자갈·연료·별, 비크 해·오로라·땅, 파리 알마 터널, 로포텐 skyTweak. 로포텐의 자기 오로라·map.js terrain은 아직 로포텐 코드(로포텐 세션이 옮기면 됨)
- 도시 기본 연료(2026-12-04): city.js에 `fuel`이 없으면 엔진이 `{auto:true,range:20000,price:.5}`로 켠다(`fuel:false`면 끔, 엘 찰텐은 자기 설정). 주유소는 fuelSeeds(길 점을 가운데부터 가장 먼 점 차례로, 지도 끝 14% 제외, 넓이에 따라 3~6곳) → fuelSpot(차도에서 13~19m, 건물 6.5m 밖) → buildFuelStations(엔진이 그림, 간판 FUEL_SIGN 또는 `style.fuelSign`, 땅 높이 GND.h). 미니맵 아래 `#fuelRing`은 auto일 때만. 시험: `window.__fuelSt`
- 연료 난이도 `DIFF`(easy 기본 | hard, localStorage `ca-diff`, 시험 `?diff=hard`): easy는 한 통 `fuel.easyRange`(없으면 range×2)·부스터 1.5배·바닥나면 시속 20km로 굴러감(카드 없음), hard는 range·부스터 2배·서고 견인/걷기 카드
- 2026-12-04 사용자 승인 시안(docs/mockups/nature_requests.html) 적용: 바닥 섞기 `style.ground:'desert'`(모래 물결+흙·덤불 무작위 얼룩, `groundMix:{a,b,scale}`), 연료 카드(다음 주유소 거리 `fuel.units:'mi'`·`X.fuel.nextText()`, 휴게소 물 `fuel.water:{n,price}`, 떨어지면 견인 `fuel.tow`/걷기 기름통 `fuel.can`, 시험 `window.__fc`), 하늘 산 높이 배율 `hz.ex`·해 질 녘 봉우리 빛(엘 찰텐 terrain.js 하늘만)
- 도시별 미션 `missions:{use:[...],add:{키:{base,tag,name,short,active,color,cargo,places,pick,done,pay,say}}}`. base:'ride'(손님 태우기)는 from·to:[[경도,위도,'이름']], rider:{shirt,pants,hair}, 대사 say(태울 때)·sayDone(끝낼 때), 미션 거리 배율 `style.jobDist`, 시험 `window.__mission`, 오로라 시험 `?aurora=1/0`
- 기본 손님 미션 `passenger`(2026-12-07): base:'ride'+`tipBox:true`(고정 요금 + 만족도 팁 최대 50%, 부딪침 -0.25~0.35·급정거 -0.12·과속 120km/h 2초 -0.1, 차 위 얼굴 말풍선 #paxBub, 내릴 때 #paxBox), 손님 옷 `riders:[...]` 중 하나. 모든 도시·코스에서 나오고(2026-12-07 사용자 결정 "아무 손님이나 다 받음", 자기 ride 미션과 함께), city.js `missions.passenger:false`로만 끔. 시험 `window.__rideFail`(rideSnap이 길을 못 찾은 횟수). 시험 `window.__pax`

## 도시 훅: 교통 차량 (2026-12-04, 방콕 세션, Dev 세션 승인)

- `CX.spawnTraffic(TAPI)`: spawnTraffic()에서 버스 다음에 불린다. 도시가 차를 직접 만들어 `TAPI.traffic`에 넣고 true를 돌려주면 기본 차를 만들지 않는다(false면 기본 차). `TAPI={THREE,scene,makeCar,body,placeTraffic,traffic,rf}`. 만든 차는 `body(g,parts)`로 만들고(parts에 inner·wf·wr) `half·k·cruise·v·stop`을 채운 뒤 `placeTraffic(t,true)`. 예: cities/bangkok/extras.js(툭툭·두 색 택시·오토바이 무리)
- `t.lo`: 교통 차량이 차선 가운데에서 좌우로 비키는 거리(m). trafficLogical에서 laneOff에 더한다. ±0.8m 안쪽(넘으면 옆 차선 차와 겹침)
- `style.crowd`는 {lon,lat,r} 하나 또는 그 목록(2026-12-08). `style.crowdShare`: 행인을 crowd 쪽 길에 둘 비율(기본 .35)
- `XAPI.PED`(2026-12-04, 방콕 세션, Dev 세션 승인): 길 행인 InstancedMesh 묶음(torso·head·legL·legR·armL·armR). 도시는 읽기만 한다. CX.init 때는 아직 없으니(초기화 전 접근 오류) tick에서 읽는다. 방콕은 비 올 때 head 자리 위에 우산을 얹는다(머리 높이 1m 아래 = 쓰러진 사람은 뺌). 공원 군중(crowd 공원 walkers)은 여기 없다
