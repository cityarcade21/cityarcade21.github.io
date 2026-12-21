/* 도시 설정: 맨해튼. 도시마다 다른 "값"만 여기에 둔다. 엔진(index.html)은 window.CITY를 읽는다.
   지도 데이터는 같은 폴더의 map.js(window.CITY_MAP). 새 도시는 cities/<도시>/에 city.js와 map.js를 만들고 index.html의 두 경로를 바꾼다.
   게임에 보이는 글자는 모두 영어. */
window.CITY={
  id:'manhattan',                 // 저장 키(ca-trip-<id>)에 쓰인다. 바꾸면 저장된 돈이 안 보인다
  name:'Manhattan',               // 탭 이름, 환영 알림
  label:'MANHATTAN',              // 시작 화면 맨 위 작은 글씨
  area:'Midtown',                 // 위치 표시가 비었을 때, 폭주차 알림
  tz:'America/New_York',          // 하늘·빛을 맞추는 현지 시간대
  clock:'NYC',                    // 오른쪽 위 시각 옆 도시 약자
  lat:40.7614,lon:-73.9776,       // 날씨(Open-Meteo)를 받는 좌표
  start:{lon:-73.98570,lat:40.75267,street:'AVE OF THE AMERICAS',face:{lon:-73.97615,lat:40.76577}},   // 시작 자리(2026-12-10 사용자 요청): 레지던스 인 앞 6번 애비뉴(38~39번가), 북쪽 센트럴 파크를 보고
  // 지도 기준(경위도 → 게임 좌표 LL). map.js를 만들 때 쓴 원점, 회전(도), 옮김(m). 지도를 다시 만들지 않으면 바꾸지 않는다
  geo:{lon:-73.9825,lat:40.7605,rot:28.91,off:[-67,72],k:[84224.87,111194.93]},   // k: 경도·위도 1도의 길이(m). map.js를 만든 식(반지름 6371km 구)과 같게 맞춘 값. 없으면 엔진 기본 어림값
  // 켜고 끄는 기능(엔진 ENGINE_PLAN 3단계). 끄면 그 자료와 관련 물체를 쓰지 않는다
  features:{plaza:true,park:true,landmarks:true,curb:true},
  // 걷는 사람(2026-12-09 사용자 선택): 130명, 절반 남짓은 명소 둘레에 몰림. 첫 곳(타임스퀘어)이 가장 넓어 사람도 가장 많음
  style:{pedHero:4,pedPal:[1.5,1,1.7,.5],peds:130,treeMul:.5,crowdShare:.55,crowd:[{lon:-73.9855,lat:40.7580,r:230},{lon:-73.9787,lat:40.7587,r:110},{lon:-73.9760,lat:40.7585,r:80},{lon:-73.9772,lat:40.7527,r:100},{lon:-73.9733,lat:40.7641,r:110},{lon:-73.9840,lat:40.7538,r:80}]},   // 타임스퀘어, 록펠러 센터, 세인트 패트릭, 그랜드 센트럴, 그랜드 아미 플라자(플라자·애플 큐브). 콜럼버스 서클은 지도 끝이라 넣으면 한곳에 쏠려 뺌
  goal:20000,                     // 다음 도시로 가는 여행 경비 목표
  // 시작 화면 소개 문구에서 도시마다 다른 한 문장
  blurb:'Real Midtown streets, live New York time and weather.',
  credit:'Map data: NYC Open Data (street centerlines, building footprints, shoreline) · © OpenStreetMap contributors (Central Park)',
  // 전광판 글자(타임스스퀘어 주변 벽)
  billboards:['BROADWAY','NYC','LIVE','NEWS','SHOW','JAZZ','TAXI','24H'],
  // 화물 배달 미션의 목적지 이름(지도 위 실제 위치와는 상관없는 이야기용 이름)
  places:['Times Square','a SoHo loft','Chelsea Market','Central Park West','Wall Street','a Harlem jazz club','the East Village','the Brooklyn Bridge'],
  // 명소(미니맵 이름표, 간판, 특별한 모양). x·z는 게임 좌표(m). 값의 뜻은 index.html의 LANDMARKS 설명
  landmarks:[
    {n:'TIMES SQ',plaza:1,big:1},
    {n:'ONE TIMES SQ',x:-131,z:652,ball:1},
    {n:'CARNEGIE HALL',x:-121,z:-477,sign:'CARNEGIE HALL',st:'carnegie',carnegie:1,h:48,noShop:1},
    {n:'RADIO CITY',x:148,z:20,radio:1,noShop:1},
    {n:'ROCKEFELLER CTR',x:222,z:88,sign:'30 ROCKEFELLER PLAZA',st:'rock',rock30:1,h:45},
    {n:'MoMA',x:230,z:-215,moma:1},{n:'RESIDENCE INN',x:87,z:968,resinn:1,noMap:1},{n:'RESIDENCE INN CENTRAL PARK',x:-290,z:-298,ricp:1,h:118,noMap:1},{n:'BANK OF AMERICA',x:35,z:642,boa:1,noMap:1},{n:'NEW YORK TIMES',x:-353,z:810,nyt:1,noMap:1},{n:'ONE VANDERBILT',x:629,z:644,ov:1,h:30,noMap:1},{n:'53W53',x:176,z:-220,w53:1,noMap:1},{n:'MUSEUM TOWER',x:269,z:-220,mtw:1,noMap:1},{n:'MoMA 1939',x:300,z:-220,gws:1,noMap:1},
    {n:"ST. PATRICK'S",x:520,z:1,cathedral:1},
    {n:'CHRYSLER BUILDING',x:937,z:645,mm:'CHRYSLER',chrysler:1,h:70},{n:'NY PUBLIC LIBRARY',x:346,z:771,mm:'LIBRARY',nypl:1,h:22},   // 2026-12-09 영역을 바꾸면서 지도 안으로 들어옴(예전에는 지도 밖, 보이기만 했음. 2026-12-08 시안 6·8)
    {n:'THE PLAZA',x:315,z:-658,sign:'THE PLAZA',st:'plaza',plazaH:1,noShop:1},
    {n:'CENTRAL PARK TOWER',x:-277,z:-566,mm:'CENTRAL PARK TWR',cpt:1},
    {n:'STEINWAY TOWER',x:58,z:-560,steinway:1,h:330},
    {n:'ONE57',x:-74,z:-560,one57:1,h:230},
    {n:'HEARST TOWER',x:-488,z:-483,hearst:1,h:28,noShop:1},
    {n:'ED SULLIVAN',x:-268,z:-228,sign:'ED SULLIVAN THEATER',st:'marquee'},
    {n:'COLUMBUS CIRCLE',x:-430,z:-684,ccircle:1,free:1},{n:'COLUMBUS CIRCLE',x:-536,z:-695,ccTwin:1,h:48,noMap:1},{n:'COLUMBUS CIRCLE',x:-458,z:-772,ccGlobe:1,free:1,noMap:1},{n:'MAINE MONUMENT',x:-354,z:-736,mm:'MAINE MON.',maine:1,free:1},   // 콜럼버스 서클(가운데 기념탑·분수, 서쪽 쌍둥이 유리 탑, 북쪽 지구본, 공원 모퉁이 메인 기념비)
    {n:'CENTRAL PARK',x:-20,z:-850,big:1,park:1},
    {n:'METLIFE',x:740,z:514,metlife:1},{n:'HELMSLEY',x:732,z:405,helmsley:1,h:45},{n:'GRAND CENTRAL',x:739,z:614,gct:1},   // 파크 애비뉴 끝(실제 자리, 게임 좌표)
    {n:'WALDORF ASTORIA',x:782,z:109,mm:'WALDORF',waldorf:1,h:62},{n:"ST. BART'S",x:807,z:-19,stbart:1,mat:'brick',h:20},
    {n:'APPLE 5TH AVE',x:485,z:-637,mm:'APPLE',apple:1,free:1},{n:'PULITZER FOUNTAIN',x:374,z:-664,mm:'PULITZER',pulitzer:1,free:1},{n:'ROCKEFELLER RINK',x:310,z:91,mm:'RINK',rink:1,free:1},
    // 2026-12-09 새 명소 셋(맨해튼8, 시안 3안씩): 엠파이어 스테이트(지도 밖 남쪽, 보이기만), 유엔(사무국·총회·매듭 총·1번가 깃발), 브라이언트 파크(분수 자리 덩어리에 붙임. box: 공원 블록, lawn: 잔디·스케이트장, car: 회전목마)
    {n:'EMPIRE STATE',x:352,z:1365,esb:1,free:1,noMap:1},
    {n:'UNITED NATIONS',x:1616,z:612,mm:'UN',un:1},{n:'UN GENERAL ASSEMBLY',x:1588,z:468,unGA:1,free:1,noMap:1},{n:'UN',x:1600,z:470,unPod:1,h:12,noShop:1,noMap:1},{n:'NON-VIOLENCE',x:1545,z:455,unGun:1,free:1,noMap:1},{n:'UN FLAGS',x:1507.5,z:450,z0:690,z1:215,unFlags:1,free:1,noMap:1},
    {n:'BRYANT PARK',x:164,z:771.5,mm:'BRYANT PARK',park:1,bpf:1,bpark:1,h:.6,noShop:1,box:[132,700,301,840],lawn:[178,738,280,802],fx:164,fz:771.5,car:[248,829]},   // free: 건물에 안 붙이고 빈 자리에 세움
  ]
};
