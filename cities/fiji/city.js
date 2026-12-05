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
  style:{offroad:30,street:'green',subway:false,tanks:false,neonCount:6,shopReach:10,titleCase:true,
    peds:30,cars:18,crowd:{lon:177.5070,lat:-18.1405,r:600},lights:'none',racers:false,stalls:false,skyline:false},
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
