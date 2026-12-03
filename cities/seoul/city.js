/* 도시 설정: 서울 강남역 주변 (시험판). 맨해튼과 같은 꼴(cities/manhattan/city.js). 지도는 같은 폴더의 map.js(window.CITY_MAP)
   map.js는 tools/seoul/build_osm_map.py가 OSM 자료로 만든다. 주소 ?city=seoul. 게임에 보이는 글자는 모두 영어 */
window.CITY={
  id:'seoul',                     // 저장 키 ca-trip-seoul
  name:'Seoul',
  label:'SEOUL',
  area:'Gangnam',
  tz:'Asia/Seoul',
  clock:'SEOUL',
  lat:37.4979,lon:127.0276,
  // 보행 광장·센트럴 파크 같은 공원은 없다. 명소는 미니맵 이름표만
  features:{plaza:false,park:false,landmarks:true},
  goal:20000,
  blurb:'Real streets around Gangnam Station, live Seoul time and weather.',
  credit:'Map data: © OpenStreetMap contributors (ODbL)',
  billboards:['SEOUL','K-POP','LIVE','CAFE','24H','KARAOKE','TAXI','NOODLES'],
  places:['Hongdae','a Seongsu cafe','Itaewon','Myeongdong','COEX','a Sinsa-dong boutique','Yeouido','Bukchon'],
  // 시작 자리: 강남역 북쪽 강남대로. 시험용 주소 ?at=경도,위도
  start:{lon:127.0272,lat:37.5000,street:'Gangnam-daero'},
  titleCam:[127.0276,37.4979],
  landmarks:[
    {n:'GANGNAM STATION',lon:127.0276,lat:37.4979,big:1,mm:'GANGNAM STN'},
    {n:'GANGNAM FINANCE CENTER',lon:127.03655,lat:37.49996,mm:'FINANCE CTR'},
    {n:'GT TOWER',lon:127.02593,lat:37.49802},
    {n:'MERITZ TOWER',lon:127.02857,lat:37.49711},
    {n:'KUKKIWON',lon:127.03016,lat:37.50200},
    {n:'URBAN HIVE',lon:127.02475,lat:37.50487},
    {n:'CHILDREN YOUTH LIBRARY',lon:127.02956,lat:37.50097,mm:'LIBRARY'}
  ]
};
