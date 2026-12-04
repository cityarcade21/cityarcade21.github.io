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
- 2026-12-04 사용자 승인 시안(docs/mockups/nature_requests.html) 적용: 바닥 섞기 `style.ground:'desert'`(모래 물결+흙·덤불 무작위 얼룩, `groundMix:{a,b,scale}`), 연료 카드(다음 주유소 거리 `fuel.units:'mi'`·`X.fuel.nextText()`, 휴게소 물 `fuel.water:{n,price}`, 떨어지면 견인 `fuel.tow`/걷기 기름통 `fuel.can`, 시험 `window.__fc`), 하늘 산 높이 배율 `hz.ex`·해 질 녘 봉우리 빛(엘 찰텐 terrain.js 하늘만)
- 도시별 미션 `missions:{use:[...],add:{키:{base,tag,name,short,active,color,cargo,places,pick,done,pay,say}}}`. base:'ride'(손님 태우기)는 from·to:[[경도,위도,'이름']], rider:{shirt,pants,hair}, 미션 거리 배율 `style.jobDist`, 시험 `window.__mission`, 오로라 시험 `?aurora=1/0`
