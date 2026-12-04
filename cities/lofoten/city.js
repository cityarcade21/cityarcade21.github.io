/* 도시 설정: 로포텐 제도 모스케네스섬 레이네·함뇌위 (시험판, 2026-12-03). 맨해튼과 같은 꼴(cities/manhattan/city.js 설명 참고)
   지도는 같은 폴더의 map.js(window.CITY_MAP): tools/lofoten/build_lofoten.py가 OSM(길·건물·해안선)과 Copernicus 지형으로 만든다
   로포텐 전용 모양(산, 나무 집, 터널, 오로라, 해 높이 하늘)은 extras.js. 주소 ?city=lofoten. 게임에 보이는 글자는 영어(땅 이름은 노르웨이어 그대로) */
window.CITY={
  id:'lofoten',                   // 저장 키 ca-trip-lofoten
  name:'Lofoten',
  label:'LOFOTEN',
  area:'Reine',
  tz:'Europe/Oslo',
  clock:'REINE',
  lat:67.933,lon:13.089,          // 날씨(Open-Meteo)
  features:{plaza:false,park:false,landmarks:true},
  bestKey:'lofoten-best',resumeKey:'lf-resume',
  goal:20000,
  blurb:'The E10 through Reine and Hamnøy in the Lofoten Islands, live Arctic daylight and weather.',
  credit:'Map data: © OpenStreetMap contributors (ODbL) · Terrain: Copernicus DEM GLO-30 (ESA)',
  billboards:['LOFOTEN','RORBU','KAFFE','FISK','TØRRFISK','REINE'],
  // 도시별 미션(엔진 missions base:'ride', 2026-12-04 사용자 선택): 기본 넷 + 레이네브링엔 등산객 태워 어촌으로
  // 등산로 입구는 실제 계단길 시작(람스비크 터널 북쪽 입구 옆, 입구에서 바깥으로 약 40m. 2026-12-04 로포텐 세션이 옮김)
  missions:{add:{hiker:{base:'ride',tag:'HIKER PICKUP',name:'Trailhead ride',short:'HIKER',active:'HIKER',color:0x7fd46a,
    cargo:['a tired hiker','two climbers','a backpacker','a photographer with a tripod'],
    from:[[13.0828,67.9254,'the Reinebringen trailhead'],[13.1326,67.9461,'Hamnøy bridge']],
    to:[[13.0888,67.9325,'Reine harbour'],[13.1160,67.9420,'Sakrisøy fish shop'],[13.1326,67.9461,'a rorbu in Hamnøy']],
    pick:['Hiker aboard','Drive them to {place}'],done:'Dropped off',pay:1.2,
    say:{line:'lf_ride',i:[0,1,2,3,4]},sayDone:{line:'lf_drop',i:[0,1,2]},   // 대사 원본은 index.html LINES(lf_ride·lf_drop), 목소리 sfx/kay/lf_*.mp3 (2026-12-04 사용자 승인)
    
    rider:{shirt:0x2c7ae8,pants:0x2a2a2a,hair:0x8a5a30}}}},
  places:['Reine harbour','a rorbu in Hamnøy','Sakrisøy fish shop','the Å fishing village','Moskenes ferry','the Reinebringen trail','a Sakrisøy café','the Hamnøy dock'],
  // 거리 모양: 노르웨이 노란 중앙선, 파란 이름판. 어촌이라 상점·네온·옥상 물탱크·지하철 입구 없음(shopReach 1이면 상점을 안 붙인다)
  style:{street:'blue',centerLine:0xf2c230,neonCount:0,tanks:false,subway:false,shopReach:1,beam:[2.2,40],titleCase:true,
    // 작은 마을 설정(엘 찰텐·비크와 같은 엔진 이름): 행인 22명은 레이네 마을 둘레 500m 길에만(다리 위 보도엔 안 감), 차 14대, 신호등·폭주차·케밥 트럭·도시 지붕선 없음
    peds:22,cars:14,crowd:{lon:13.0888,lat:67.9325,r:500},crowdOnly:true,lights:'none',racers:false,stalls:false,skyline:false},
  // 시작 자리: 레이네 입구 E10(Moskenesveien), 북쪽 함뇌위 쪽을 향해. 시험용 주소 ?at=경도,위도
  start:{lon:13.0790,lat:67.9393,street:'Moskenesveien'},
  titleCam:[13.0888,67.9330],
  landmarks:[
    {n:'REINE',lon:13.0888,lat:67.9325,big:1},
    {n:'HAMNØY',lon:13.1326,lat:67.9461,big:1},
    {n:'SAKRISØY',lon:13.1160,lat:67.9420,big:1},
    {n:'REINEBRINGEN 484 m',lon:13.0714,lat:67.9278,big:1,mm:'REINEBRINGEN'},
    {n:'OLSTINDEN 675 m',lon:13.0768,lat:67.9565,big:1,mm:'OLSTINDEN'}
  ]
};
