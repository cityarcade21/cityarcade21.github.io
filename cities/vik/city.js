/* 도시 설정: 아이슬란드 비크(Vík í Mýrdal) 시험판. 서울과 같은 꼴(cities/seoul/city.js). 주소 ?city=vik
   map.js: tools/vik/build_osm_map.py(OSM), terrain.js: tools/vik/build_terrain.py(Copernicus 높이), 자연·장치: extras.js
   화면 시안(2026-12-03 승인, 사용자가 "전부 다" 고름): docs/mockups/vik_look.html. 게임에 보이는 글자는 영어(거리 이름은 아이슬란드어 그대로) */
window.CITY={
  id:'vik',                       // 저장 키 ca-trip-vik
  name:'Vík',
  label:'VÍK',
  area:'Vík í Mýrdal',
  tz:'Atlantic/Reykjavik',
  clock:'VÍK',
  lat:63.4188,lon:-19.0055,
  sky:'sun',aurora:true,            // aurora: 오로라(엔진 하늘 층, NOAA 실시간 Kp)                      // 하늘을 실제 해 높이·방위로(엔진 sunAt)
  // 광장·공원 없음. 명소는 미니맵 이름표(교회·기둥 바위·해변 모양은 extras.js)
  features:{plaza:false,park:false,landmarks:true},
  bestKey:'vik-best',resumeKey:'vk-resume',
  goal:20000,
  blurb:'Black sand, sea stacks and the Ring Road. Live Icelandic daylight, wind and aurora.',
  credit:'Map data: © OpenStreetMap contributors (ODbL) · Terrain: Copernicus DEM GLO-30 (ESA) · Aurora: NOAA SWPC',
  billboards:['VÍK','OPEN','CAFE','WOOL'],
  // 도시별 미션(엔진 missions base:'ride', 2026-12-04 사용자 선택): 기본 넷 + 해변·전망대에서 관광객 태워 마을로
  missions:{add:{tourist:{base:'ride',tag:'TOURIST PICKUP',name:'Beach shuttle',short:'TOURIST',active:'TOURIST',color:0x6ac8e8,
    cargo:['a soaked tourist','two photographers','a backpacker','a couple on a road trip'],
    from:[[-19.0455,63.4045,'Reynisfjara beach'],[-19.01826,63.41394,'the black sand beach'],[-19.0476,63.41886,'Reynis church']],
    to:[[-19.00282,63.42051,'the church on the hill'],[-19.01024,63.41841,'the lava show'],[-19.0105,63.4209,'the gas station on Austurvegur']],
    pick:['Tourist aboard','Drive them to {place}'],done:'Dropped off',pay:1.2,
    say:['Kay: Sneaker waves got them. Heat on.','Kay: Another one who stood too close to the water.'],sayDone:['Kay: Dry and happy. Mostly.','Kay: Five stars, wet seats.'],
    rider:{shirt:0xd8402c,pants:0x2a2a34,hair:0xc8a060}}}},
  places:['Reynisfjara beach','the church on the hill','the wool shop','a farm in Reynishverfi','the lava show','the campsite','the gas station','a guesthouse','the black sand beach','the swimming pool'],
  style:{pedHero:0,pedPal:[.8,1,1,1.4],offroad:30,
    street:'blue',lights:'bar',subway:false,tanks:false,neonCount:0,shopReach:4,peds:14,cars:14,crowdOnly:true,windRain:true,windPush:1,   // windPush: 엔진 표준 바람 밀기(엘 찰텐과 같은 돌풍 모델, 2026-12-04 사용자 선택)
      // 걷는 사람은 crowd 둘레(마을) 길에만, 다른 차 14대
    
    miniPx:.3,                    // 지도가 넓어서(5.2km × 6.5km) 미니맵 원본 그림을 반으로(휴대폰 메모리)
    crowd:{lon:-19.0070,lat:63.4190,r:420},
    beam:[2.4,40],
    shops:{
      names:['CAFE','BAKERY','WOOL SHOP','GUESTHOUSE','SUPERMARKET','GAS','SOUVENIRS','PIZZA','FISH & CHIPS','POST','PHARMACY','HOSTEL','TOURS','BAR','ICE CREAM','HARDWARE'],
      bands:['#f2efe6','#b8322c','#1f4f8a','#e8b830','#2c6e4a','#101418','#ffffff','#8a2a20']
    },
    floorSigns:null
  },
  // 시작 자리: 마을 서쪽 1번 순환도로(Austurvegur), 바다 쪽(동쪽)을 보고. 시험용 주소 ?at=경도,위도
  start:{lon:-19.0105,lat:63.4209,street:'Austurvegur'},
  titleCam:[-19.0040,63.4190],
  landmarks:[
    {n:'VÍK CHURCH',lon:-19.00282,lat:63.42051,big:1,mm:'CHURCH'},
    {n:'REYNISDRANGAR',lon:-19.0305,lat:63.3994,big:1,mm:'REYNISDRANGAR'},
    {n:'REYNISFJARA',lon:-19.0455,lat:63.4045,big:1,mm:'REYNISFJARA'},
    {n:'VÍK BEACH',lon:-19.0000,lat:63.4150,big:1,mm:'BLACK BEACH'},
    {n:'REYNISFJALL',lon:-19.0327,lat:63.4359,big:1,mm:'REYNISFJALL'},
    {n:'REYNIS CHURCH',lon:-19.0476,lat:63.41886,big:1,mm:'REYNIS'},
    {n:'LAVA SHOW',lon:-19.01024,lat:63.41841,big:1,mm:'LAVA SHOW'}
  ],
  // 전망 자리 C안(2026-12-04 사용자 승인, docs/mockups/vik_viewpoint_c.html). 카메라는 엔진(NATURE_PLAN 11), 주차장·표지판·도장은 extras.js
  viewpoints:[
    {n:'REYNISFJARA',lon:-19.04611,lat:63.40463,r:35,dir:140,h:20},
    {n:'BLACK BEACH',lon:-19.01826,lat:63.41394,r:35,look:[-19.0280,63.4040],h:12},
    {n:'CHURCH HILL',lon:-19.0030,lat:63.4203,r:35,dir:190,h:22},
    {n:'RING ROAD 215',lon:-19.0488,lat:63.4546,r:40,dir:168,h:30}
  ]
};
