/* 도시 설정: 엘 찰텐(아르헨티나 파타고니아) 시험판. 맨해튼과 같은 꼴(cities/manhattan/city.js 설명 참고)
   지도는 같은 폴더의 map.js와 tiles/(tools/city/build_osm_city.py가 OSM 자료로 만듦). 피츠로이 배경·거리 이름 줄임은 extras.js
   승인 시안: docs/mockups/patagonia.html (2026-12-03). 게임에 보이는 글자는 모두 영어 */
window.CITY={
  id:'patagonia',                 // 저장 키 ca-trip-patagonia
  name:'Patagonia',               // 2026-12-04 사용자 결정: 큰 이름은 Patagonia(한국에서 엘 찰텐이 낯섦). 실제 마을 이름 El Chaltén은 소개·시계·거리에만
  label:'PATAGONIA',
  area:'El Chaltén',
  tz:'America/Argentina/Rio_Gallegos',
  clock:'EL CHALTÉN',
  lat:-49.3305,lon:-72.8878,
  sky:'sun',stars:true,             // stars: 남십자성·은하수 밤하늘(엔진 하늘 층)                      // 하늘을 실제 해 높이·방위로(엔진 sunAt)
  features:{plaza:false,park:false,landmarks:true},
  bestKey:'patagonia-best',resumeKey:'pg-resume',
  goal:20000,
  blurb:'Real roads of El Chaltén under Fitz Roy. The live Patagonian wind pushes your car, the only gas station is out on RP 41, and guanacos cross the gravel.',
  // 시작 화면 소개 카드(2026-12-03 사용자 승인 시안 A안, docs/mockups/patagonia_title.html). svg는 아이콘(22×22)
  intro:{name:'Patagonia · El Chaltén',line:'Real roads under Fitz Roy, at the end of the world.',items:[
    {text:'Live wind pushes your car',svg:'<svg viewBox="-11 -11 22 22"><circle r="10" fill="none" stroke="#9dd8ff" stroke-width="1.5"/><path d="M-6,-1 L4,-1 L1,-4 M4,-1 L1,2 M-6,3 L2,3" stroke="#cfe9ff" stroke-width="1.8" fill="none" stroke-linecap="round"/></svg>'},
    {text:'One gas station, out on RP 41',svg:'<svg viewBox="-11 -11 22 22"><circle r="10" fill="#ffb347"/><rect x="-5" y="-6" width="7" height="12" fill="#1a1a1a"/><rect x="-3.8" y="-4.5" width="4.6" height="3.4" fill="#fff"/><path d="M2,-3 L5,-1 L5,4" stroke="#1a1a1a" stroke-width="1.6" fill="none"/></svg>'},
    {text:'Guanacos cross the gravel',svg:'<svg viewBox="-11 -11 22 22"><circle r="10" fill="#b7773c"/><path d="M-5,4 L-5,-1 Q-5,-3 -2,-3 L3,-3 L3,-8 L6,-8 L5,-2 Q5,1 2,1 L2,4 M-2,1 L-2,4" stroke="#fff" stroke-width="1.6" fill="none" stroke-linecap="round"/></svg>'},
    {text:'Clear nights: the Southern Cross',svg:'<svg viewBox="-11 -11 22 22"><circle r="10" fill="#1b2140"/><g fill="#fff"><circle cx="0" cy="-6" r="1.6"/><circle cx="0" cy="6" r="1.4"/><circle cx="-5" cy="0" r="1.3"/><circle cx="5" cy="-1" r="1.2"/></g></svg>'}]},
  // 도시별 미션(엔진 missions, 2026-12-04 사용자 선택): 기본 넷 + 등산객 태워 주기(base:'ride'). 등산로 입구·캠핑장에서 태워 터미널·캠핑장·양조장으로
  missions:{add:{hiker:{base:'ride',tag:'HIKER PICKUP',name:'Trailhead ride',short:'HIKER',active:'HIKER',color:0x7fd46a,
    cargo:['a tired hiker','two climbers','a backpacker','a trail runner'],
    // from 좌표는 차도에서 120m 안이어야 한다(엔진 rideSnap). El Mochilero는 캠핑장 자리가 길에서 163m라 가장 가까운 San Martín 길가로 옮김(2026-12-07)
    from:[[-72.8940,-49.3223,'the Fitz Roy trailhead'],[-72.89119,-49.32544,'El Mochilero campsite'],[-72.89446,-49.33111,'La Torcida campsite']],
    to:[[-72.88291,-49.33360,'the bus terminal'],[-72.88259,-49.32979,'Camping El Paredón'],[-72.88134,-49.33753,'the visitor center'],[-72.88813,-49.33154,'the brewery on San Martín']],
    pick:['Hiker aboard','Drive them to {place}'],done:'Dropped off',pay:1.2,say:{line:'pg_ride',i:[0,1,2,3,4]},sayDone:{line:'pg_drop',i:[0,1,2,3,4]},rider:{shirt:0xe8662c,pants:0x3a4a3a,hair:0x3a2a1a}}}},
  walkTip:'Get out with the button at the top right and walk to the Fitz Roy trailhead',
  // 화물 이름(엔진 CARGO 대신): 마을·등산 살림
  cargo:['a hiker\'s backpack','climbing ropes','a crate of empanadas','camping gas cans','a lost trekking pole','fresh bread for the hostel','a thermos of mate','trail maps for the ranger station'],
  credit:'Map data: © OpenStreetMap contributors (ODbL) · Terrain: Copernicus DEM GLO-30 (ESA)',
  billboards:['EL CHALTÉN','HOSTEL','TREKKING','CAFÉ','PARRILLA'],
  places:['a trekking hostel','the bakery on San Martín','the bus terminal','the Fitz Roy trailhead','the visitor center','a parrilla','the brewery','the campsite by the river','the climbers\' chapel'],
  // 거리 모양(엔진 STY): 낮은 마을이라 네온·옥상 물탱크 없음, 미션 빛기둥 작게, 흙빛 산책로, 이름 첫 글자만 대문자
  // 연료·주유소(엔진 NATURE_PLAN 10): 마을에 주유소가 하나뿐(실제 자리 OSM amenity=fuel, RP 41가). 한 통으로 약 7km, 1%에 $0.8
  fuel:{stations:[[-72.87101,-49.33930]],range:7000,easyRange:30000,   // range: Hard 7km, easyRange: Easy(기본) 30km(2026-12-04 사용자 결정)
    price:.8,
    say:{low:{line:'pg_fuel',i:[0,1]},out:{line:'pg_fuel',i:[2]},full:{line:'pg_fuel',i:[3,4]}}},   // Kay 말은 엔진 대사 목록(docs/KAY_LINES.md)
  style:{pedHero:0,pedPal:[.8,1,1,1.4],offroad:30,pathColor:0xb8a27a,peds:22,cars:10,racers:false,stalls:false,skyline:false,lights:'none',crowd:{lon:-72.8865,lat:-49.3300,r:480},crowdOnly:true,
    windPush:1,dirt:true,gravelSay:['Ripio · gravel road','Loose stones: brake earlier, steer gently',{line:'pg_gravel',i:[0,1,2,3,4]}],   // 바람이 차를 밈·차도 밖 흙도 미끄러움·자갈길 알림(엔진 NATURE_PLAN 6·8)   // 작은 마을: 행인 22명, 차 10대, 폭주차·케밥 트럭 없음
    neonCount:0,tanks:false,beam:[1.4,28],titleCase:true,open:'ABIERTO',
    shops:{names:['PANADERÍA','HOSTEL','PARRILLA','CERVECERÍA','TREKKING GEAR','CAFÉ','ALMACÉN','EMPANADAS','HELADERÍA','FARMACIA','KIOSCO','CHOCOLATES','RENT A BIKE','LAVANDERÍA','HOSTERÍA','PIZZERÍA',
        'CABAÑAS','TOURS','MATE & CO','RESTAURANTE','ROTISERÍA','CAMPING','OUTDOOR','ARTESANÍAS','LIBRERÍA','VERDULERÍA','CARNICERÍA','BAR','TÉ & TORTAS','HOSPEDAJE','REFUGIO','MERCADO'],
      bands:['#c0392b','#1f4e79','#2e7d6b','#d35400','#5d4a3a','#8e44ad','#27632a','#c27c0e','#f2e3c4','#1a1a1a','#b03a2e','#e6dcc6','#2c3e50','#7a4a2a','#3c6e8f','#a0522d'],
      fonts:['bold 21px Georgia,serif','900 21px "Arial Black",Arial,sans-serif','bold 22px "Trebuchet MS",Arial,sans-serif','italic bold 22px Georgia,serif']}},
  // 시작 자리(2026-12-03 사용자 선택): 마을 남동쪽 1km 밖 RP 41. 사람이 없고, 마을과 피츠로이 쪽으로 들어오며 시작
  start:{lon:-72.8760,lat:-49.3385,street:'Ruta Provincial 41',face:{lon:-73.0431,lat:-49.2714}},   // face: 피츠로이 쪽을 보고 출발(2026-12-04 사용자 요청: 산이 더 멋있게)
  titleCam:[-72.8878,-49.3290],
  // 명소(미니맵 이름표). 자리는 OSM 건물(2026-12-03 받은 자료)
  landmarks:[
    {n:'BUS TERMINAL',lon:-72.88291,lat:-49.33360,mm:'TERMINAL'},
    {n:'VISITOR CENTER',lon:-72.88134,lat:-49.33753,mm:'VISITORS'},
    {n:"CLIMBERS' CHAPEL",lon:-72.88201,lat:-49.33055,mm:'CHAPEL'},
    {n:'FITZ ROY TRAIL',lon:-72.89400,lat:-49.32230,mm:'TRAILHEAD'}
  ]
};
