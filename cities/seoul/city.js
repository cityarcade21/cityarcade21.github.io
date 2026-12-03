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
  bestKey:'seoul-best',resumeKey:'sd-resume',   // 맨해튼(solmare-best·md-resume)과 따로 저장
  goal:20000,
  blurb:'Real streets around Gangnam Station, live Seoul time and weather.',
  credit:'Map data: © OpenStreetMap contributors (ODbL)',
  billboards:['SEOUL','K-POP','LIVE','CAFE','24H','KARAOKE','TAXI','NOODLES'],
  places:['Hongdae','a Seongsu cafe','Itaewon','Myeongdong','COEX','a Sinsa-dong boutique','Yeouido','Bukchon'],
  // 거리 모양(엔진 STY). 상점 이름은 32개, 게임 글자는 영어
  style:{
    street:'blue',lights:'bar',subway:false,crowd:{lon:127.0276,lat:37.4979,r:260},shopReach:14,
    // 위층 간판(2026-12-03 승인 시안): 높이 35m 이하·유리 아닌 건물에만, 층마다 거의 다 채우고(8%만 건너뜀), 30% 확률로 세로 간판
    floorSignMaxH:35,floorSignChance:.85,floorSignSkip:.08,floorSignVertical:.3,
    neon:['NORAEBANG','PC BANG','24H','HOF','SOJU','K-BBQ','CAFE','KARAOKE','CHICKEN','LIVE'],
    shops:{
      names:['CONVENIENCE 24','CHICKEN & BEER','TTEOKBOKKI','KIMBAP','K-BBQ','BAKERY','CAFE','PHARMACY','PHONE SHOP','COSMETICS','HAIR SALON','OPTICAL','BUNSIK','NOODLE HOUSE','DUMPLINGS','BUBBLE TEA',
             'PC BANG','NORAEBANG','SOJU BAR','BANK','DENTAL CLINIC','BOOKSTORE','SNEAKERS','ICE CREAM','BINGSU','PHOTO BOOTH','GIMBAP CAFE','DONKATSU','HOTTEOK','FRIED CHICKEN','STATIONERY','MART'],
      bands:['#f4f1ea','#d7262e','#1f5fbf','#f2c230','#14945a','#ff7a1a','#101014','#e83e8c','#0aa5b8','#7b2fbf','#ffffff','#c2185b','#2a6fb0','#e8e2d0','#ff5a1f','#1a8f3c'],
      fonts:['900 22px Arial,sans-serif','bold 23px "Helvetica Neue",Arial,sans-serif','900 21px "Arial Black",Arial,sans-serif','bold 22px Arial,sans-serif']
    },
    floorSigns:['DENTAL CLINIC','ENGLISH ACADEMY','PILATES','KARAOKE','PC BANG','HOF & PUB','DERMATOLOGY','MATH ACADEMY','CAFE','SCREEN GOLF','EYE CLINIC','LAW OFFICE','HAIR SHOP','BILLIARDS','YOGA','REAL ESTATE',
                'KOREAN MEDICINE','STUDY CAFE','NAIL ART','PLASTIC SURGERY','BOXING GYM','PIANO SCHOOL','TAX OFFICE','INTERNAL MED','DANCE STUDIO','SPA','OPTICAL','BBQ','SOJU HOUSE','HOSTEL','PHOTO STUDIO','COIN KARAOKE']
  },
  // 시작 자리: 강남역 북쪽 강남대로. 시험용 주소 ?at=경도,위도
  start:{lon:127.0272,lat:37.5000,street:'Gangnam-daero'},
  titleCam:[127.0276,37.4979],
  landmarks:[
    {n:'GANGNAM STATION',lon:127.0276,lat:37.4979,big:1,mm:'GANGNAM STN'},
    {n:'FINANCE CENTER',lon:127.03655,lat:37.49996,mm:'FINANCE CTR',shape:'dark'},
    {n:'WAVE TOWER',lon:127.02593,lat:37.49802,shape:'wave'},
    {n:'STEP TOWER',lon:127.02857,lat:37.49711},
    {n:'KUKKIWON',lon:127.03016,lat:37.50200,shape:'kuk'},
    {n:'HIVE BUILDING',lon:127.02475,lat:37.50487,mm:'HIVE',shape:'hive'},
    {n:'CHILDREN YOUTH LIBRARY',lon:127.02956,lat:37.50097,mm:'LIBRARY'},
    {n:'YEOKSAM PARK',lon:127.0297,lat:37.5013,big:1,park:1,mm:'YEOKSAM PARK'}   // big: 가까운 건물에 붙이지 않음(국기원 건물을 빼앗지 않게)
  ]
};
