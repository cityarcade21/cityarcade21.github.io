/* 도시 설정: 피지 비치레부섬 코럴 코스트 시가토카(읍내~시가토카 강 하구 모래언덕~코로토고 해안도로). 맨해튼과 같은 꼴(cities/manhattan/city.js 설명 참고)
   지도는 같은 폴더의 map.js(tools/fiji/build_fiji.py: OSM 길·건물·강·해안선·모래), terrain.js(tools/nature/build_nature.py: Copernicus 지형)
   범위 177.49,-18.185 ~ 177.56,-18.135(약 7.4×5.5km, 2026-12-05 사용자 선택 1번). 주소 ?city=fiji. 게임 글자는 영어(땅 이름은 피지어 그대로)
   통행은 다른 도시처럼 오른쪽(실제 피지는 왼쪽 통행). 실제 상호·브랜드 이름은 쓰지 않는다 */
window.CITY={
  id:'fiji',
  name:'Fiji',
  label:'FIJI',
  area:'Sigatoka',
  tz:'Pacific/Fiji',
  clock:'SIGATOKA',
  lat:-18.1420,lon:177.5080,      // 날씨(Open-Meteo)
  features:{plaza:false,park:false,landmarks:true},
  bestKey:'fiji-best',resumeKey:'fj-resume',
  goal:20000,
  blurb:'The Queens Road through Sigatoka town, the river mouth dunes and the Coral Coast. Live Fiji time and weather.',
  credit:'Map data: © OpenStreetMap contributors (ODbL) · Elevation: Copernicus GLO-30',
  billboards:['BULA','FIJI','VINAKA','KAVA','SIGATOKA','CORAL COAST','ROTI','TAXI'],
  places:['Sigatoka market','the river bridge','the sand dunes','Kulukulu village','Korotogo beach','a roadside roti stall','the bus stand','a kava bar'],
  // 작은 읍내 설정(로포텐·엘 찰텐과 같은 엔진 이름): 행인은 읍내 둘레 600m, 신호등·폭주차·도시 지붕선 없음, 지하철 입구·옥상 물탱크 없음
  // 모양은 extras.js(구역별: 읍내 상가·바닷가 나무집·알록달록 양철 지붕 집, 2026-12-06 사용자 선택 시안 5번). 가로수는 야자수(palms). 상점 이름은 가짜 상호
  style:{pedPal:[.9,.7,.4,2.2],pedCoat:0,offroad:30,street:'green',subway:false,tanks:false,neonCount:6,shopReach:10,titleCase:true,palms:true,
    peds:30,cars:18,crowd:{lon:177.5070,lat:-18.1405,r:600},lights:'none',racers:false,stalls:false,skyline:false,
    neon:['BULA','KAVA','ROTI','OPEN','CURRY','VINAKA'],
    shops:{names:['ROTI HOUSE','KAVA BAR','BULA MART','SIGA STORE','CURRY SHOP','FRUIT & VEG','HARDWARE','PHARMACY','BAKERY','TAILOR','SULU FABRICS','MOBILE TOP-UP','FISH MARKET','BUS TICKETS','DUTY FREE','TEA SHOP']}},
  // 도시별 미션(2026-12-06 사용자 선택 5번 = 넷 다). 카바 손님은 마을 방문 예절(세부세부, 꽃 대신 카바 뿌리 선물)을 존중하는 말투로
  missions:{add:{
    dunes:{base:'ride',tag:'DUNES SHUTTLE',name:'Sand dunes ride',short:'DUNES',active:'DUNES',color:0xe3c27a,
      cargo:['two backpackers','a family of tourists','a birdwatcher','a surfer with a board'],
      from:[[177.5070,-18.1392,'the Sigatoka bus stand'],[177.5076,-18.1397,'Sigatoka market']],
      to:[[177.4926,-18.1624,'the sand dunes trail'],[177.4952,-18.1648,'Kulukulu beach']],
      pick:['Tourists aboard','Drive them to {place}'],done:'Dropped at the dunes',pay:1.2,
      say:['Kay: Biggest dunes in Fiji, they say.','Kay: Sunscreen? Good call.'],sayDone:['Kay: Enjoy the climb.','Kay: Bula! See you at sunset.'],
      rider:{shirt:0xf2c230,pants:0x2a6fb0,hair:0x6a4a2a}},
    cane:{base:'ride',tag:'CANE CUTTERS',name:'Cane field ride',short:'CANE',active:'CANE',color:0x8fcf4a,
      cargo:['two cane cutters','a farmer with cane knives','a field crew'],
      from:[[177.5129,-18.1360,'the valley cane fields'],[177.5304,-18.1474,'the Olosara farm road']],
      to:[[177.5075,-18.1410,'Sigatoka town'],[177.5240,-18.1596,'Olosara village']],
      pick:['Crew aboard','Drive them to {place}'],done:'Crew dropped off',pay:1.1,
      say:['Kay: Long shift in the sun.','Kay: Smells like sugar out here.'],sayDone:['Kay: Rest up.','Kay: Vinaka for riding.'],
      rider:{shirt:0x1a8f3c,pants:0x4a3a2a,hair:0x1a1a1a}},
    fruit:{base:'delivery',tag:'MARKET RUN',name:'Fruit delivery',short:'FRUIT',active:'FRUIT',color:0xff7a3a,
      cargo:['a crate of pawpaw','green coconuts','pineapples','a sack of dalo','bananas'],
      places:['a Korotogo beach resort','the Sigatoka hospital','a roadside roti stall','Kulukulu village','the bus stand','a Coral Coast cafe'],
      pick:['Loaded {cargo}','Deliver to {place}'],done:'Fresh fruit delivered',pay:1.0,
      say:['Kay: Market fresh. Drive gentle.'],sayDone:['Kay: Vinaka vakalevu!']},
    kava:{base:'ride',tag:'VILLAGE VISIT',name:'Kava ceremony guests',short:'KAVA',active:'VILLAGE',color:0xb08a5e,
      cargo:['guests bringing a kava root gift','a visiting family','an invited teacher'],
      from:[[177.5070,-18.1392,'the Sigatoka bus stand'],[177.5414,-18.1684,'Korotogo']],
      to:[[177.4960,-18.1645,'Kulukulu village'],[177.5240,-18.1596,'Olosara village'],[177.5015,-18.1557,'Nasama village']],
      pick:['Guests aboard','Drive them to {place}'],done:'Welcomed to the village',pay:1.2,
      say:['Kay: Sulu and covered shoulders. Respect.','Kay: Kava root for the chief. Nice gift.'],sayDone:['Kay: Bula! Hats off in the village.','Kay: Enjoy the sevusevu.'],
      rider:{shirt:0xffffff,pants:0x2a2a2a,hair:0x1a1a1a}}}},
  // 시작 자리: 읍내 서남쪽 퀸스 로드, 북동쪽 읍내·강 다리 쪽을 보고. 시험용 주소 ?at=경도,위도
  start:{lon:177.4990,lat:-18.1490,street:'Queens Road',face:{lon:177.5080,lat:-18.1413}},
  titleCam:[177.5080,-18.1420],
  landmarks:[
    {n:'SIGATOKA',lon:177.5078,lat:-18.1385,big:1},
    {n:'SIGATOKA MARKET',lon:177.5076,lat:-18.1397},
    {n:'SIGATOKA BRIDGE',lon:177.5087,lat:-18.1413},
    {n:'SAND DUNES',lon:177.4980,lat:-18.1720,big:1},
    {n:'KULUKULU',lon:177.4960,lat:-18.1645,big:1},
    {n:'OLOSARA',lon:177.5240,lat:-18.1596},
    {n:'KOROTOGO',lon:177.5414,lat:-18.1684,big:1}
  ]
};
